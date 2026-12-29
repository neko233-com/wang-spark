# wang-spark Agent guidance

Read [.agents/skills/wang-spark/SKILL.md](.agents/skills/wang-spark/SKILL.md).
Canonical Wang const/var, PascalCase, @Test. Exact reviewed HTTP dependency.
Incremental local tests only, no Actions or large data. Never submit jobs,
kill tasks, contact real cluster, retrieve private logs/credentials or open
remote plaintext connection as part of monitoring tests.

<!-- wang-cwang-policy:v1 -->
## Native dependency policy

- Default validation is explicit `CWANG=0`. Prefer `CWANG=0 wang check .` and only the affected VM/WBC or supported stock native tests. Keep normal Wang packages free of unnecessary system toolchain/library dependencies.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected, separately documented external C/native-adapter build (such as a reviewed TLS archive or FFI); it is not the normal/default validation gate. Preserve exact dependency pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v1 -->
