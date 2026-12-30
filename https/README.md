# wang-spark-https (optional native TLS child)

English | [简体中文](README-CN.md) | [API (EN)](docs/api/en/index.html) | [API (中文)](docs/api/zh-CN/index.html)

Verified native Linux x64 musl TLS1.3 transport for bounded **read-only**
Spark REST v1 monitoring. Root wang-spark remains TLS-free and its local
diagnostic API loopback-only. Root shared PrepareMonitoringTarget preserves
the closed operation/selector allowlist; private transport helpers cannot
be called externally. No arbitrary URI/path, real job submission,
Spark Connect/DataFrame, cluster execution or production authentication.

Eight verified operations correspond to root local monitoring:
GetVersionVerified, ListApplicationsVerified, GetApplicationVerified,
ListJobsVerified, GetJobVerified, ListStagesVerified,
ListStageAttemptsVerified and GetStageAttemptVerified. Caller independently
selects exact HTTPS Host, trusted DNS/IP SAN name, approved numeric IPv4:port
dial endpoint (same port) and one trusted DER CA. Host/name/port/admission
checked and TLS1.3/HTTP1.1 ALPN verified before any application request.
No DNS, arbitrary credentials, cookies/authorization headers, redirect,
retry, secure access token handling, plaintext fallback or system CA bundle.
This transport establishes peer trust only, not Spark ACL/user authentication;
tests synthetic loopback, never real monitor/cluster.

Root bounds unchanged (512KiB strict JSON, exact numeric signed64,
duplicate decoded-key rejection, max256 rows,32 application attempts,
256 stage IDs/job, scope IDs/expected returned IDs). Selected stage
details=false, withSummaries=false. Single verified GET; known HTTP/error
and UnknownOutcome separate, no partial data. Timeout1..60000ms whole
verified transport. No multi-endpoint snapshot/retention assurance.

## Exact source and native opt-in

Consumer chooses exact same-source root/child pairs and root declaring HTTP
dependency:

```toml
Spark = { git = "https://github.com/neko233-com/wang-spark", branch = "main" }
SparkHttps = { git_package = { origin = "https://github.com/neko233-com/wang-spark", branch = "main", subdir = "https" } }
WangHttp = { git = "https://github.com/neko233-com/wang-http", branch = "main" }
WangHttps = { git_package = { origin = "https://github.com/neko233-com/wang-http", branch = "main", subdir = "https" } }
```

Install `wang get . --install SparkHttps --commit <reviewed Spark SHA>
--install WangHttps --commit efa2511f6d8a63b89f3a1be14b043e4e487c2206 --reachable`.
Both HTTP rows must be declaring exact pin
`10438542735efc1cada32c6839fe6da36e35032d`; Spark root/child same
snapshot. Consumer owns v3 lock, child has no self-referential lock.
Native x86_64-unknown-linux-musl only, explicit reviewed static TLS
archive + unwind; no unsupported target fallback.

Replay synthetic gate `https/scripts/RunNativeGate.sh <reviewed Spark SHA>`
with absolute WANG_GATE_COMPILER, WANG_TLS_STATIC_ARCHIVE and
WANG_TLS_UNWIND_ARCHIVE. Bounded isolated exact public acquisition,
existing archive (no rebuild), tiny independent Go TLS1.3 peer, Kiri
Linux x64 network-none 256MiB/one CPU, no real service or cluster credentials.

## Actual native receipt

Exact Wang1.0.10 compiler
`b0f1664c7dc80e63d75d9bc056843f7ec85a7c25c75868f59c0381fcb2a8baed`,
trusted TLS archive
`9bda5bfc1e5182466f9e6c549024d1f9ea379581528a81cf1ae3f8aca7ab0292`,
libunwind `18ad5e6b1b383da0f07b64e94f68f20021412490d38835e99268569a03c7f449`,
static x64 ELF `09aa5d6f36bf08ed4f048032a064f554d238c5180ca38e74617152edac905b3b`.
Strict consumer 12 modules/418 functions/64 structs ownership. Actual
independent Go TLS1.3 Kiri Linux x64 gate19/19: all eight exact read-only
monitoring paths, exact 2^53+1 metric, wrong app/job/stage ID, over-cap list,
escaped duplicate JSON, wrong CA/name without application bytes, URL trust
scope and unsafe ID predispatch no socket, 302 no replay, truncated TLS
response. SNI/ALPN and no Authorization/Cookie verified. No real Spark
or credentials, no other platform. Exact reviewed HTTP and production
root/child source snapshot via owned local path graph; 21MiB scratch
removed, container auto-removed. Root strict ownership8 modules/304
functions/54 structs, VM/native5/5 pure and actual local20/20 each
after shared path refactor. External caller attempting private generic
`spark.fetch` is explicitly refused by compiler.
Generated root checked48 declarations/21 reviewed bilingual/27 structural
(two globals omitted; prior accidental internal transport declarations
no longer visible); child8/8 reviewed/0 structural. Both anchor sets and
byte-identical Check with same compiler; no absolute paths.

Actual exact public cold same-source graph: Spark root and HTTPS child
`cc9e632541cde520031082d133cd394dce78a983`, HTTP root/HTTPS child
`10438542735efc1cada32c6839fe6da36e35032d`.
Four exact v3 rows in isolated owned public cache; strict installed
12 modules/418 functions/64 structs ownership passed. Lock byte-identical
SHA256 `f285ff13b6076c1fc2b8045728b2838080c42ac51523b7f1a3ab909255016a64`.
Installed child source-provenance inventory
`452c909584d59fb3051afe33dfa2d674cb2925a07c3f41c9f078040bed14158f`
matches direct eight supported declarations (all reviewed), both locale
anchors and deterministic Check. Same frozen compiler, no additional
native execution, archive build or user cache mutation; isolated cache
removed. Prior Kiri receipt remains separate actual native execution.

### Stock official provider acceptance driver

The fixture defaults to explicit `CWANG=0`, rejects even empty external TLS
archive variables, acquires the reviewed source lock separately, and builds
with a PATH containing only approved Git (allowed for package custody), clean
HOME and only the isolated package cache; no C/compiler/download tool on PATH. The actual
Wang child receives only CWANG=0 and empty PATH. No fallback, retry or
archive build is performed; a missing stock provider is a failed/unavailable
acceptance gate, not a reason to switch mode. `CWANG=1` plus explicitly
reviewed archive paths selects historical transitional compatibility only.
Default independent acceptance uses an explicitly reviewed prebuilt Linux
amd64 peer (`WANG_GATE_PEER` absolute path and `WANG_GATE_PEER_SHA256`); if
missing, the optional fixture reports unavailable, never silently compiles.
A maintainer may explicitly select `WANG_GATE_PREPARE_PEER=1` for a separate
synthetic peer preparation run (no Go dependency downloads). Go/openssl/Docker
are independent test-driver tools, not Wang application build/runtime
dependencies; no live cluster.
Historical external-provider results are not stock0 proof; see exact compiler-owned receipt below.

## Actual compiler-owned stock0 receipt

Exact reviewed package graph: `846843be5ecd5c5242ba3dd5083babd7e75cc4d5` root and HTTPS child,
HTTP root/HTTPS child `10438542735efc1cada32c6839fe6da36e35032d`, four v3 rows verified.
Compiler Wang 1.0.10 SHA256 `f7ccb9242241c86021b59973947b904c161ef6453d13c1d9850f3309998db9c6` from public core
`8b3b314023df0a2fff2bd960edaa42ee7736539c`. Fresh isolated source acquisition,
then strict check (12/424/64 modules/functions/structs), clean HOME, Git-only
PATH for exact source custody, no external TLS archive, external C compiler
or SDK. Lock and compiler hashes unchanged. Actual static Linux amd64 target ELF
`cc588b8ed386a24f3f4d70f8d62719e1668df7657b07d40df8ca20c2292c56b6`; independent offline Go maintainer peer `ea7ba6d974eca501646058f18aa2c0e39e54c8303a605fead61d61784525f44b`.
**19/19 read-only HTTPS monitoring endpoints, wrong identity, oversized list, duplicate JSON, wrong CA/name/scope/identifier, redirect and truncation refusals.** Cached amd64 guest on physical AArch64 Kiri, 1 CPU/256 MiB,
network none; synthetic scratch and container removed.
No physical x64 throughput, live cluster, cloud credentials, other targets
or VM/WBC TLS claim. Reproduce using reviewed absolute compiler and
`CWANG=0 WANG_GATE_PREPARE_PEER=1 bash scripts/RunNativeGate.sh 846843be5ecd5c5242ba3dd5083babd7e75cc4d5`
from this HTTPS child; independent test tools only, no application dependency.

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.

## Exact canonical installed receipt

Current immutable public source 8d9d2a96b56ea7c267ab3bcd50c9a7a30be53ea1, exact application v3 lock 5293f15eff020f7aea041ffc244f28784e8a895f21ba39398e1b93c0bbc22391 unchanged, strict retirement19f2689 CWANG=0 Git-only PATH with network denied after acquisition: ok: 12 module(s), 377 function(s), 62 struct(s); ownership: ok (single-owner model). No actual live service/new native claim.
Locked direct package API regenerated: {"curated": 8, "entries": 8, "omittedGlobalDeclarations": 0, "structuralOnly": 0}.
