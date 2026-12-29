---
name: wang-spark-connect
description: Use Wang's bounded local Spark Connect v4.0.0 finite SQL relation client; understand exact scope and avoid unsafe SQL replay.
---
# Spark Connect
- Read README and generated EN/ZH API. Distinct from Spark REST monitoring and standalone control.
- PrepareExecuteSql requires explicit caller UUIDs/session/operation/user/plan id; SQL is not guaranteed read-only. Do not log query or payload.
- ExecuteSqlLocal only literal 127.0.0.1. Reuse current grpc finite stream and protobuf; no remote plaintext/TLS/credentials, no retry or reattach.
- DecodeExecuteStream validates correlated IDs, unique responses, lengths, row offsets and finite caps; raw Arrow bytes and declared row counts by default, no implicit decoder or DataFrame engine.
- No partial result on error, post-dispatch unknown means no replay.
- Compiler c2c478f3 and reviewed grpc0f02cd5/protobuf8609bfb/bytes44e exact. Synthetic17/17 VM/native, pure2/2 each, generated request/Arrow fixture. Never use live service or giant data. Run GenerateGolden.py --check, targeted Golden.test.wang, RunExecutePeer.py.

Fresh exact v3 cold consumer Spark Connect source3d2800cd720564795f3d6aee2646906988e7cdc4, grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200, protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2, bytes44e15f7b388dbb69010033fe22d0ef0464b548de (exact explicit named historical dependency, no latest override). Strict9/282/35, actual Mac VM no-network plan and nonloopback refusal. Unchanged lock SHA256 2d20006c9a910290eca35852da8c94aa2cc1471e9517786f901f651274d72852; installed child API9/6 exact direct entries deterministic EN/ZH Check, inventory f98ca08721f4f57e9e596d4f7006f0a71082efe156a023e7aea93531d605eec2. Cache1.3MiB; source actual synthetic17/17 each separate, no live Spark.

- Optional DecodeInt32ArrowColumn: exactly one named nonnullable signed int32 plain IPC V5 column, <=256KiB/65536 rows/128 records, strict offset/table/width/body/row/EOS; rejects nulls/compression/dictionary/other layouts. Pure VM/native/WBC2/2 each and actual H2C positive1/1 each decode7,9. GenerateScalarGolden.py --check, targeted Scalar.test.wang and WANG_GATE_MODE=ok peer. Not general Arrow SDK or live Spark proof.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->

- Wider scalar decoders: DecodeInt64ArrowColumn exact signed64; DecodeFloat64ArrowColumn exact raw binary64 little-endian Bits bytes (8/row, no implicit float conversion, NaN payload preserved). Same strict single nonnullable V5 layout and caps; no partial values. GenerateWideGolden.py --check then explicit CWANG=0 WideScalar.test.wang VM/WBC and WANG_GATE_MODE=wide_int64,wide_float64 synthetic VM. Actual stock Linux x64 target 2/2 with empty child PATH, Kiri ARM64 host; not physical throughput or Mac/Windows stock proof. Historical native tests above pre-policy. See README exact compiler/ELF hashes.

Current wide exact v3 cold proof: Spark source90d13c8e8a22d4e70524190bc815073610308c95 + grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200 + protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2 + bytes44e15f7b388dbb69010033fe22d0ef0464b548de. Explicit CWANG=0 strict10/351/45 and actual no-network VM malformed empty IPC refusal for both wide decoders, empty partial result. Four-row lock unchanged SHA256 9ebffb55672fe565aa2ae043e31f6b3516e4e59dd8605f50e9c211692fde6d12; installed API18/12 exact same entries as direct source, deterministic EN/ZH Check, inventory SHA256 8820b52ac5af4b4fa3cd0f80e29cfc8a7ec36288347e3f4e976f62acd60e322c; isolated cache1.6MiB. Native stock execution separate exact synthetic wire receipt, not cold native test or real Spark.

- Nullable signed int32: DecodeNullableInt32ArrowColumn returns row-aligned Values (zeroed null slots), exact NullCount and compact validity bytes (LSB-first 1=valid). Separate nullable schema only; absent bitmap only at zero null count; validate all offsets/counts/EOS before exposing values. Same caps; no general Arrow SDK. Explicit CWANG=0 GenerateNullableGolden.py --check and NullableScalar.test.wang VM/WBC plus mode nullable_int32 independent peer. Prior nonnullable APIs unchanged.
- Actual nullable scoped stock0 native Linux amd64 target peer3/3 including prior wide/int32, pure affected VM/WBC6/6 each; exact compiler/ELF in README. No physical x64 benchmark or real service.

Current nullable exact v3 cold proof: Spark source154010775c9869662a8b88243f5bd991eefeeef1 + grpc0f02cd5d5d63fac67c1a04d9244da78daf2ba200 + protobuf8609bfb3ee28944938191b22cbcb41f43a549ec2 + bytes44e15f7b388dbb69010033fe22d0ef0464b548de. Explicit CWANG=0 strict10/356/46, actual no-network VM empty malformed IPC rejection and no partial value or mask. Four-row lock unchanged SHA256 98fcdc4cfb81bde991825c58a81450bebb4f0e5787da45f2e48645cf552982bf; installed API20/14 exact same direct entries deterministic EN/ZH Check, inventory SHA256 3661d2ecb86f7685f0f594d9c47e51f5f843b14a4763e5d30e33f9d59070d2f2. Isolated cache1.7MiB; actual stock native wire proof separately scoped, not cold native execution or real Spark.

- Plain nonnullable Utf8: DecodeUtf8ArrowColumn returns exact row-aligned string list, distinguishing empty string/zero rows and preserving NUL/UTF8. Strict monotonic 32-bit offsets, exact buffer/data/EOS, validate each string separately, no partial. Same caps; rejects Binary, LargeUtf8, Utf8View, dictionary, nullable and compression. GenerateUtf8Golden.py --check + explicit CWANG=0 Utf8Scalar.test.wang VM/WBC and utf8_text wire peer. Actual affected pure VM/WBC8/8 each + wire VM/stock Linux amd64 target4/4 each; Kiri ARM64 server, no real Spark or physical throughput. Exact current compiler/ELF hashes in README.
