#!/bin/sh
# The Pages build embeds digests for the exact archives published alongside this script.
set -eu
die() { printf 'jpm: %s\n' "$*" >&2; exit 1; }

main() {
    case "$#:${1-}" in
        0:) prefix=${JPM_PREFIX:-${HOME:?Set HOME or JPM_PREFIX}/.local} ;;
        1:--help) echo 'Usage: sh install.sh [--prefix DIR]'; exit 0 ;;
        2:--prefix) prefix=$2 ;;
        *) die 'Usage: sh install.sh [--prefix DIR]' ;;
    esac
    case "$prefix" in /*) ;; *) die 'Use an absolute installation prefix.' ;; esac
    case "$(uname -s)-$(uname -m)" in
        Linux-x86_64) arch=x86_64; digest=@X86_64@ ;;
        Linux-aarch64|Linux-arm64) arch=aarch64; digest=@AARCH64@ ;;
        *) die 'This installer supports Linux x86-64 and ARM64. For macOS and Windows, see https://jihoop-lang.github.io/jpm/#downloads' ;;
    esac
    version=@VERSION@
    case "$version" in @*) die 'Use install.sh from the built site.' ;; esac
    for tool in curl sha256sum tar gzip mktemp mkdir ln readlink mv rm; do
        command -v "$tool" >/dev/null || die "Install $tool first."
    done
    bin=${prefix%/}/bin
    store=${prefix%/}/share/jpm/releases
    link=$bin/jpm
    old=
    if [ -e "$link" ] || [ -L "$link" ]; then
        old=$(readlink "$link" || true)
        case "$old" in
            "$store"/jpm-v*/bin/jpm) ;;
            *) die "Won't replace $link. Use jpm update jpm for a package-managed installation." ;;
        esac
    fi
    umask 022
    mkdir -p "$store" "$bin"
    name=jpm-v$version-$arch-linux
    dest=$store/$name-$digest
    work=$(mktemp -d "$store/.install.XXXXXXXX")
    trap 'rm -rf "$work"' EXIT
    trap 'exit 1' HUP INT TERM
    if [ ! -d "$dest" ]; then
        curl -q -fsSL --proto '=https' --proto-redir '=https' --retry 2 --connect-timeout 15 \
            "https://jihoop-lang.github.io/jpm/downloads/$name.tar.gz" -o "$work/archive"
        printf '%s  archive\n' "$digest" | (cd "$work" && sha256sum -c -) >/dev/null ||
            die 'Archive checksum mismatch. Download the installer again.'
        tar -xzf "$work/archive" -C "$work"
        mv -T "$work/$name" "$dest"
    fi
    [ ! -L "$dest" ] && [ -x "$dest/bin/jpm" ] && [ -x "$dest/bin/jbuild" ] && [ -x "$dest/bin/jihoop" ] &&
        [ -f "$dest/bin/registry.jpm" ] && [ -f "$dest/lib/std/io.jhp" ] ||
        die "Incomplete installation at $dest"
    if [ -z "$old" ]; then
        ln -sT "$dest/bin/jpm" "$link"
    elif [ "$old" != "$dest/bin/jpm" ]; then
        ln -s "$dest/bin/jpm" "$work/jpm"
        [ "$(readlink "$link")" = "$old" ] || die 'Destination changed during installation.'
        mv -Tf "$work/jpm" "$link"
    fi
    echo "Installed jpm $version at $link"
    if [ "$prefix" != "${HOME-}/.local" ]; then
        echo "Set JPM_PREFIX to $prefix and add $bin to PATH."
    elif [ "$(command -v jpm || true)" != "$link" ]; then
        echo '  export PATH="$HOME/.local/bin:$PATH"'
    fi
    command -v git >/dev/null || echo 'Install Git to fetch packages from the registry.'
    echo 'Try jpm learn for a Jihoop lesson or jpm search to browse packages.'
}
main "$@"
