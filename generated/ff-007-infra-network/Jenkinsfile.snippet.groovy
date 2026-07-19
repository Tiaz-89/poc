// Suggested fix for infra-network #88:
//  1. Force-unlock the stale lock (only after confirming no other apply
//     is actually running):
//       terraform force-unlock 9c2f1ab4-5d3e-4f88-bb01-77ad9e6c2f10
//  2. Serialize infra jobs so concurrent applies cannot race for the lock:
pipeline {
    options {
        disableConcurrentBuilds()
    }
    // ... rest of pipeline
}
