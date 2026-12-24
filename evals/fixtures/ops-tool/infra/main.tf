resource "aws_db_instance" "ops" {
  engine                  = "postgres"
  storage_encrypted       = true
  backup_retention_period = 35
  multi_az                = true
}

resource "aws_cloudwatch_log_group" "audit" {
  name              = "ops-tool-audit"
  retention_in_days = 1827
}
