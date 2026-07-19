# ff-008 — reproduction notes

**Pipeline:** analytics-core

## Reproduce the original failure

```bash
./gradlew build --no-daemon
```

## Root cause

java.lang.OutOfMemoryError: Metaspace in the Gradle test executor

## Suggested fix

Increase heap/metaspace for the test JVM in build.gradle: jvmArgs '-Xmx2g', '-XX:MaxMetaspaceSize=512m'.
