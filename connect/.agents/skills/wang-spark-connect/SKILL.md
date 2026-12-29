---
name: wang-spark-connect
description: Use Wang's bounded local Spark Connect v4.0.0 finite SQL relation client; understand exact scope and avoid unsafe SQL replay.
---
# Spark Connect
- Read README and generated EN/ZH API. Distinct from Spark REST monitoring and standalone control.
- PrepareExecuteSql requires explicit caller UUIDs/session/operation/user/plan id; SQL is not guaranteed read-only. Do not log query or payload.
- ExecuteSqlLocal only literal 127.0.0.1. Reuse current grpc finite stream and protobuf; no remote plaintext/TLS/credentials, no retry or reattach.
- DecodeExecuteStream validates correlated IDs, unique responses, lengths, row offsets and finite caps; raw Arrow bytes and declared row counts only, no decoder or DataFrame engine.
- No partial result on error, post-dispatch unknown means no replay.
- Compiler c2c478f3 and reviewed grpc0f02cd5/protobuf8609bfb/bytes44e exact. Synthetic17/17 VM/native, pure2/2 each, generated request/Arrow fixture. Never use live service or giant data. Run GenerateGolden.py --check, targeted Golden.test.wang, RunExecutePeer.py.
