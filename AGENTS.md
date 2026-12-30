# wang-spark Agent guidance

Read [.agents/skills/wang-spark/SKILL.md](.agents/skills/wang-spark/SKILL.md).
Canonical Wang const/var, PascalCase, @Test. Exact reviewed HTTP dependency.
Incremental local tests only, no Actions or large data. Never submit jobs,
kill tasks, contact real cluster, retrieve private logs/credentials or open
remote plaintext connection as part of monitoring tests.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->

## Canonical migration receipt

Current PascalCase `Spark`, `SparkHttps`, `SparkStandalone`, `SparkConnect`, `WangHttp`, `WangHttps` aliases. Exact HTTP efa2511f6d8a63b89f3a1be14b043e4e487c2206, Grpc b683ff523ecc9e17b8f255c877e67de019bf3a5e, Protobuf 424228994b2a2643febdc9fdae63f76eec260403 and ByteCodec e5fda831df8bcdfb8f518cdf58fb2223ad042fce. CWANG=0 Mac strict retirement19f2689 ownership clean root5/5, standalone4/4, Connect10/10 golden/Arrow VM; five deterministic fixture generators check, independent h2c wire wide_int64/truncated_grpc2/2 actual local VM. Exact Connect external three-row v3 lock 73927976d873b122a2a898d268f435abe7dfb1d12e9fed70c90057755fe4600a; root/standalone lock0e39112199310492c535e636b1a3dee7b972a9ec15af1ed6b323c0bb41fbd8b4. Historical source/pin receipts remain version-bound, no live Spark or new TLS/native claim.
