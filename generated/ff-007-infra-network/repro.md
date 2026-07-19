# ff-007 — reproduction notes

**Pipeline:** infra-network

## Reproduce the original failure

```bash
terraform init -input=false && terraform plan -out=tfplan
```

## Root cause

State lock held (stale) by jenkins@infra-agent-02 (DynamoDB ConditionalCheckFailedException)

## Suggested fix

terraform force-unlock <LOCK_ID>, then add disableConcurrentBuilds() to serialize infra jobs.
