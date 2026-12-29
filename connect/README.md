# wang-spark-connect

Optional Spark Connect v4.0.0 client for one finite SQL relation ExecutePlan,
not a Spark execution engine, a general DataFrame API, REST monitoring or
standalone submission. Protocol pin: Apache Spark commit
[`fa33ea000a0bda9e5a3fa1af98e8e85b8cc5e4d4`](https://github.com/apache/spark/tree/fa33ea000a0bda9e5a3fa1af98e8e85b8cc5e4d4),
[base.proto](https://github.com/apache/spark/blob/fa33ea000a0bda9e5a3fa1af98e8e85b8cc5e4d4/sql/connect/common/src/main/protobuf/spark/connect/base.proto),
[relations.proto](https://github.com/apache/spark/blob/fa33ea000a0bda9e5a3fa1af98e8e85b8cc5e4d4/sql/connect/common/src/main/protobuf/spark/connect/relations.proto),
[types.proto](https://github.com/apache/spark/blob/fa33ea000a0bda9e5a3fa1af98e8e85b8cc5e4d4/sql/connect/common/src/main/protobuf/spark/connect/types.proto).
Server common response identity fields confirmed against the pinned
[ExecuteResponseObserver](https://github.com/apache/spark/blob/fa33ea000a0bda9e5a3fa1af98e8e85b8cc5e4d4/sql/connect/server/src/main/scala/org/apache/spark/sql/connect/execution/ExecuteResponseObserver.scala).
Source field layout independently implemented; no Apache runtime copied.

- `PrepareExecuteSql(sessionId,operationId,userId,userName,query,planId,observedServerSessionId)`:
  checked canonical UUIDs, explicit positive relation plan ID and non-reattachable
  RequestOption; SQL <=8192 UTF-8 bytes. SQL is caller-selected, **may have
  side effects**, not a read-only SQL parser. Never log payload hex or SQL.
- `ExecuteSqlLocal(endpoint,request,timeoutMs,maxMessages,maxMessageBytes,maxEnvelopeBytes,maxRows)`:
  only literal `127.0.0.1:port`, one bounded h2c RPC, connect+handshake+call one
  deadline, no credentials, remote plaintext, auto-replay, reattach or TLS.
  Uses reviewed wang-grpc finite collection and wang-protobuf wire codec.
- `DecodeExecuteStream`: exact session/operation/server IDs, unique response
  IDs, canonical tags/lengths/unsigned counts, duplicate singular fields rejected,
  at least one ArrowBatch even empty result, optional exact start offsets,
  <=128 messages, <=262144 bytes/message, <=1048576 total envelope bytes,
  <=1,000,000,000 declared rows. Known schema/metrics/observed/progress metadata
  bounded; raw schema retained once; metrics opaque, not interpreted. Unknown
  response types/extensions refused. ResultComplete optional terminal marker
  for explicit non-reattachable request; successful gRPC terminal status
  required, no partial result after any failure. A failed post-dispatch SQL
  may have effects; UnknownOutcome does not imply safe retry.
- ArrowBatch carries raw IPC bytes and **declared** row counts; not automatic Arrow
  decoding, DataFrame evaluation, live server compatibility or query safety.
  Batch data and query result may be sensitive.

Example (only an independently authorized local Spark Connect service; no
service is started by this library):

```wang
import spark_connect;
fn main() {
    const request = spark_connect.PrepareExecuteSql(
        "00112233-4455-6677-8899-aabbccddeeff",
        "11112233-4455-6677-8899-aabbccddeeff",
        "fixture", "", "SELECT 7 AS n", 1, "");
    if (!request.Ok) { return; }
    const result = spark_connect.ExecuteSqlLocal(
        "127.0.0.1:15002", request, 3000, 16, 262144, 1048576, 10000);
    if (!result.Ok) { return; } // never infer safe to retry
    Io.Println(ToString(result.TotalRows)); // declared count, opaque batches
}
```

Actual independent Python TCP/HTTP2/protobuf fixture 17/17 each Mac VM/native,
strict 9 modules/282 functions/35 structs, exact generated request golden
and pure 2/2 each including zero-row, caps, observed ID, no remote dial.
Generated 336-byte Arrow IPC V5 single-int32 streams (values 7,9), and empty
stream fixture based on [Arrow 19.0.0 Message.fbs](https://github.com/apache/arrow/blob/apache-arrow-19.0.0/format/Message.fbs)
and [Schema.fbs](https://github.com/apache/arrow/blob/apache-arrow-19.0.0/format/Schema.fbs).
Exact bytes/hash verified in the initial raw stage; no external Arrow SDK decoded these fixtures,
no Spark JVM or actual Spark execution. Current gRPC bounded message cap is
smaller than normal large Arrow batches; deployment must deliberately choose
appropriate server batch limits, not assume production compatibility.

Reviewed source refs: grpc `0f02cd5d5d63fac67c1a04d9244da78daf2ba200`,
protobuf `8609bfb3ee28944938191b22cbcb41f43a549ec2`, both exact nested
bytes `44e15f7b388dbb69010033fe22d0ef0464b548de`. Compiler 1.0.10
`c2c478f36b688c67527d631694a0358ee41656d6d3d3e941f99ae9c191710292`.
Only one optional subdirectory package; no broad dependency repin.

```sh
python3 -B integration/GenerateGolden.py --check
wang test tests/Golden.test.wang --strict -j1
wang test tests/Golden.test.wang --strict --native -j1
WANG_GATE_COMPILER=wang python3 -B integration/RunExecutePeer.py
```

[English API](docs/api/en/index.html) | [中文 API](docs/api/zh-CN/index.html)

Fresh exact v3 cold consumer Spark Connect source3d2800cd720564795f3d6aee2646906988e7cdc4, grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200, protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2, bytes44e15f7b388dbb69010033fe22d0ef0464b548de (exact explicit named historical dependency, no latest override). Strict9/282/35, actual Mac VM no-network plan and nonloopback refusal. Unchanged lock SHA256 2d20006c9a910290eca35852da8c94aa2cc1471e9517786f901f651274d72852; installed child API9/6 exact direct entries deterministic EN/ZH Check, inventory f98ca08721f4f57e9e596d4f7006f0a71082efe156a023e7aea93531d605eec2. Cache1.3MiB; source actual synthetic17/17 each separate, no live Spark.

### Optional narrow Arrow scalar decoding

DecodeInt32ArrowColumn(batch, expectedName, maxRows) explicitly decodes
one nonnullable signed int32 column from bounded Arrow IPC V5 stream
(<=256KiB, <=65536 rows and <=128 record batches). Exact one named schema,
forward FlatBuffer references/backward vtables with bounded widths/alignment,
plain int32 records, zero validity bitmap/no nulls, exact body and buffers,
8-byte padding, declared row count and EOS. No dictionary, compression,
custom metadata, general Arrow/FlatBuffers, multiple columns, nullable/other
types, other valid but noncanonical layouts, or partial results. Raw response
collection remains available without decoding.

Pure synthetic signed values 7, -17, int32 extrema, empty and malformed
metadata/offset/schema/null/buffer/EOS cases actual VM/native/WBC2/2 each.
Targeted independent real local H2C positive ExecutePlan stream round-trip
then scalar decode 7,9 actual VM/native1/1 each. Strict9 modules/299
functions/37 structs. No external Arrow implementation/live Spark proof.

    python3 -B integration/GenerateScalarGolden.py --check
    wang test tests/Scalar.test.wang --strict -j1
    wang test tests/Scalar.test.wang --strict --native -j1
    wang test tests/Scalar.test.wang --strict --wbc -j1
    WANG_GATE_MODE=ok WANG_GATE_COMPILER=wang python3 -B integration/RunExecutePeer.py
