#!/usr/bin/env python3
"""List places in a repo that matter for an RMiT check.

  collect_evidence.py <repo> [--diff BASE] [--json] [--max N]

Read-only: it runs no target code, uses no network and hides secret values.
The output is leads to open and judge, not findings.
"""
import argparse
import collections
import concurrent.futures
import json
import os
import re
import subprocess
import sys
from pathlib import Path

MAX_BYTES = 1_000_000
SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", "target", ".venv", "venv", "__pycache__",
             ".next", ".terraform", "coverage", ".idea", ".gradle", "Pods"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".webp", ".pdf", ".zip", ".gz", ".jar", ".class", ".so",
            ".dylib", ".dll", ".exe", ".woff", ".woff2", ".ttf", ".eot", ".mp4", ".mp3", ".min.js", ".map", ".pyc"}
LOCKFILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "uv.lock", "Pipfile.lock",
             "go.sum", "Cargo.lock", "composer.lock", "Gemfile.lock", "gradle.lockfile", "packages.lock.json"}

# (name, paragraphs, path pattern)
INVENTORY = [
    ("CI/CD pipelines", "10.6, 10.11, 10.14", r"(^|/)(\.github/workflows/.+\.ya?ml|\.gitlab-ci\.yml|Jenkinsfile|azure-pipelines\.ya?ml|bitbucket-pipelines\.yml|\.circleci/.+|cloudbuild\.ya?ml|buildspec\.ya?ml)$"),
    ("Code owners and PR templates", "10.5, 10.10, 10.11", r"(^|/)(CODEOWNERS|(PULL_REQUEST_TEMPLATE|pull_request_template)[^/]*)$"),
    ("Dependency update config", "10.15, 10.18", r"(^|/)(dependabot\.ya?ml|renovate\.json5?|\.renovaterc[^/]*)$"),
    ("Dependency manifests", "10.15, 10.17", r"(^|/)(package\.json|requirements[^/]*\.txt|pyproject\.toml|Pipfile|go\.mod|pom\.xml|build\.gradle(\.kts)?|Cargo\.toml|composer\.json|Gemfile|[^/]+\.csproj)$"),
    ("Lockfiles", "10.15", r"(^|/)(" + "|".join(re.escape(x) for x in sorted(LOCKFILES)) + r")$"),
    ("SBOM", "10.15", r"(?i)(^|/)[^/]*(sbom|cyclonedx|bom|spdx)[^/]*\.(json|xml|spdx)$"),
    ("Containers", "10.17, App 10 B.3", r"(^|/)([^/]*Dockerfile[^/]*|Containerfile|(docker-)?compose[^/]*\.ya?ml)$"),
    ("Infrastructure as code", "10.7, App 5 A.1, App 10 B.2", r"(\.tf|\.tfvars|\.bicep)$|(^|/)(k8s|kubernetes|helm|charts|terraform|infra|ansible|cloudformation|manifests)/.+\.(ya?ml|json)$"),
    ("Environment files", "10.7, 10.20(b)", r"(^|/)\.env(\.[^/]+)?$"),
    ("API specs", "App 5 E.1(a)", r"(?i)(^|/)[^/]*(openapi|swagger)[^/]*\.(ya?ml|json)$|\.proto$|\.graphqls?$"),
    ("Database migrations", "10.11", r"(?i)(^|/)(migrations?|alembic|flyway|liquibase|db/migrate)/.+\.(py|sql|rb|js|ts|xml|ya?ml)$"),
    ("Tests", "10.8, 10.9", r"(?i)(^|/)(tests?|__tests__|spec|e2e)/.+\.\w+$|[._](test|spec)\.\w+$|(^|/)test_[^/]+\.py$"),
    ("Architecture and runbooks", "10.4, 10.41, 10.44", r"(?i)(^|/)[^/]*(architecture|adr|runbook|data-?flow|disaster|backup|threat-?model|security|exit-?plan)[^/]*\.(md|adoc|rst|txt|drawio|puml|mmd)$|(^|/)adrs?/"),
    ("Mobile apps", "App 4", r"(^|/)(AndroidManifest\.xml|Info\.plist|Podfile|pubspec\.yaml)$"),
]

SECRET = r"(?:pass(?:word|wd)?|secret|token|api[_-]?key|access[_-]?key|private[_-]?key|client[_-]?secret)"
CODE = r"\.(py|js|jsx|ts|tsx|mjs|cjs|java|kt|kts|go|rb|php|cs|scala|swift|rs|c|cc|cpp|dart|sh|sql)$"
# (id, kind, paragraphs, hide the match?, path filter, pattern)
# kind "risk": may be a weakness. kind "control": may be evidence that a control exists.
SIGNALS = [
    ("TLS verification turned off", "risk", "10.23, App 5 E.1(d)", 0, None, r"verify\s*=\s*False|rejectUnauthorized['\"]?\s*[:=]\s*false|InsecureSkipVerify\s*:\s*true|NODE_TLS_REJECT_UNAUTHORIZED|CURLOPT_SSL_VERIFYPEER\s*,\s*(false|0)|TrustAllCerts|ssl\._create_unverified_context|curl\s+(-\w*k\w*|--insecure)\b"),
    ("Old TLS or SSL version", "risk", "10.20(a), App 3 1(b)", 0, None, r"\b(TLSv1(\.0|\.1|_1)?(?![.\d_])|SSLv[23]|PROTOCOL_TLSv1(_1)?\b|TLS_?1_[01]\b|VersionTLS1[01]\b)"),
    ("Weak hash or cipher", "risk", "10.20(a)", 0, CODE, r"(?i)\b(md5|sha1)\s*\(|hashlib\.(md5|sha1)|createHash\(['\"](md5|sha1)|getInstance\(['\"](MD5|SHA-?1|DES|DESede|RC4|AES/ECB)|MODE_ECB|\b(DES|RC4|3DES)\.new|aes-\d+-ecb"),
    ("Non-cryptographic random near a secret", "risk", "10.20(a)", 0, CODE, r"(?i)(token|otp|secret|password|session|nonce|salt|pin)\w*\s*[:=].{0,60}(Math\.random|random\.(random|randint|choice|choices)|rand\.Int|new Random\()"),
    ("Possible hard-coded secret", "risk", "10.20(b), App 5 E.1(d)", 1, None, r"(?i)[\"']?\b\w*" + SECRET + r"\w*[\"']?\s*(?::=|[:=])\s*[\"'][^\"'\s${}<>]{8,}[\"']"),
    ("Possible secret in a config file", "risk", "10.20(b)", 1, r"(^|/)\.env(\.[^/]+)?$|\.(properties|ini|conf|cfg|tfvars)$", r"(?i)^\s*(export\s+)?\w*" + SECRET + r"\w*\s*=\s*[^\s\"'${}<>#]{8,}"),
    ("Private key in the repo", "risk", "10.20(b), 10.22", 1, None, r"-----BEGIN (RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----"),
    ("Cloud access key ID", "risk", "10.20(b)", 1, None, r"\b(AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("Possible Malaysian ID number (NRIC)", "risk", "10.8, App 5 B.5", 1, None, r"(?<![\d-])\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])-(0[1-9]|[1-9]\d)-\d{4}(?![\d-])"),
    ("Possible payment card number", "risk", "10.8, App 5 B.5", 1, None, r"(?<![\d.-])(?:4\d{3}|5[1-5]\d{2}|3[47]\d{2}|6011)[ -]?\d{4}[ -]?\d{4}[ -]?\d{1,4}(?![\d.-])"),
    ("Personal data or secrets in logs", "risk", "App 5 B.2", 0, CODE, r"(?i)\b(log(ger|ging)?|console)\.\w+\(.*\b(password|nric|ic_?number|token|secret|card_?number|account_?(no|number)|email|phone|req(uest)?\.body)\b"),
    ("Open CORS policy", "risk", "App 5 E.1(c)", 0, None, r"(?i)allow_origins\s*=\s*\[\s*[\"']\*|Access-Control-Allow-Origin[\"']?\s*[,:=]\s*[\"']?\*|origin\s*:\s*[\"']\*[\"']|cors\(\s*\)|allowedOrigins\([\"']\*"),
    ("Debug mode on", "risk", "App 5 E.1(c)", 0, None, r"(?i)\bdebug\s*[:=]\s*true\b|FLASK_DEBUG\s*=\s*1"),
    ("Error details returned to the caller", "risk", "App 5 E.1(c)", 0, CODE, r"(?i)(traceback\.format_exc\(|printStackTrace|\.stack\b.*(send|json)|(send|json|detail\s*=)\W{0,3}.*\bstr\((e|err|exc)\))"),
    ("Plain HTTP to another host", "risk", "App 5 A.2, 10.40", 0, None, r"http://(?!localhost|127\.|0\.0\.0\.0|\[?::1|www\.w3\.org|schemas?\.|xmlns|json-schema\.org|example\.|maven\.apache\.org|(www\.)?apache\.org)[a-z0-9.-]+"),
    ("Open to every IP address", "risk", "App 5 A.1, App 5 A.3", 0, r"\.(tf|tfvars|ya?ml|json|bicep)$", r"0\.0\.0\.0/0|::/0"),
    ("Wildcard permission", "risk", "10.54(b), App 10 B.9", 0, r"\.(tf|ya?ml|json|bicep)$", r"(?i)[\"']?(actions?|resources?|verbs)[\"']?\s*[:=]\s*\[?\s*[\"']\*[\"']"),
    ("Public storage", "risk", "App 5 B.5, App 10 B.12", 0, None, r"public-read|allUsers|allow_?blob_?public_?access\s*=\s*true|block_public_acls\s*=\s*false"),
    ("Container runs as root", "risk", "App 10 B.3", 0, None, r"^\s*USER\s+(root|0)\b|privileged\s*:\s*true|runAsUser\s*:\s*0\b"),
    ("SMS OTP or server-made OTP", "risk", "App 3 5, App 3 7", 0, CODE, r"(?i)(send_?sms\w*\(.*\b(otp|code)|sms_?otp|generate_?otp|otp\s*=\s*.*(rand|secrets))"),
    ("Link inside an SMS message", "risk", "12.5", 0, None, r"(?i)\bsms\w*.{0,120}https?://"),
    ("AI or LLM use", "scope", "App 9, 10.47, 10.52", 0, None, r"(?i)\b(import|from|require\(|[\"'])\s*[\"']?@?(openai|anthropic|anthropic-ai/|google[.-]generativeai|google/genai|google-genai|langchain\w*|llama[_-]index|cohere|mistralai|bedrock-runtime|transformers|litellm)\b|api\.(openai|anthropic|mistral|cohere)\.\w+|generativelanguage\.googleapis\.com"),
    ("Authentication and authorisation", "control", "10.53, 10.54, App 5 E.1(f)", 0, CODE, r"(?i)(login_required|require_?auth|is_?authenticated|@PreAuthorize|@RolesAllowed|has_?(permission|role)|Depends\(\s*\w*(auth|user|role|perm)\w*|passport\.authenticate|\[Authorize|authorize!?\()"),
    ("MFA or passkeys", "control", "10.55, App 3 4, App 3 9", 0, None, r"(?i)\b(mfa|totp|webauthn|passkeys?|fido2?|two_?factor|2fa)\b"),
    ("Maker-checker", "control", "10.54(e)", 0, CODE, r"(?i)(maker_?checker|dual_?(control|approval|auth)|four_?eyes|submitted_by\s*[!=]=|approver\w*\s*[!=]=)"),
    ("Rate limiting or lockout", "control", "App 5 E.1(e), App 3 1(h)", 0, None, r"(?i)(rate_?-?limit|throttl|slowapi|bucket4j|limiter\b|account_?lock|lockout|failed_?(login|attempts))"),
    ("Security headers", "control", "App 5 E.1(c)", 0, None, r"(?i)(strict-transport-security|content-security-policy|x-content-type-options|helmet\()"),
    ("Cookie flags", "control", "App 3 1(e)", 0, None, r"(?i)\b(httponly|samesite)\b"),
    ("Audit log", "control", "10.57(c)", 0, None, r"(?i)\baudit[_-]?(log|trail|event)\w*"),
    ("Retention setting", "control", "10.42, 10.57(c), App 3 1(f)", 0, None, r"(?i)(retention_?(in_)?(days|period|years)|retentionDays|expiration_?days|expire_?after)\W{0,4}\d+"),
    ("Vault, KMS or HSM", "control", "10.20(b), 10.22", 0, None, r"(?i)\b(kms|hsm|key_?vault|secrets?_?manager|hashicorp.?vault|cloudhsm|pkcs11|SecretClient)\b"),
    ("Strong password hashing", "control", "10.20(a)", 0, None, r"(?i)\b(argon2\w*|bcrypt|scrypt|pbkdf2\w*)\b"),
    ("Encryption at rest", "control", "App 5 B.1, App 5 A.4", 0, None, r"(?i)(storage_encrypted|encrypted\s*[:=]\s*true|server_side_encryption|sse_algorithm|encrypt_?at_?rest|pgcrypto|kms_key_id)"),
    ("Security scanning", "control", "10.6, 10.14, App 5 E.1(h)", 0, r"\.(ya?ml|json|toml|cfg)$|Jenkinsfile$|(^|/)Makefile$", r"(?i)\b(semgrep|codeql|sonar\w*|bandit|gosec|snyk|trivy|grype|osv-scanner|pip-audit|npm audit|gitleaks|trufflehog|checkov|tfsec|kics|zap|dependency-check)\b"),
    ("Health checks and metrics", "control", "10.30, 10.31(a)", 0, None, r"(?i)(healthcheck|/healthz?\b|livenessProbe|readinessProbe|prometheus|opentelemetry|datadog|cloudwatch_metric_alarm|sentry)"),
    ("Backup and recovery", "control", "10.44, 10.45", 0, None, r"(?i)(pg_dump|mysqldump|backup_retention|object_lock|point_in_time_recovery|velero|restic|aws_backup)"),
    ("Redundancy", "control", "10.32, 10.37", 0, None, r"(?i)(multi_az\s*=\s*true|replicas\s*:\s*[2-9]|failover|PodDisruptionBudget|minReplicas\s*:\s*[2-9])"),
    ("Feature flag or kill switch", "control", "App 9 2(c), 12.8", 0, None, r"(?i)(kill_?switch|feature_?flag|launchdarkly|unleash|\w+_enabled\b.*(env|settings|config|getenv))"),
    ("AI disclosure or human review", "control", "App 9 2(e), App 9 2(d)", 0, None, r"(?i)(ai[- ]generated|generated by ai|human[_ -](review|in[_ -]the[_ -]loop)|powered by ai)"),
]
SIGNALS = [(n, k, p, h, re.compile(f) if f else None, re.compile(rx, re.M)) for n, k, p, h, f, rx in SIGNALS]
INVENTORY = [(n, p, re.compile(rx)) for n, p, rx in INVENTORY]

# Standard end-of-support dates, last edited 24 Dec 2026. Vendors may sell longer support: confirm before reporting.
EOL = {
    "node": {"12": "2022-04-30", "14": "2023-04-30", "16": "2023-09-11", "18": "2025-04-30", "20": "2026-04-30", "22": "2027-04-30", "24": "2028-04-30"},
    "python": {"2.7": "2020-01-01", "3.6": "2021-12-23", "3.7": "2023-06-27", "3.8": "2024-10-07", "3.9": "2025-10-31", "3.10": "2026-10-31", "3.11": "2027-10-31", "3.12": "2028-10-31"},
    "postgres": {"11": "2023-11-09", "12": "2024-11-21", "13": "2025-11-13", "14": "2026-11-12", "15": "2027-11-11"},
    "mysql": {"5.6": "2021-02-05", "5.7": "2023-10-31", "8.0": "2026-04-30"},
    "php": {"7.4": "2022-11-28", "8.0": "2023-11-26", "8.1": "2025-12-31", "8.2": "2026-12-31"},
    "debian": {"9": "2022-06-30", "10": "2024-06-30", "11": "2026-08-31"},
    "ubuntu": {"18.04": "2023-05-31", "20.04": "2025-05-31", "22.04": "2027-04-30"},
    "centos": {"6": "2020-11-30", "7": "2024-06-30", "8": "2021-12-31"},
}
VERSION_FILES = [
    (re.compile(r"(^|/)[^/]*(Dockerfile|Containerfile)[^/]*$|\.ya?ml$"),
     re.compile(r"(?im)(?:FROM\s+(?:--platform=\S+\s+)?|image:\s*[\"']?)(?:[\w.-]+(?::\d+)?/)*(node|python|postgres|mysql|php|debian|ubuntu|centos):v?(\d+(?:\.\d+)?)")),
    (re.compile(r"(^|/)\.(nvmrc|node-version)$"), re.compile(r"^()v?(\d+)", re.M)),
    (re.compile(r"(^|/)\.python-version$"), re.compile(r"^()(\d+\.\d+)", re.M)),
    (re.compile(r"\.ya?ml$"), re.compile(r"(node|python)-version:\s*\[?\s*[\"']?(\d+(?:\.\d+)?)")),
]
HOST = re.compile(r"https?://([a-z0-9-]+(?:\.[a-z0-9-]+)+)", re.I)
HOST_SKIP = re.compile(r"(^|\.)(w3\.org|json-schema\.org|schemastore\.org|example\.(com|org|net)|github\.com|githubusercontent\.com|npmjs\.(org|com)|yarnpkg\.com|pypi\.org|pythonhosted\.org|apache\.org|spdx\.org|opensource\.org|shields\.io|mozilla\.org)$|^\d+(\.\d+){3}$", re.I)


def git(repo, *args):
    # fsmonitor, external diff and textconv can run commands set by the repo, so keep them off.
    r = subprocess.run(["git", "-c", "core.fsmonitor=false", "-c", "core.quotePath=false", "-C", str(repo), *args],
                       capture_output=True, text=True, errors="replace")
    return r.stdout if r.returncode == 0 else None


def list_files(repo):
    out = git(repo, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if out is not None:
        names = sorted({n for n in out.split("\0") if n})
        names = [n for n in names if not SKIP_DIRS & set(Path(n).parts[:-1])]
    else:
        names = []
        for root, dirs, files in os.walk(repo):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            names += [os.path.relpath(os.path.join(root, f), repo).replace(os.sep, "/") for f in files]
        names.sort()
    return [n for n in names if not (repo / n).is_symlink() and (repo / n).is_file()]


def read(path):
    try:
        if path.stat().st_size > MAX_BYTES:
            return None
        data = path.read_bytes()
    except OSError:
        return None
    return None if b"\0" in data[:4096] else data.decode("utf-8", "replace")


def changed_lines(repo, base):
    """Return {path: set of added line numbers, or None for a whole new file}."""
    fork = git(repo, "merge-base", base, "HEAD")
    if fork is None:
        raise SystemExit(f"error: cannot compare with '{base}'. Is it a branch or commit in this repo?")
    text = git(repo, "diff", "--no-ext-diff", "--no-textconv", "--no-color", "--relative", "-U0",
               "--src-prefix=a/", "--dst-prefix=b/", fork.strip(), "--", ".")
    changed, name = {}, None
    for line in (text or "").splitlines():
        if line.startswith("+++ "):
            target = line[4:].split("\t")[0].strip('"')
            name = target[2:] if target.startswith("b/") else None
            if name:
                changed.setdefault(name, set())
        elif line.startswith("@@") and name:
            m = re.match(r"@@ -\S+ \+(\d+)(?:,(\d+))? @@", line)
            start, count = int(m[1]), int(m[2] or 1)
            changed[name].update(range(start, start + count))
    for n in (git(repo, "ls-files", "-z", "--others", "--exclude-standard") or "").split("\0"):
        if n:
            changed[n] = None
    return changed


def luhn(digits):
    total = 0
    for i, d in enumerate(reversed([int(c) for c in digits if c.isdigit()])):
        total += d if i % 2 == 0 else (d * 2 - 9 if d > 4 else d * 2)
    return total % 10 == 0


def mask(line):
    """Shorten a line and hide anything that looks like a value worth protecting."""
    name = r"(?i)(" + SECRET + r"\w*[\"']?\s*(?::=|[:=])\s*)"
    line = re.sub(name + r"([\"'])(?:(?!\2).)*", r"\1\2***", line.strip())
    line = re.sub(name + r"(?![\"'])[^\s,;)]+", r"\1***", line)
    line = re.sub(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b", "***", line)
    line = re.sub(r"://[^/\s:@]+:[^/\s@]+@", "://***:***@", line)
    line = re.sub(r"(?i)(bearer\s+)\S+", r"\1***", line)
    line = re.sub(r"\d(?:[ -]?\d){8,}", "***", line)
    line = re.sub(r"[A-Za-z0-9+/_-]{32,}", "***", line)
    return line[:140]


def scan_file(job):
    """Scan one file. Returns (name, readable, signal hits, hosts, versions)."""
    repo, name, only = job
    text = read(repo / name)
    if text is None:
        return name, False, [], [], []
    base = name.rsplit("/", 1)[-1]
    doc = bool(re.search(r"\.(md|rst|adoc|txt)$", name, re.I))
    # Testing the whole file first skips most rules.
    rules = [s for s in SIGNALS if (not s[4] or s[4].search(name)) and s[5].search(text)
             and not (doc and s[0] == "Plain HTTP to another host")]
    vers = [rx for f, rx in VERSION_FILES if f.search(name) and rx.search(text)]
    has_host = not doc and HOST.search(text)
    hits, hosts, versions = [], [], []
    if not (rules or vers or has_host):
        return name, True, hits, hosts, versions
    for no, line in enumerate(text.splitlines(), 1):
        if only is not None and no not in only:
            continue
        line, at = line[:2000], f"{name}:{no}"
        for title, _, _, hide, _, rx in rules:
            m = rx.search(line)
            if m and not (title.startswith("Possible payment card") and not luhn(m[0])):
                hits.append((title, at, ("[value hidden]" if hide else mask(line)) + (" (in a document)" if doc else "")))
        if has_host:
            hosts += [(h.lower(), at) for h in HOST.findall(line) if not HOST_SKIP.search(h)]
        for rx in vers:
            m = rx.search(line)
            if m:
                tool = (m[1] or ("node" if "node" in base or "nvm" in base else "python")).lower()
                date = EOL.get(tool, {}).get(m[2]) or EOL.get(tool, {}).get(m[2].split(".")[0])
                versions.append({"at": at, "tool": tool, "version": m[2], "eol": date})
    return name, True, hits, hosts, versions


def scan(repo, files, changed, limit):
    jobs = [(repo, n, changed.get(n) if changed is not None else None) for n in files
            if (changed is None or n in changed) and n.rsplit("/", 1)[-1] not in LOCKFILES
            and not any(n.lower().endswith(e) for e in SKIP_EXT)]
    workers = min(4, os.cpu_count() or 1)
    if len(jobs) > 300 and workers > 1:
        with concurrent.futures.ProcessPoolExecutor(workers) as pool:
            results = list(pool.map(scan_file, jobs, chunksize=20))
    else:
        results = [scan_file(j) for j in jobs]
    signals = collections.OrderedDict((s[0], {"kind": s[1], "paras": s[2], "count": 0, "hits": []}) for s in SIGNALS)
    hosts, versions, unread = collections.defaultdict(list), [], []
    for name, readable, hits, found, vers in results:
        if not readable:
            unread.append(name)
        for title, at, text in hits:
            signals[title]["count"] += 1
            if len(signals[title]["hits"]) < limit:
                signals[title]["hits"].append({"at": at, "text": text})
        for h, at in found:
            if at not in hosts[h]:
                hosts[h].append(at)
        versions += vers
    return {k: v for k, v in signals.items() if v["count"]}, dict(sorted(hosts.items())), versions, unread


def collect(repo, base=None, limit=8):
    files = list_files(repo)
    changed = changed_lines(repo, base) if base else None
    signals, hosts, versions, unread = scan(repo, files, changed, limit)
    inventory = [{"name": n, "paras": p, "files": [f for f in files if rx.search(f)]} for n, p, rx in INVENTORY]
    status = git(repo, "status", "--porcelain", "--", ".")
    return {
        "repo": str(repo),
        "branch": (git(repo, "rev-parse", "--abbrev-ref", "HEAD") or "").strip() or None,
        "commit": (git(repo, "rev-parse", "--short", "HEAD") or "").strip() or None,
        "uncommitted_changes": bool(status) if status is not None else None,
        "mode": f"diff against {base}" if base else "full",
        "files": len(files),
        "changed_files": sorted(changed) if changed is not None else None,
        "inventory": inventory, "versions": versions, "external_hosts": hosts, "signals": signals,
        "not_scanned": unread,
    }


def to_markdown(r, limit):
    out = ["# RMiT evidence leads", "",
           "Leads to open and judge, not findings. No match doesn't prove that a control is missing.", "",
           f"- Repo: {r['repo']}", f"- Branch and commit: {r['branch'] or 'no git'} @ {r['commit'] or '-'}"
           + (" (with uncommitted changes)" if r["uncommitted_changes"] else ""),
           f"- Mode: {r['mode']}; {r['files']} files listed"]
    if r["changed_files"] is not None:
        out += ["", f"## Changed files ({len(r['changed_files'])})", ""] + [f"- {f}" for f in r["changed_files"][:60]]
        if len(r["changed_files"]) > 60:
            out.append(f"- ... and {len(r['changed_files']) - 60} more")
        out += ["", "The sections below cover changed lines only, except the inventory, which covers the whole repo."]
    out += ["", "## Inventory", "", "| What | Paragraphs | Files |", "|---|---|---|"]
    for i in r["inventory"]:
        shown = ", ".join(i["files"][:4]) + (f" (+{len(i['files']) - 4})" if len(i["files"]) > 4 else "")
        out.append(f"| {i['name']} | {i['paras']} | {shown or 'none found'} |")
    if r["versions"]:
        out += ["", "## Versions (10.17)", ""]
        for v in r["versions"]:
            end = f"standard support ends {v['eol']}: compare with today's date and confirm with the vendor" if v["eol"] else "no date on file: check the vendor"
            out.append(f"- `{v['at']}` {v['tool']} {v['version']}: {end}")
    if r["external_hosts"]:
        out += ["", "## External hosts (10.47, 10.52)", ""]
        for h, at in r["external_hosts"].items():
            out.append(f"- {h}: " + ", ".join(f"`{a}`" for a in at[:3]) + (f" (+{len(at) - 3})" if len(at) > 3 else ""))
    for kind, title in (("risk", "Possible weaknesses"), ("scope", "Scope signals"), ("control", "Possible controls")):
        group = [(k, v) for k, v in r["signals"].items() if v["kind"] == kind]
        if group:
            out += ["", f"## {title}"]
            for k, v in group:
                more = f", first {limit} shown" if v["count"] > len(v["hits"]) else ""
                out += ["", f"**{k}** ({v['paras']}): {v['count']}{more}"]
                out += [f"- `{h['at']}` {h['text']}" for h in v["hits"]]
    quiet = [s[0] for s in SIGNALS if s[1] == "control" and s[0] not in r["signals"]]
    if quiet:
        out += ["", "## No match for these controls", "", "Search by hand before you call any of them a gap: " + ", ".join(quiet) + "."]
    if r["not_scanned"]:
        out += ["", f"## Not scanned (binary or over 1 MB): {len(r['not_scanned'])}", ""] + [f"- {f}" for f in r["not_scanned"][:15]]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", nargs="?", default=".")
    ap.add_argument("--diff", metavar="BASE", help="scan only lines changed since BASE, including uncommitted ones")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max", type=int, default=8, help="locations shown for each signal (default 8)")
    args = ap.parse_args()
    repo = Path(args.repo).resolve()
    if not repo.is_dir():
        ap.error(f"not a folder: {repo}")
    if args.diff and args.diff.startswith("-"):
        ap.error("BASE must be a branch or commit")
    result = collect(repo, args.diff, args.max)
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else to_markdown(result, args.max))


if __name__ == "__main__":
    sys.exit(main())
