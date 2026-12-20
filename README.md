# jpm

[한국어](README.ko.md) · [jihoop](https://github.com/jihoop-lang/jihoop) · [Jihoop Script](https://github.com/jihoop-lang/jihoop-script)

Install programs written in either language as native Linux commands. Run
`jpm` for a keyboard-driven browser built with
[jihoop-lang/tui](https://github.com/jihoop-lang/tui), or use the CLI.
The catalog opens offline. Installation builds the selected source with
`jihoop build -O3` or `jihoop-script build -O3`.

## Start

Use Linux x86-64 or AArch64 with procfs, Git, a UTF-8 terminal and
[jihoop 0.9.0](https://jihoop-lang.github.io/jihoop/#install).
Install [Jihoop Script](https://jihoop-lang.github.io/jihoop-script/#install)
to build `.jhps` programs. The first build downloads the two dependencies
pinned in [jihoop.lock](jihoop.lock).

```sh
./dev
out/jpm
```

| Key | Action |
| --- | --- |
| ↑ ↓ or j k | Select a program |
| Tab | Switch between all and installed programs |
| / | Search names, descriptions and compilers. Enter keeps the filter and Esc clears it. |
| a | Type or paste a local path or Git URL |
| Enter | Install or update the selection |
| r | Remove the selected command |
| y or n | Confirm or cancel a change |
| x | Leave the browser and run the installed program |
| l | Switch between English and Korean |
| ? or q | Show shortcuts or quit |

Try a local project or one of the five [catalog entries](src/catalog.jhp).
To install jpm itself, use `out/jpm install .` from this checkout.
Keep the checkout for future updates.

```sh
export PATH="$HOME/.local/bin:$PATH"
out/jpm install .
jpm search
jpm install folio
jpm run folio -- --version
jpm info folio
jpm update folio
jpm remove folio
```

For a Script example, run `jpm install jtop` and pipe text into
`printf 'one two one\n' | jpm run jtop`. Once built, the installed program
runs without its compiler. `jpm run` works even when the install directory
is absent from PATH.

## Sources and updates

```sh
jpm install ./my-project
jpm install ./hello.jhp --name greet
jpm install ./report.jhps
jpm install https://github.com/jihoop-lang/tui.git --branch main
jpm list
```

A directory or Git repository uses the name, version and entry from
`jihoop.jihoop`. Use `--entry relative/file.jhps` or `--entry relative/file.jhp`
to select a file explicitly. A file defaults to its stem. `--name NAME`
sets the command name. For Git, use HTTPS or an absolute `file:///` URL.
Select a branch, tag or exact lowercase commit with `--branch`, `--tag` or
`--rev`. The default is the remote HEAD. Use `./name` for a directory that
shares a catalog name.

`jpm update NAME` rebuilds the recorded source and refreshes a moving Git
reference. A pinned revision stays fixed. `--offline` on install or update
also tells the compiler to use cached dependencies. Offline Git installs
need a cached `--rev`. Offline updates use the installed commit.
Only install sources you trust. The compiler resolves project dependencies
as on a normal build, and installed programs run with your privileges.

## Configuration

- `JPM_PREFIX` defaults to `$HOME/.local`. Use an absolute directory.
  Commands in `bin/` point into `share/jpm/apps/NAME/`. Each installation
  holds a program and a source receipt. Changes are serialized. An update
  exchanges the two files together only after the new build succeeds.
  Removal leaves source trees and the Git cache in `share/jpm/sources/` intact.
- `JIHOOP` and `JIHOOP_SCRIPT` select the compilers. Otherwise jpm looks
  beside its executable and then on PATH. For development, `./dev` also
  recognizes sibling checkouts of both compilers.
- `JPM_LANG=ko` or `JPM_LANG=en` sets the initial TUI language.
- `JPM_CATALOG` selects a local file in place of the built-in catalog.
  Relative paths start beside the catalog. Use one declaration per command.
  Optional fields follow the order shown here.

```text
app "hello" path "./hello.jhp" about "Say hello" ko "인사하기"
app "report" path "./tools" entry "sales.jhps" about "Summarize sales"
app "palette" git "https://github.com/jihoop-lang/tui.git" branch "main"
```

Run `./dev test` with Python 3 for CLI, local Git and pseudo-terminal tests.
Script cases run when the Script compiler is available. Tests use temporary
prefixes. See [LICENSE](LICENSE) for the Apache 2.0 license.
