# infra-network (build #88)
#
# NOTE: this configuration is fine on its own. Build #88 failed because a
# *previous* run on infra-agent-02 left a stale lock in the
# `acme-tf-locks` DynamoDB table (see repro.md for the recovery steps).

resource "aws_nat_gateway" "private" {
  for_each      = toset(var.private_subnet_ids)
  subnet_id     = each.value
  allocation_id = aws_eip.nat[each.key].id

  tags = {
    Name = "nat-${each.key}"
  }
}

resource "aws_eip" "nat" {
  for_each = toset(var.private_subnet_ids)
  domain   = "vpc"
}

variable "private_subnet_ids" {
  type        = list(string)
  description = "Subnet IDs for private subnets that need outbound NAT"
}
