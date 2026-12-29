---
name: wang-spark-https
description: Optional native Linux x64 verified TLS1.3 Spark REST v1 read-only monitoring, exact scoped app/job/stage attempts; not Spark Connect, submission or production authentication.
---

Read child/root README and manifests. Spark root+HTTPS child same reviewed
snapshot, HTTP root+HTTPS child exact10438542735efc1cada32c6839fe6da36e35032d,
application-owned v3 lock. No self-lock or silent upgrade.

GetVersionVerified, ListApplicationsVerified/GetApplicationVerified,
ListJobsVerified/GetJobVerified, ListStagesVerified/ListStageAttemptsVerified/
GetStageAttemptVerified use root closed target builder, no arbitrary URI.
Explicit independent trusted Host, numeric endpoint/port, SAN name, DER CA;
verified TLS1.3 before HTTP. No DNS, redirects, retry, credential forwarding,
public insecure fallback, real auth or job control. Typed decoder bounds
512KiB/depth24/tokens65536/keys256, unique decoded keys, exact int64, page256,
attempt32, job stage IDs256. Check Ok/Error/Status/UnknownOutcome; no partial.

Native Linux x64 musl only with exact reviewed TLS/unwind archives.
scripts/RunNativeGate.sh <reviewed full Spark SHA> with reviewed compiler
and existing archive env. Bounded local synthetic TLS peer Kiri network-none,
no real Spark or credentials; never submit/kill tasks or access user logs.
