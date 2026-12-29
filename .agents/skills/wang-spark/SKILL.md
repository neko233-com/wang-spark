---
name: wang-spark
description: Bounded typed Spark REST v1 monitoring applications/attempts/jobs/stages in Wang; trusted synthetic IPv4 loopback only. Not Spark Connect, compute or job submission.
---

Read wang.toml, wang.lock, README.md and src/Lib.wang. Exact HTTP
10438542735efc1cada32c6839fe6da36e35032d; retain reviewed dependency pins.

- GetVersionLocal; ListApplicationsLocal/GetApplicationLocal expose exact
  app/attempt summary. ListJobsLocal/GetJobLocal expose job IDs/task counts.
  ListStagesLocal/ListStageAttemptsLocal/GetStageAttemptLocal expose
  stageId+attemptId, details=false and withSummaries=false. No remote
  credential intake, arbitrary path, redirects or retries; only explicit
  127.0.0.1:port synthetic diagnostic endpoints.
- DecodeApplications/DecodeJobs/DecodeStages: JSON scanner 512KiB/depth24/
  tokens65536/keys256; exact unique decoded keys and signed64 integer
  lexemes; max256 list items,32 application attempts,256 job stage IDs.
  No partial results; use list/single expected ID contract in README.
- Distinguish Ok/Error/HTTP status/UnknownOutcome; retention and snapshot
  consistency are Spark server policy. Do not expose raw error/environment
  data or assume historical completeness.
- Job submission, cancellation, TLS, remote authentication, Spark Connect
  DataFrames/gRPC execution and live cluster are not implemented here.

Run wang check .; wang test tests/Monitoring.test.wang --strict -j 1 and
--strict --native -j 1; WANG_GATE_COMPILER=wang python3 -B
integration/RunLocalPeer.py. Bounded local owned fixture only. Actual
receipts README. Regenerate bilingual API with tools/GenerateApi.py
--wang-root ../wang --wang <reviewed-compiler>, then --check.
- PrepareMonitoringTarget and DecodeVersion are pure; generic internal fetch
  is private. Optional native HTTPS read-only child https/README.md, explicit
  same-source Spark root+child and locked HTTP root+child, no auth/submission.
- Optional separate standalone diagnostic control child
  standalone/README.md; root monitor still read-only. Explicit caller-approved
  artifact/main/master/endpoint and rebuilt exact fingerprint; synthetic
  loopback create/status only, no real job, kill, arbitrary config or retry.

- Optional separate [Spark Connect SQL relation client](connect/README.md), official v4.0.0 exact protocol, bounded one local h2c finite ExecutePlan, raw Arrow IPC bytes (optional narrow int32 decoder; not general Arrow/engine). Independent synthetic17/17 VM/native and pure2/2 per lane. No TLS, live Spark, automatic reattach or replay. SQL may have side effects; test only synthetic.
- 可选独立 [Spark Connect SQL 模块](connect/README-CN.md)，v4.0.0 精确协议、有限回环h2c调用、原始Arrow字节，另有窄范围int32列解析，非数据引擎。独立合成双通道各17/17，非真实集群。

<!-- wang-cwang-policy:v1 -->
## Native dependency policy

- Default validation is explicit `CWANG=0`. Prefer `CWANG=0 wang check .` and only the affected VM/WBC or supported stock native tests. Keep normal Wang packages free of unnecessary system toolchain/library dependencies.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected, separately documented external C/native-adapter build (such as a reviewed TLS archive or FFI); it is not the normal/default validation gate. Preserve exact dependency pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v1 -->
