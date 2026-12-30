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
CWANG=0 wang test tests/Golden.test.wang --strict -j1
CWANG=0 wang test tests/Golden.test.wang --strict --wbc -j1
CWANG=0 WANG_GATE_PROJECT=/path/to/checked-consumer WANG_GATE_COMPILER=wang python3 -B integration/RunExecutePeer.py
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
    CWANG=0 wang test tests/Scalar.test.wang --strict -j1
    CWANG=0 wang test tests/Scalar.test.wang --strict --wbc -j1
    WANG_GATE_MODE=ok CWANG=0 WANG_GATE_PROJECT=/path/to/checked-consumer WANG_GATE_COMPILER=wang python3 -B integration/RunExecutePeer.py

### Exact int64 and binary64 columns

`DecodeInt64ArrowColumn` shares the same bounded, nonnullable V5 scalar
layout admission, returning exact signed integers including values beyond
2^53. `DecodeFloat64ArrowColumn` admits only DOUBLE and returns compact
`Bits:bytes` (eight little-endian bytes per row), not an implicit float list.
Raw bits preserve negative zero, infinities and NaN payload; converting to
floating values on supported lanes may canonicalize NaN. Both reject
cross-type/unsupported layouts, invalid counts and EOS without partial data.
The byte cap also bounds the result; no general Arrow decoder.

Current explicit CWANG=0 compiler 1.0.10 SHA256
`ce3e6a5e5100dbfdc3eb2b5c66ce060cea13f1bd27431954cff15a98b64b31f2`:
wide and affected int32 pure tests each 2/2 VM and WBC, synthetic wide
wire 2/2 VM. Exact stock Linux x86-64 ELF SHA256
`c700d662aa3b7816d8556a9601a94cc7ea8e2506f81840c79b575a6cf2535c05`
built identically with empty PATH, actual two independent h2c peer modes
passed under CWANG=0 and empty child PATH on Kiri ARM64 Linux (amd64
execution, not a physical x64 performance result). No external native
archive or system compiler; historical Mac native tests above predate the
stock-only default policy. No current Mac/Windows stock native claim.

    python3 -B integration/GenerateWideGolden.py --check
    CWANG=0 wang test tests/WideScalar.test.wang --strict -j1
    CWANG=0 wang test tests/WideScalar.test.wang --strict --wbc -j1
    CWANG=0 WANG_GATE_MODE=wide_int64,wide_float64 WANG_GATE_PROJECT=/path/to/checked-consumer WANG_GATE_COMPILER=wang python3 -B integration/RunExecutePeer.py

The independent peer is an optional test driver, not an application build
or runtime dependency. Use native only explicitly on a supported stock
platform with WANG_GATE_LANE=native (or an exact prebuilt stock binary).

Current wide exact v3 cold proof: Spark source90d13c8e8a22d4e70524190bc815073610308c95 + grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200 + protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2 + bytes44e15f7b388dbb69010033fe22d0ef0464b548de. Explicit CWANG=0 strict10/351/45 and actual no-network VM malformed empty IPC refusal for both wide decoders, empty partial result. Four-row lock unchanged SHA256 9ebffb55672fe565aa2ae043e31f6b3516e4e59dd8605f50e9c211692fde6d12; installed API18/12 exact same entries as direct source, deterministic EN/ZH Check, inventory SHA256 8820b52ac5af4b4fa3cd0f80e29cfc8a7ec36288347e3f4e976f62acd60e322c; isolated cache1.6MiB. Native stock execution separate exact synthetic wire receipt, not cold native test or real Spark.

### Exact nullable signed int32 column

`DecodeNullableInt32ArrowColumn` explicitly admits one **nullable** field
of signed int32 in the bounded V5 canonical layout. The existing nonnullable
APIs retain strict rejection. `NullableInt32ColumnResult.Values` is row-aligned;
`Validity` contains ceil(rows/8) compact LSB-first bits (1 = valid), `NullCount`
is exact. A null slot's output value is always zero; a genuine zero is distinct
by its validity bit. Null input payload bytes may be nonzero and are never
returned as values. Multiple record batches are repacked into a single logical
bitmap, including non-byte-aligned boundaries. Missing validity is allowed only
with zero nulls; explicit all-valid and all-null bitmaps supported. Schema, null
count, buffer size/offset, canonical last-byte unused bits, declared total rows
and EOS checked before returning any values/mask; malformed/unsupported input
returns neither partial values nor partial validity. Same 256KiB/65536-row/128
record cap, no compression/dictionary/multi-column/general Arrow SDK. Based on
[Arrow 19 columnar validity bitmap specification](https://arrow.apache.org/docs/19.0/format/Columnar.html#validity-bitmaps).

    python3 -B integration/GenerateNullableGolden.py --check
    CWANG=0 wang test tests/NullableScalar.test.wang --strict -j1
    CWANG=0 wang test tests/NullableScalar.test.wang --strict --wbc -j1
    CWANG=0 WANG_GATE_MODE=nullable_int32 WANG_GATE_PROJECT=/path/to/checked-consumer WANG_GATE_COMPILER=wang python3 -B integration/RunExecutePeer.py

Current exact compiler 1.0.10 SHA256
`f53016a392856729590194a02263f88c58ca3fbe30e0b8d2163335134beb3e18`;
nullable/affected prior int32 and wide pure tests 6/6 each VM/WBC, independent
H2C wire VM3/3 nullable/wide/int32 and strict10/356/46. No real Spark JVM.
Clean-environment stock Linux amd64 ELF SHA256
`3f11c6dc7a746d86e810651a5431ac95fee7db377f029514b557c6dbd588c9bd`;
actual native independent peer 3/3 nullable, prior wide and prior int32,
child only CWANG=0/PATH empty on Kiri ARM64 server (amd64 target execution,
not physical x64 throughput). No user archive or external compiler.

Current nullable exact v3 cold proof: Spark source154010775c9869662a8b88243f5bd991eefeeef1 + grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200 + protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2 + bytes44e15f7b388dbb69010033fe22d0ef0464b548de. Explicit CWANG=0 strict10/356/46, actual no-network VM empty malformed IPC rejection and no partial value or mask. Four-row lock unchanged SHA256 98fcdc4cfb81bde991825c58a81450bebb4f0e5787da45f2e48645cf552982bf; installed API20/14 exact same direct entries deterministic EN/ZH Check, inventory SHA256 3661d2ecb86f7685f0f594d9c47e51f5f843b14a4763e5d30e33f9d59070d2f2. Isolated cache1.7MiB; actual stock native wire proof separately scoped, not cold native execution or real Spark.

### Exact nonnullable UTF-8 column

`DecodeUtf8ArrowColumn` explicitly admits one named nonnullable plain Utf8
field in the bounded Arrow IPC V5 stream. Three canonical buffers: absent
validity (zero nulls), int32 offsets of length rows+1, and exact byte data.
Offsets start at zero, never decrease, end at exact data length, and each
individual string segment must be valid UTF-8. A valid aggregate that splits
one multibyte character across two rows is rejected. Empty strings (including
all-empty records), empty record, embedded NUL, multibyte text and emoji are
preserved as values; zero rows is distinct from one empty string. All metadata,
body alignment, record counts, declared total rows and EOS checked before
returning the row-aligned `Values:List<string>`. No partial list on failure.
Same 256KiB/65536 rows/128 records limits; rejects nullable, Binary, LargeUtf8,
Utf8View, dictionaries, compression, other layouts and general Arrow decoding.
Based on [Arrow 19 variable-size binary layout](https://arrow.apache.org/docs/19.0/format/Columnar.html#variable-size-binary-layout).

    python3 -B integration/GenerateUtf8Golden.py --check
    CWANG=0 wang test tests/Utf8Scalar.test.wang --strict -j1
    CWANG=0 wang test tests/Utf8Scalar.test.wang --strict --wbc -j1
    CWANG=0 WANG_GATE_MODE=utf8_text WANG_GATE_PROJECT=/path/to/checked-consumer WANG_GATE_COMPILER=wang python3 -B integration/RunExecutePeer.py

Exact stock compiler 1.0.10 SHA256
`f53016a392856729590194a02263f88c58ca3fbe30e0b8d2163335134beb3e18`;
affected UTF8/nullable/wide/int32 pure VM/WBC each8/8, local independent wire
VM4/4, strict10/359/47. Clean-environment stock Linux amd64 ELF SHA256
`6d527726b47c0c79d6d8dfe9297dbaa607ad41bba1da4d374af73b690a542b1e`, actual
native wire4/4 on Kiri ARM64 server (amd64 target execution, not physical
x64 throughput), child only CWANG=0 and PATH empty. No external archive,
external system compiler, actual Spark or general Arrow SDK.

Current Utf8 exact v3 cold proof: Spark source44b31427416a5875706662d29be4f5747b71d477 + grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200 + protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2 + bytes44e15f7b388dbb69010033fe22d0ef0464b548de. Explicit CWANG=0 strict10/359/47, actual no-network VM empty malformed IPC rejection and no partial strings. Four-row lock unchanged SHA256 f451196b240d1877cf913d4703d9f6c4940694a6e928ce23fb035e2d09e93ac1; installed API22/16 exact same direct entries deterministic EN/ZH Check, inventory SHA256 c3674e368117553ce646c13cbabde118dd59bb31338325685fe1d448f11d0fea. Isolated cache1.7MiB; actual stock native wire proof separately scoped, not cold native execution or real Spark.

The peer runner now requires an explicit ordinary checked consumer directory when no exact native binary is supplied. Copy `integration/ExecutePeer.wang` into that consumer as its entry and change the first relative source import to `import SparkConnect;`; install exact SparkConnect, Grpc, Protobuf and ByteCodec rows together from reviewed commits. The runner does not change manifests or infer source identity.

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.

## Exact canonical installed receipt

Current immutable public source 8d9d2a96b56ea7c267ab3bcd50c9a7a30be53ea1, exact application v3 lock a9e8721e4358382e1b04ec1cac2dcea580d39afecad128c8391f287d18b0bae6 unchanged, strict retirement19f2689 CWANG=0 Git-only PATH with network denied after acquisition: ok: 10 module(s), 385 function(s), 51 struct(s); ownership: ok (single-owner model). No actual live service/new native claim.
Locked direct package API regenerated: {"curated": 16, "entries": 22, "omittedGlobalDeclarations": 0, "structuralOnly": 6}.
