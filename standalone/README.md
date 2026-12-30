# wang-spark-standalone (opt-in diagnostic control)

English | [简体中文](README-CN.md) | [API (EN)](docs/api/en/index.html) | [API (中文)](docs/api/zh-CN/index.html)

Separate typed Spark standalone REST v1 submission/status **diagnostic
loopback** package. Root wang-spark remains read-only monitoring; control
is a separate explicit import. No real Spark service, actual JAR launch,
remote credentials, user job mutation, kill or Spark Connect/DataFrame
execution. Plaintext HTTP only, use disposable synthetic local peer, not
production master. Refer to [Spark Standalone REST protocol](https://spark.apache.org/docs/3.5.7/spark-standalone.html)
and [response model](https://github.com/apache/spark/blob/v3.5.8/core/src/main/scala/org/apache/spark/deploy/rest/SubmitRestProtocolResponse.scala).

## Explicit approval and exact plan

1. Caller independently chooses reviewed exact artifact URI, Java class,
   Spark master and local REST endpoint. `SubmissionSpec`: canonical
   lexical `file:/...jar` URI (no authority, traversal, URL or arbitrary
   executable type), approved exact main class (no Spark internal deploy
   launcher), exact `spark://127.0.0.1:port`, app name/client version,
   driver memory128..4096MiB, cores1..16, up to32 args each≤1024 bytes.
   Empty environmentVariables, five fixed sparkProperties
   (master/app.name/deployMode=cluster/driver.memory/driver.cores).
   No arbitrary property injection, environment secrets, resource download,
   shell/launch command or actual local file read. Avoid sensitive args.
2. `BuildSubmission(endpoint,spec,approvedArtifact,approvedMainClass,approvedMaster)`
   builds pure JSON bytes≤48KiB, fingerprint SHA256 binding exact
   REST endpoint and exact request bytes. This is not remote idempotency,
   execution authority or immutable server artifact custody. Caller owns
   prior explicit policy approval and must retain exact fingerprint.
3. `SubmitLocal(...approvedFingerprint,admitted,timeoutMs)` rebuilds typed
   plan, requires explicit admitted and exact fingerprint (no arbitrary
   body input, no stale spec/endpoint acceptance). Exactly one POST to
   local `/v1/submissions/create`, no implicit retry, redirect or replays.
   Known result only explicit protocol success with safe driver ID or
   well-formed explicit rejection with absent ID. Unexpected HTTP status/
   media, malformed/duplicate or truncated response after attempt is
   `UnknownOutcome=true`; reconcile externally before any repeat.
   `Ok` is submission receipt, not successful job or completion.
4. `StatusLocal(endpoint,id,timeoutMs)`: exact safe driver ID,
   GET /v1/submissions/status/{id}, exact matched returned submissionId
   and known state enum; explicit success=false negative. No automatic
   polling or kill. Return typed outcome, no remote message or host logs.

Pure `DecodeCreateResponse` / `DecodeStatusResponse` validate schema
independently; no network or proof of nondispatch from malformed pure data.
Strict JSON cap64KiB, depth8, tokens4096, keys64, duplicate decoded keys
and non-int64 numeric lexemes rejected. Response wire max128KiB, whole
request timeout1..60000ms. No general artifact verification or cluster
authorization; a real driver executes code and allocates resources. Do
not point this diagnostic implementation at any real cluster.

## Exact dependency, verification

Use typed Git child `standalone={ git_package={origin="https://github.com/neko233-com/wang-spark",branch="main",subdir="standalone"} }`
in an app-owned lock. HTTP dependency declared at exact
`10438542735efc1cada32c6839fe6da36e35032d`; fresh app must explicitly
install reviewed child and HTTP origin exact pins, no lock drift.
The child independently uses root HTTP only; no root Spark or TLS import.

```sh
wang check .
wang test tests/Standalone.test.wang --strict -j 1
wang test tests/Standalone.test.wang --strict --native -j 1
WANG_GATE_COMPILER=wang python3 -B integration/RunLocalPeer.py
python3 -B tools/GenerateApi.py --wang-root ../../wang --wang <reviewed-compiler>
# append --check for deterministic API check
```

Actual exact Wang1.0.10 macOS arm64 SHA256
`b0f1664c7dc80e63d75d9bc056843f7ec85a7c25c75868f59c0381fcb2a8baed`:
strict independent package8 modules/282 functions/47 structs, pure
VM/native4/4 each. Independent Python synthetic actual local peer13/13
each: accepted JSON create, explicit rejection, HTTP503, malformed
response, escaped duplicate key, 302 refusal, truncation, status success,
wrong ID/notfound, and denied/fingerprint/artifact mismatch **no connection**.
Exact VM/native synthetic approval fingerprint separately identical without
socket. No actual artifact existed, was read, or executed; no real Spark
master/cluster/job, user credentials, native Windows/Linux or TLS control.
Exact reviewed HTTP source archive; owned build/fixture output removed.

Generated exact checked API10 declarations/9 individually reviewed bilingual
supported contracts/1 structural-only, two global initializers omitted.
Both locale anchors and byte-identical Check pass; no secret or absolute
local path included.

Actual public exact cold child source `eaddbcdb4a90e406b642c3ab1d7cbd89bc1a5857`
selected standalone and root same-source, HTTP exact10438542. Three-row
v3 application lock SHA256
`64926eb00fe5692a37a87d2a474853dbc39edd3f675055266c24fb2643ac194d`
byte-identical; strict installed consumer9 modules/283 functions/47 structs,
ownership and actual no-network fingerprint VM plan passed. Installed child
provenance inventory `6d95c283c9c9e15b4831142ae5954bfdf848116be5be24f681ac01f52dcbb69c`
matches all ten direct entries (9 reviewed,1 structural), both locale
anchors and deterministic Check. Same frozen compiler, no submission,
no Spark master or real artifact; isolated public cache removed.

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.
