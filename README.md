# jpm

[The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md)

[한국어](README.ko.md) · [jihoop](https://github.com/jihoop-lang/jihoop) · [Jihoop Script](https://github.com/jihoop-lang/jihoop-script)

Install programs from [jihoop-lang](https://github.com/jihoop-lang) as native Linux commands. Run
`jpm` for a keyboard-driven browser built with
[jihoop-lang/tui](https://github.com/jihoop-lang/tui), or use the CLI.
The [registry](registry.jpm) opens offline. Installation builds the selected source with
`jihoop build -O3` or `jihoop-script build -O3`.

## Install on Linux

Visit the [jpm website](https://jihoop-lang.github.io/jpm/) to review the [installer](https://jihoop-lang.github.io/jpm/install.sh). Use Linux x86-64 or ARM64 with Git, curl, tar, gzip and GNU coreutils.

```sh
curl -fsSL https://jihoop-lang.github.io/jpm/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
jpm install jsh
jsh
```

The installer checks SHA-256 and links `~/.local/bin/jpm`. It includes a registry snapshot and a private compiler. Run the installer again to upgrade. For a jpm-managed installation, use `jpm update jpm`.

## Build from source

Use Linux x86-64 or AArch64 with procfs, Git, a UTF-8 terminal and
a current [jihoop source build](https://github.com/jihoop-lang/jihoop).
The first build downloads the two dependencies pinned in [jihoop.lock](jihoop.lock).

```sh
git clone https://github.com/jihoop-lang/jihoop.git
git clone https://github.com/jihoop-lang/jbuild.git
./jbuild/bootstrap
export PATH="$PWD/jbuild/out:$PATH"
git clone https://github.com/jihoop-lang/jpm.git
cd jpm
jbuild build
out/jpm
```

| Key | Action |
| --- | --- |
| ↑ ↓ or j k | Select a program |
| Tab | Switch between all and installed programs |
| / | Search names, descriptions and compilers. Enter keeps the filter and Esc clears it. |
| a | Type or paste a name, local path or Git URL |
| s | Refresh the jihoop-lang registry |
| Enter | Install or update the selection |
| r | Remove the selected command |
| y or n | Confirm or cancel a change |
| x | Leave the browser and run the installed program |
| l | Switch between English and Korean |
| ? or q | Show shortcuts or quit |

## Project dependencies

Create a project with `jpm init`. Run `jpm deps` to see direct dependencies and pinned Git commits. The resolver shares `jihoop.jihoop` and `jihoop.lock` with the compiler.

Both CLIs use Jihoop's package frontend for parsing, resolution, Git
checkouts and file updates. For a sibling Git repository, use
`jpm deps fetch --local libmath ../libmath` to obtain the pinned commit.
`jpm deps update libmath --local ../libmath` refreshes the pin using the
declared Git selector. Other Git dependencies must already be cached.
`jpm deps path libmath` prints the project dependency's directory without
downloading files or changing the lock. Use `jpm path libmath` for the copy
installed under your jpm prefix.

```sh
jpm init demo
cd demo
jpm deps add libmath
jpm deps
jpm deps fetch --offline
jpm deps path libmath
jpm deps update libmath
jpm deps remove libmath
```

`add NAME` looks in the registry first, then uses the recorded source of an installed package. Use `jpm deps add helpers path ../helpers` for local sources or `jpm deps add helpers git URL tag v1` for Git. Fetch remote sources once before working offline. Commit the lock file with your manifest.

`jpm install`, `jpm update` and `jpm remove` manage user installations. Run `jpm doctor` to check managed commands and library links. Rebuild from local sources with `jpm update NAME --offline`.

## The jihoop-lang registry

To install jpm itself from GitHub and keep it up to date with `jpm update jpm`,
run the following from the checkout. To work on a local build instead, use
`out/jpm install .` and keep this directory for updates.

```sh
export PATH="$HOME/.local/bin:$PATH"
out/jpm install jpm
jpm sync
jpm search
jpm install folio
jpm run folio -- --version
jpm info folio
jpm update folio
jpm remove folio
```

`jpm sync` reads [registry.jpm](registry.jpm) from the main branch of
`jihoop-lang/jpm`. Only HTTPS Git sources under `github.com/jihoop-lang/`
are accepted. A failed sync leaves the previous list in place. The list
ships with jpm, so sync is optional. If you copied just the binary, run
`jpm sync` once. To install a new project before it is listed, specify the
organization explicitly, as in `jpm install jihoop-lang/folio`.

| Package | What you get |
| --- | --- |
| `jihoop`, `jihoop-script` | Compilers with their libraries and offline manuals |
| `folio` | Static site generator with starter templates and assets |
| `jsh` | [Jihoop Shell](https://github.com/jihoop-lang/jsh) with pipeline previews |
| `tui` | Interactive terminal gallery |
| `jpm` | This package manager and its registry |
| `libmath` | A source library of checked proofs |
| `jlogs`, `jsales`, `jtop` | Script tools for HTTP logs, CSV sales reports and word counts |

jpm preserves existing commands. If you already have a compiler, keep using
it. To build Script programs with a new one, run `jpm install jihoop-script`.
Then run `jpm install jtop` and pipe text into
`printf 'one two one\n' | jpm run jtop`. Once built, the installed program
runs without its compiler. `jpm run` works even when the install directory
is absent from PATH.

After `jpm install libmath`, compilers installed by jpm can resolve
`@libmath/`. With an existing jihoop compiler, run
`jihoop add libmath path "$(jpm path libmath)"` in a project. The path
follows updates and is local to your machine. For a portable dependency,
follow the [libmath instructions](https://github.com/jihoop-lang/libmath#use-the-package).
`jpm path tui` also gives you the source directory for the tui library.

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
  Commands in `bin/` point into `share/jpm/apps/NAME/`. An update exchanges
  the installed directory and its receipt only after staging succeeds.
  Treat Git checkouts under `share/jpm/sources/` as read-only. Installed
  source libraries use them. Removing a package keeps its source tree.
- `JIHOOP` and `JIHOOP_SCRIPT` select the compilers. Otherwise jpm checks
  its managed compilers, beside its executable, then PATH. For development, `jbuild build` also
  recognizes sibling checkouts of both compilers.
- `JPM_LANG=ko` or `JPM_LANG=en` sets the initial TUI language.
- `JPM_CATALOG` selects a local file in place of the default registry.
  Relative paths start beside the catalog. Use one declaration per command.
  Optional fields follow the order shown here.

```text
app "hello" path "./hello.jhp" about "Say hello" ko "인사하기"
app "report" path "./tools" entry "sales.jhps" about "Summarize sales"
app "palette" git "https://github.com/jihoop-lang/tui.git" branch "main"
library "helpers" path "./helpers" entry "mod.jhp"
```

Use `jbuild test --list` to see every case and its location in the [test plan](build.jbuild).
Read the setup and expectations with `jbuild test --show install/rollback`.
Run `jbuild test install/rollback` for just that case or `jbuild test install` for the group.

Run `jbuild test` with Jihoop Script to check the CLI, Git registry and
package updates in temporary prefixes. The terminal tests use the
[shared PTY driver](https://github.com/jihoop-lang/tui/tree/main/testing) from tui.
See [LICENSE](LICENSE) for the Apache 2.0 license.
