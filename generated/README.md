# Reverse-Engineered Codebases for Jenkins Fail-Fix Log

Each subdirectory below corresponds to one `ff-NNN` failure from the Jenkins log. Running the command in that project's `repro.md` reproduces (as closely as practical) the original failure, and a comment in the relevant source file documents the suggested fix.

| Project | Stack | Reproduces |
|---|---|---|
| `ff-001-payment-service` | python | ModuleNotFoundError: tenacity |
| `ff-002-order-api` | java-maven | Compilation error (getNetTotal/BigDecimal) |
| `ff-003-web-dashboard` | node-npm | ERESOLVE react/react-router-dom conflict |
| `ff-004-notification-svc` | docker | Invalid base image tag |
| `ff-005-pricing-engine` | python | AssertionError: tax rounding |
| `ff-006-inventory-svc` | go | Compile errors: int64/int, unused var |
| `ff-007-infra-network` | terraform | State lock contention |
| `ff-008-analytics-core` | java-gradle | OutOfMemoryError: Metaspace |
| `ff-009-storefront-ui` | node-react | Module not found (import casing) |
| `ff-010-order-api-deploy` | kubernetes | CrashLoopBackOff: Postgres auth |
| `ff-011-auth-service` | python | Coverage gate failure (79.49% < 85%) |
| `ff-012-reporting-svc` | python | Flaky test: live FX API timeout |
| `ff-013-billing-gateway` | dotnet | NU1301 401 Unauthorized (NuGet) |
| `ff-014-data-loader` | python | flake8 violations (E501/F401/E302) |
| `ff-015-search-indexer` | python | KeyError: ELASTIC_URL |
