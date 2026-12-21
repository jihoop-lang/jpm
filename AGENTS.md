# Working on jpm

Use `@jihoop/compiler/pkg/api.jhp` for project and Git operations. Keep
application ownership and registry policy in jpm. Compare manifest and lock
bytes with the corresponding Jihoop command, including failed operations. Use a
disposable prefix for install tests.

Run `./dev test` for command, Git and PTY coverage. For installed resources,
exercise the sibling workspace integration test and the private compiler in
`./tests/site`.

In a sibling checkout, see `../.github/AGENTS.md` for cross-project guidance.
