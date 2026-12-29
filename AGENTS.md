# wang-spark Agent guidance

Read [.agents/skills/wang-spark/SKILL.md](.agents/skills/wang-spark/SKILL.md).
Canonical Wang const/var, PascalCase, @Test. Exact reviewed HTTP dependency.
Incremental local tests only, no Actions or large data. Never submit jobs,
kill tasks, contact real cluster, retrieve private logs/credentials or open
remote plaintext connection as part of monitoring tests.
