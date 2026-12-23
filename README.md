# jpm

[The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md)

[한국어](README.ko.md) · [jihoop](https://github.com/jihoop-lang/jihoop) · [Jihoop Script](https://github.com/jihoop-lang/jihoop-script)

Install programs from [jihoop-lang](https://github.com/jihoop-lang) as native Linux commands. Run
`jpm` for a keyboard-driven browser built with
[jihoop-lang/tui](https://github.com/jihoop-lang/tui), or use the CLI.
The [registry](registry.jpm) opens offline. You can install a project by
repository name before it appears there. jpm fetches the source, reads
`jihoop.jihoop` and runs `jihoop build -O3` or `jihoop-script build -O3`.
The compiler resolves dependencies using the project's `jihoop.lock`.

## Install on Linux

Visit the [jpm website](https://jihoop-lang.github.io/jpm/) to review the [installer](https://jihoop-lang.github.io/jpm/install.sh). Use Linux x86-64 or ARM64 with Git, curl, tar, gzip and GNU coreutils.

```sh
curl -fsSL https://jihoop-lang.github.io/jpm/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
jpm install jsh
jsh
```

The installer checks SHA-256 and links `~/.local/bin/jpm`. It includes a registry snapshot and a private compiler. Run the installer again to upgrade. For a jpm-managed installation, use `jpm update jpm`.

To run jsh in its own window, install [jterm](https://github.com/jihoop-lang/jterm).
You need a Wayland or X11 desktop, Vulkan 1.1 and libxkbcommon. jpm bundles
the fonts from the same gui revision used to build the terminal.

```sh
jpm install jterm
jterm -e jsh
```

## Build from source

Use Linux x86-64 or AArch64 with procfs, Git, curl and a UTF-8 terminal.
jbuild uses the compiler and tui revisions in [jihoop.lock](jihoop.lock).
Leave `JIHOOP` unset to bootstrap that compiler. If you already manage
an older compiler with jpm, select a current
[Jihoop build](https://github.com/jihoop-lang/jihoop) with `JIHOOP`
when updating jpm or installing GUI programs.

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
| s | Discover public projects and refresh the registry |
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

`jpm deps add NAME` checks the registry, then installed sources, then
`jihoop-lang/NAME`. Use `jpm deps add helpers path ../helpers` for local
sources or `jpm deps add helpers git URL tag v1` for Git. Commit the lock
file with the manifest so a fresh checkout gets the same dependencies.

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
jpm outdated
jpm update folio
jpm remove folio
```

`jpm sync` reads [registry.jpm](registry.jpm) from `jihoop-lang/jpm` on
`main`. It also uses curl to look for root `jihoop.jihoop` files in
public jihoop-lang repositories on GitHub. It skips forks, archived and
disabled repositories. The registry supplies bilingual descriptions,
aliases and explicit entries such as the two compilers. Newly discovered
projects use their repository name and default branch. An entry of
`mod.jhp` identifies a source library. Only HTTPS Git sources under
`github.com/jihoop-lang/` are accepted in the official list.

Search and browsing use the last successful snapshot. A failed sync
leaves it intact. You can install a new project without syncing first.
`jpm install NAME` checks the catalog and an existing local path before
trying `jihoop-lang/NAME`. Use `./NAME` for a local path and
`jihoop-lang/NAME` to select the organization explicitly.

| Package | What you get |
| --- | --- |
| `jihoop`, `jihoop-script` | Compilers with their libraries and offline manuals |
| `folio` | Static site generator with starter templates and assets |
| `jbuild` | Build tool and test browser |
| `jsh` | [Jihoop Shell](https://github.com/jihoop-lang/jsh) with pipeline previews |
| `jterm` | Wayland and X11 terminal emulator |
| `gui` | Vulkan window and drawing demo with Korean fonts |
| `jway` | Private headless Wayland compositor |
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

`jpm outdated` compares installed commits with their Git branches, tags
or default HEAD, even when the package version has stayed the same.
It prints one line per change without downloading the new source.
`jpm update --all` builds just those changes, starting with `jihoop` and
`jihoop-script` when they have updates. Both commands skip local paths and
exact `--rev` pins. Each package is published separately. On a failure,
jpm keeps its previous installation, continues with the others and exits
with a nonzero status.

`jpm update NAME` always rebuilds the recorded source, including a local
path. A moving Git reference is refreshed. The new source supplies its
own manifest entry and dependency pins. An explicit `--entry` or
`--rev` stays fixed. `--offline` on install or single-package update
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
  With a custom catalog, unknown bare names never fall back to GitHub.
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
With jterm, gui and tui checked out alongside jpm, `jbuild test workspace/jterm`
installs jterm from a clean Git mirror with the packaged compiler and
checks an offline rebuild. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
