# jpm

> **Archived.** Build [Jihoop from main](https://github.com/jihoop-lang/jihoop)
> and use `jihoop tool search` or `jihoop install jsh`. Jihoop builds from source
> and keeps its own installation records. See the [migration guide](https://github.com/jihoop-lang/jihoop/blob/main/docs/tools.md).
> The instructions below describe the last standalone version.

[The Jihoop Project](https://jihoop-lang.github.io/) · [Contributing](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.md)

[한국어](README.ko.md) · [jihoop](https://github.com/jihoop-lang/jihoop) · [Jihoop Script](https://github.com/jihoop-lang/jihoop-script)

Install programs from [jihoop-lang](https://github.com/jihoop-lang) as native commands on Linux x86-64 and ARM64, macOS ARM64 or Windows x64. Run
`jpm` for a keyboard-driven browser built with
[jihoop-lang/tui](https://github.com/jihoop-lang/tui), or use the CLI.
The [registry](registry.jpm) opens offline. You can install a project by
repository name before it appears there. jpm installs GitHub release
packages or asks [jbuild](https://github.com/jihoop-lang/jbuild) to build
from source. It manages downloads, installation records and commands.

New to Jihoop? Install jpm below, then [try a lesson or run your first project](#try-jihoop).

## Install on Linux

See the [Linux instructions](https://jihoop-lang.github.io/jpm/#linux) or read the [installer](https://jihoop-lang.github.io/jpm/install.sh).
The installer needs curl, GNU tar, gzip and coreutils. It accepts `sha256sum` from GNU coreutils or Ubuntu 26.04's uutils.
Install Git to fetch programs such as jsh.

```sh
curl -fsSL https://jihoop-lang.github.io/jpm/install.sh | sh &&
export PATH="$HOME/.local/bin:$PATH" &&
jpm doctor
```

The installer checks SHA-256 and links `~/.local/bin/jpm`. It includes a
registry snapshot, jbuild and a Jihoop compiler for private use. Run the
installer again to upgrade. For a jpm-managed installation, use `jpm update jpm`.

To try the [jsh shell](https://jihoop-lang.github.io/jsh/), run

```sh
jpm install jsh
jsh
```

To run jsh in its own window, install [jterm](https://github.com/jihoop-lang/jterm).
You need a Wayland desktop, Vulkan 1.1 and libxkbcommon. The package
includes the fonts from the locked gui revision. Only display tests need jway.

```sh
jpm install jterm
jterm -e jsh
```

## Install on macOS and Windows

Download the [macOS ARM64](https://jihoop-lang.github.io/jpm/#macos) or
[Windows x64](https://jihoop-lang.github.io/jpm/#windows) archive
and [SHA256SUMS](https://jihoop-lang.github.io/jpm/downloads/SHA256SUMS) to
the same directory. Each archive contains jpm, the registry, jbuild, the
Jihoop compiler, its libraries and its offline documentation. Keep the
extracted directory together. Run the commands below in the download directory.

On macOS, use Terminal.

```sh
bundle=jpm-v0.3.0-aarch64-macos
awk -v name="$bundle.tar.gz" '$2 == name' SHA256SUMS |
  shasum -a 256 -c - &&
tar -xzf "$bundle.tar.gz" &&
export PATH="$HOME/.local/bin:$PWD/$bundle/bin:$PATH" &&
jpm doctor
```

On Windows, use PowerShell.

```powershell
& {
  $ErrorActionPreference = 'Stop'
  $bundle = 'jpm-v0.3.0-x86_64-windows'
  $file = "$bundle.tar.gz"
  $hash = (Get-FileHash $file -Algorithm SHA256).Hash
  if ("$hash  $file" -notin (Get-Content .\SHA256SUMS)) {
    throw 'Checksum mismatch'
  }
  tar.exe -xzf $file
  if ($LASTEXITCODE) { throw 'Extraction failed' }
  $bin = "$env:USERPROFILE\.local\bin"
  $env:Path = "$bin;$PWD\$bundle\bin;$env:Path"
  jpm.exe doctor
}
```

The PATH changes last for this terminal session. Keep the user package
directory first so managed commands take precedence over the bundled tools.
To upgrade the bundle, extract the new version in a fresh directory and
update PATH. User packages stay in `JPM_PREFIX`. Install Git and curl for
online installs. The registry browser and local native builds work offline.

## Try Jihoop

The jpm 0.3.0 website bundle includes Jihoop 0.19.0. Try the first lesson
in the same terminal. At the prompt, enter `6 * 7` to count the lanterns.
Use `:hint` for a clue or `:quit` to stop.

```sh
jpm learn --en
```

Use `jpm learn --list` to see the lessons, or `jpm learn --en 6` to try
the proof. When the compiler suggests `jihoop learn`, you can use
`jpm learn` with the same arguments. For Korean, use `jpm learn --ko`.
If jpm already manages a Jihoop compiler, it takes precedence over the
bundle. Update it or set `JIHOOP` to a Jihoop 0.19.0 executable.

To start a project, choose a new directory name. Run the remaining commands
after `jpm init` succeeds.

```sh
jpm init gardens
cd gardens
jpm run .
```

The starter prints `Hello, jihoop!`. Replace the one line in `src/main.jhp`
with the following program. Run `jpm run .` again to see 1, 4 and 9. Change
the last number in the range to 4 and predict the extra line.

```jihoop
fn square(n) = n * n
for n in 1..=3 { println(square(n)) }
```

The dot selects the `jihoop.jihoop` in this directory. jpm asks the
compiler to run its entry using local dependencies and leaves installed
commands alone. For uncached dependencies, run `jpm deps fetch` first.
A `.jhps` entry requires Jihoop Script. Use `jpm run . -- "two words"`
to pass one argument. `jpm run NAME` still runs an installed command.
Run only code you trust. Programs and lesson answers run with your privileges.

## Build on macOS ARM64 or Windows x64

Start in a jpm checkout with Git, a native [Jihoop compiler](https://github.com/jihoop-lang/jihoop)
and [jbuild](https://github.com/jihoop-lang/jbuild) on PATH. Use a UTF-8
terminal for the browser. GitHub downloads also use curl. Each program
must support the current OS. The official jsh shell runs on Linux and
macOS. The Wayland programs above require Linux.

On macOS, run the following from a shell.

```sh
export JIHOOP="$(command -v jihoop)"
export JBUILD="$(command -v jbuild)"
jihoop fetch
jbuild build
out/jpm search folio
out/jpm install . --source --offline
export PATH="$HOME/.local/bin:$PATH"
jpm doctor
```

On Windows, use PowerShell.

```powershell
$env:JIHOOP = (Get-Command jihoop.exe).Source
$env:JBUILD = (Get-Command jbuild.exe).Source
$env:JPM_PREFIX = "$env:USERPROFILE\.local"
jihoop.exe fetch
jbuild.exe build
.\out\jpm.exe search folio
.\out\jpm.exe install . --source --offline
$env:Path = "$env:JPM_PREFIX\bin;$env:Path"
jpm.exe doctor
```

These examples install jpm from the checkout. Keep it for subsequent
updates. Install Jihoop Script as well to build `.jhps` programs. If
moving a standalone jpm build elsewhere, keep [registry.jpm](registry.jpm)
next to the executable for offline browsing.

## Choose a binary or source

For a program in `jihoop-lang`, jpm resolves the requested Git commit and
looks for a package for that commit, CPU and OS in the latest GitHub
release. With `--tag` it checks that tag's release. It verifies the SHA-256,
archive contents, package identity, revision and executable architecture
before switching commands. A binary install skips the source checkout,
jbuild and the compilers. Git is needed to resolve moving references.

The release filename is `NAME-COMMIT-TARGET.tar.gz`, with a matching
`.sha256` file. The targets are `x86_64-linux`, `aarch64-linux`,
`aarch64-macos` and `x86_64-windows`. jpm checks the native ELF, Mach-O
or PE header and decodes gzip with [compress](https://github.com/jihoop-lang/compress).
It accepts only regular files and directories in USTAR, with limits of
64 MiB compressed and 256 MiB of file data. Package installation needs
no external tar or checksum command.

The [jpm release packages](https://github.com/jihoop-lang/jpm/releases) for all four targets include the
command and registry. For a first install, use the
[website bundles](https://jihoop-lang.github.io/jpm/).
They also include jbuild and Jihoop for building programs from source.
To install jpm 0.3.0 from source, use Jihoop 0.19.0 and jbuild 0.2.0
or later. Earlier jbuild versions cannot read the desktop `target`
declarations in [release.jbuild](release.jbuild).

If the release has no checksum for this build, jpm asks `jbuild stage` to
prepare one host installation. A download or validation error stops the
install and preserves the previous command. Choose a method explicitly
on install or when updating a single package.

```sh
jpm install folio --source
jpm info folio
jpm update folio --binary
```

`--binary` requires a matching release. `--source` skips release requests.
The selected method is saved for future updates. Use `--auto` to restore
automatic selection. `jpm info NAME` shows the installed format and saved method.
Local paths, other Git hosts, `--entry` overrides and additional commands
such as `jlogs` always use source. A registry entry for its repository's
main command, such as `jihoop-script`, can use a release when the packaged
entry matches. Jihoop's existing standalone releases use a different format,
so jpm builds Jihoop from source. Libraries remain source checkouts.
The program's `jihoop.jihoop`, `jihoop.lock` and optional `release.jbuild`
determine what jbuild stages. It skips development targets and test fixtures.
See [the recipe guide](https://github.com/jihoop-lang/jbuild#install-a-program-or-publish-a-release).

## Build from source on Linux

Use Linux x86-64 or AArch64 with procfs, Git, curl and a UTF-8 terminal.
jbuild uses the compiler, tui and compress revisions in [jihoop.lock](jihoop.lock).
Leave `JIHOOP` unset to bootstrap that compiler. If you already manage
an older compiler with jpm, select a current
[Jihoop build](https://github.com/jihoop-lang/jihoop) with `JIHOOP`
when updating jpm or installing GUI programs.

```sh
git clone https://github.com/jihoop-lang/jihoop.git
git clone https://github.com/jihoop-lang/jbuild.git
./jbuild/bootstrap
export PATH="$PWD/jbuild/out:$PWD/jihoop/out:$PATH"
git clone https://github.com/jihoop-lang/jpm.git
cd jpm
jbuild build
out/jpm
```

## Browser shortcuts

| Key | Action |
| --- | --- |
| ↑ ↓ or j k | Select a program |
| Tab | Switch between all and installed programs |
| / | Search names, descriptions and compilers. Enter keeps the filter and Esc clears it. |
| a | Type or paste a name, local path or Git URL |
| s | Discover public projects and refresh the registry |
| Enter | Install or update the selection |
| Tab during confirmation | Cycle through Auto, Binary and Source for eligible programs |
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

If a repository discovered by `jpm sync` also contains a program, install
it with `jpm install NAME --entry demo.jhp --name sample`. Updates to
`sample` keep that entry. The registry still shows the repository's default.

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
| `jem` | [Jem](https://github.com/jihoop-lang/jem), a Linux editor with an integrated terminal for Wayland. Install `jihoop-script` for extensions. |
| `jsh` | [Jihoop Shell](https://github.com/jihoop-lang/jsh) with pipeline previews on Linux and macOS |
| `jterm` | Wayland terminal emulator |
| `gui` | Vulkan window and drawing demo with Korean fonts |
| `jway` | Private headless Wayland compositor |
| `tui` | Interactive terminal gallery |
| `jpm` | This package manager and its registry |
| `compress` | Source library for DEFLATE, zlib, gzip and checksums |
| `image` | Source library for reading images into RGBA pixels |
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
Use `jpm path tui` to locate a source checkout. For a binary installation
without cached sources, first run `jpm update tui --source`.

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
`jpm update --all` installs just those changes, starting with `jihoop`,
`jihoop-script` and `jbuild` when they have updates. Both commands skip local paths and
exact `--rev` pins. Each package is published separately. On a failure,
jpm keeps its previous installation, continues with the others and exits
with a nonzero status.

`jpm update NAME` refreshes a moving reference or rebuilds a local path.
An explicit `--entry` or `--rev` stays fixed. With `--offline`, jpm
rechecks cached binaries and source builds use cached dependencies.
Offline Git installs need a cached `--rev`. Offline updates use the installed
commit. Only install packages you trust. Installed programs run with your privileges.

## Configuration

- `JPM_PREFIX` defaults to `$HOME/.local`. Windows falls back to
  `%USERPROFILE%\.local` when HOME has no absolute drive or share path.
  Use an absolute directory. Each command in `bin/` runs its program in
  `share/jpm/apps/NAME/`. Linux and macOS use symbolic links and exchange
  directories after staging. Windows uses a native `NAME.exe` launcher,
  verifies its digest before changing it, and keeps a backup until the
  new directory is in place. Close running programs before updating or
  removing them on Windows. Windows library references use `.path` files,
  so Developer Mode is unnecessary. `jpm path NAME` prints the library's
  source directory.
  Treat Git checkouts under `share/jpm/sources/` as read-only. Installed
  source libraries use them. Removal keeps source trees and verified
  archives under `share/jpm/binaries/` for offline reuse.
- `JBUILD` selects the builder for source installations. Otherwise jpm
  checks beside its executable, then its managed jbuild, then PATH.
- `JIHOOP` and `JIHOOP_SCRIPT` select the compilers. Otherwise jpm checks
  its managed compilers, beside its executable, then PATH. For development, `jbuild build` also
  recognizes sibling checkouts of both compilers.
- `JPM_LANG=ko` or `JPM_LANG=en` sets the language of the browser,
  lessons and Jihoop project hints. A lesson's explicit language flag wins.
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

The website build links to published downloads during local previews. Pages
CI builds all four archives on Linux and checks their checksums, contents
and executable formats. This includes the Apple Silicon builds of jpm,
jbuild and Jihoop. On Windows, CI also extracts the Windows archive to
`out/bundle` and runs `jbuild test bundle/tools`.

Run `jbuild test portable` on any supported host to exercise installation,
argument passing, rollback, ownership and local dependencies without a shell
or Jihoop Script. On Linux, run `jbuild test` with Jihoop Script to check
the CLI, Git registry and package updates in temporary prefixes. The terminal tests use the
[shared PTY driver](https://github.com/jihoop-lang/tui/tree/main/testing) from tui.
`jbuild test release` uses local Git repositories and simulated downloads.
With jterm, gui, tui, image and compress checked out alongside jpm,
`jbuild test workspace/jterm` checks a clean source install and an offline
rebuild without jway.
`jbuild test workspace/installer` repeats this with private development
tools locally and with the actual website installer in Pages CI.
See [LICENSE](LICENSE) and [NOTICE](NOTICE).
