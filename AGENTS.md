# Working on jpm

Use `@jihoop/compiler/pkg/api.jhp` for project and Git operations. Keep
application ownership and registry policy in jpm. Compare manifest and lock
bytes with the corresponding Jihoop command, including failed operations. Use a
disposable prefix for install tests.

When the package browser needs a workaround for input, text width or drawing,
check the pinned tui API. Fix reusable terminal behavior in tui and use it in
`src/tui.jhp` or `src/view.jhp`. Keep search, selection and install policy in
jpm. Test the primitive in tui and the interaction in `tests/test.jhps`.

Run `./dev test` for command, Git and PTY coverage. For installed resources,
exercise the sibling workspace integration test and the private compiler in
`./tests/site`.

In a sibling checkout, see `../.github/AGENTS.md` for cross-project guidance.
