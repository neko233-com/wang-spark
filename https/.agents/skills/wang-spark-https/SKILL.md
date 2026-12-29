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

<!-- wang-cwang-policy:v1 -->
## Native dependency policy

- Default validation is explicit `CWANG=0`. Prefer `CWANG=0 wang check .` and only the affected VM/WBC or supported stock native tests. Keep normal Wang packages free of unnecessary system toolchain/library dependencies.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected, separately documented external C/native-adapter build (such as a reviewed TLS archive or FFI); it is not the normal/default validation gate. Preserve exact dependency pins and do not broaden runtime/platform claims.
- This optional native adapter requires explicit `CWANG=1` and the exact reviewed external archive for its targeted native gate. Keep pure/source checks at `CWANG=0` where supported; do not claim stock native, VM/WBC TLS or unstaged platforms.
<!-- /wang-cwang-policy:v1 -->
