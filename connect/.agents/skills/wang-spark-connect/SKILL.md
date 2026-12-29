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
