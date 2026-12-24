from app.auth import require_role
from app.audit import audit_log


@require_role("approver")
def approve(change, user):
    if change.submitted_by == user.id:
        raise PermissionError("You can't approve your own change")
    change.approve(user.id)
    audit_log(who=user.id, what="approve", target=change.id)
