# wang-spark

English | [简体中文](README-CN.md) | [API (EN)](docs/api/en/index.html) | [API (中文)](docs/api/zh-CN/index.html)

Bounded typed read-only Spark REST v1 monitoring for applications, attempts,
jobs and stage attempts in Wang. Initial stage is a **synthetic trusted
IPv4 loopback HTTP client**, not an implementation of Spark's distributed
compute engine, Spark Connect/DataFrames/gRPC, a job submitter, or production
remote/authenticated monitoring.

## Supported monitoring profile

Proof source is the Spark 3.5.8 REST paths and response model:
[Monitoring REST API](https://spark.apache.org/docs/3.5.8/monitoring.html),
[API model](https://github.com/apache/spark/blob/v3.5.8/core/src/main/scala/org/apache/spark/status/api/v1/api.scala)
and [API root routing](https://github.com/apache/spark/blob/v3.5.8/core/src/main/scala/org/apache/spark/status/api/v1/ApiRootResource.scala).
No Scala source is copied; the Wang code independently implements a strict
bounded subset. It does not authenticate or start a Spark service.

- `GetVersionLocal`: exact `/api/v1/version` response string.
- `ListApplicationsLocal`: bounded initial list, optional running/completed
  server filter and explicit server limit. `GetApplicationLocal`: one
  exact app ID. Attempts retain distinct optional attempt ID (empty for
  no-attempt mode only), completion, duration and epoch millisecond
  timestamps/version. No Spark user identities, arbitrary app detail or
  environment data returned.
- `ListJobsLocal` / `GetJobLocal`: exact app and optional attempt scope,
  bounded job page or exact returned job ID. Job stage IDs and task counts
  preserved, statuses RUNNING/SUCCEEDED/FAILED/UNKNOWN. Counts need not sum
  (server retries/speculation may affect counters).
- `ListStagesLocal` / `ListStageAttemptsLocal` /
  `GetStageAttemptLocal`: exact app/attempt path and stage/attempt IDs;
  explicit details=false, withSummaries=false, no task records, distributions
  or arbitrary paths. Preserve stage state, task counts, and exact signed64
  input/output/shuffle bytes and executor runtime milliseconds. Stage list
  identities are (stageId,attemptId), not stage ID alone. Reject duplicate
  and mismatched identities.
- `DecodeApplications`, `DecodeJobs`, `DecodeStages`: pure bounded typed
  JSON profile. Empty expected application ID or job ID -1 selects list.
  Stage expectedStage -1 and expectedAttempt -1 selects all stages;
  specified stage with attempt -1 selects that stage's attempts; both
  specified requires exact one matching object. Single-object result
  returned as one-entry typed list. Missing/wrong fields, duplicate escaped
  JSON keys, out-of-range/float/exponent number lexemes and over-cap lists
  reject atomically, no partial data. Unknown optional fields are bounded
  and not exported; profile excludes floating quantile distributions.

All operations: caller must independently choose exact `127.0.0.1:port`
endpoint, allowlisted path only; one GET, no query interpolation except
validated status/limits or safe IDs. App/attempt IDs are a conservative
1..128 ASCII alphanumeric/underscore/dash/dot segment (not dot/dotdot),
optional attempt empty, job/stage IDs nonnegative signed32. No arbitrary
paths, endpoint redirects, Authorization/Cookie forwarding, credential
arguments, auto retries or raw server errors. HTTP200 JSON content type
required; preserve known HTTP status and uncertain attempted transport
failure separately. Real remote/authenticated endpoint, TLS/HA and secure
credential handling are not implemented. Use local synthetic fixtures only.

Bounded JSON body ≤512KiB, scanner depth24, 65536 tokens, 256 decoded keys
per object; max list page 1..256, attempts/application≤32, stage IDs/job≤256,
names≤2048 UTF8 bytes. Response wire cap body budget+64KiB, timeout1..60000ms.
No server pagination beyond applications limit, no silent truncation:
if jobs/stages response exceeds caller cap, refuse complete result.
Spark UI retention may omit older data; the result is not full historical
storage or a consistent multi-endpoint snapshot. Status filters are sent
to the server, not a server-authentication assertion.

## Dependency and verification

```toml
Spark = { git = "https://github.com/neko233-com/wang-spark", branch = "main" }
WangHttp = { git = "https://github.com/neko233-com/wang-http", branch = "main" }
```

Use reviewed exact source, lock both dependencies at declared compatible
commit. HTTP exact pin `10438542735efc1cada32c6839fe6da36e35032d`.
On cold checkout:
`wang get . --install WangHttp --commit efa2511f6d8a63b89f3a1be14b043e4e487c2206 --reachable`.
Never silently upgrade the declaring lock.

```sh
wang check .
wang test tests/Monitoring.test.wang --strict -j 1
wang test tests/Monitoring.test.wang --strict --native -j 1
WANG_GATE_COMPILER=wang python3 -B integration/RunLocalPeer.py
python3 -B tools/GenerateApi.py --wang-root ../wang --wang <reviewed-compiler>
# append --check for exact deterministic API validation
```

Actual exact Wang1.0.10 macOS arm64 compiler SHA256
`b0f1664c7dc80e63d75d9bc056843f7ec85a7c25c75868f59c0381fcb2a8baed`:
strict ownership (8 modules / 302 functions / 54 structs), pure metadata
VM/native4/4 each. Independent Python local HTTP peer real wire scenarios
VM/native20/20 each: version/apps/app with attempts, scoped jobs/stages and
stage attempts, wrong returned IDs, over-cap lists, duplicate escaped JSON,
signed64 metric 9007199254740993, overflow, wrong media/status, redirect
refusal, declared oversize (no large body), truncation and deadline stall.
No unauthorized redirects or retries, no real cluster, credentials or cloud
spend. Exact reviewed HTTP source archive, owned temporary outputs removed.

Fresh isolated explicit install of exact public HTTP dependency also passed
strict package, VM4/4 metadata and checked API generation; exact v3 lock
SHA256 `5a1f8cf19588232620af39f7c1fbd9fd2db5fe508ff7a5c5579046fb73564bd2`
unchanged. Generated bilingual external API checked 51 entry declarations,
19 independently reviewed supported-facing contracts, 32 structural-only
implementation declarations, two global initializers omitted. Both 51-anchor
locale pages and deterministic byte-identical Check passed. No absolute
local paths, secrets, native platform or production claim.

Optional verified native TLS1.3 monitoring child [wang-spark-https](https/README.md).
PrepareMonitoringTarget shares strict closed operation scopes and DecodeVersion
shares root metadata logic; internal raw path fetch helper is private.
Root local diagnostic client remains loopback-only, no remote plaintext.
Native verified TLS child actual Kiri19/19; root shared target/metadata
refactor pure VM/native5/5 and all existing local20/20 each, private
transport compile rejection. Root current API48/21 reviewed, child8/8
reviewed, exact checked contents/determinism. No real cluster or user auth.

## Optional standalone diagnostic control

Separate [wang-spark-standalone](standalone/README.md) child: pure typed
explicit approved artifact/main/master/endpoint and exact SHA approval
fingerprint; one synthetic loopback POST create, exact GET driver status.
No arbitrary properties/env/shell, remote credential, real JAR read/job,
kill, redirect or retry. Unexpected post-dispatch result unknown. Root
monitor and native HTTPS monitor remain read-only. Actual strict child,
VM/native4/4 pure, independent13/13 local wire each, no-dispatch negatives,
identical cross-lane synthetic approval fingerprint. Child API10/9 reviewed.

- Optional separate [Spark Connect SQL relation client](connect/README.md), official v4.0.0 exact protocol, bounded one local h2c finite ExecutePlan, raw Arrow IPC bytes (optional narrow int32 decoder; not general Arrow/engine). Independent synthetic17/17 VM/native and pure2/2 per lane. No TLS, live Spark, automatic reattach or replay. SQL may have side effects; test only synthetic.
- 可选独立 [Spark Connect SQL 模块](connect/README-CN.md)，v4.0.0 精确协议、有限回环h2c调用、原始Arrow字节，另有窄范围int32列解析，非数据引擎。独立合成双通道各17/17，非真实集群。

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.
