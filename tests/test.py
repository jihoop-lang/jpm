"""Offline CLI and real PTY tests. Every install goes into a temporary prefix."""
import fcntl
import os
from pathlib import Path
import pty
import select
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
import termios
import time

ROOT = Path(__file__).resolve().parents[1]
JPM = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "out/jpm"


def check(*args, code=0, env=None, stdin=""):
    r = subprocess.run([JPM, *args], cwd=work, env=env or config, input=stdin,
                       text=True, capture_output=True, timeout=15)
    assert r.returncode == code, (args, r.returncode, r.stdout, r.stderr)
    return r.stderr if code else r.stdout


def project(folder, text="first", version="1", name="demo"):
    folder.mkdir(exist_ok=True)
    (folder / "jihoop.jihoop").write_text(f'''// app with nonstandard entry
package "{name}" {{ version "{version}"; entry "app.jhp"; }}
''')
    (folder / "app.jhp").write_text(f'''import std.io
fn main(argc: i64, argv: **u8) {{
    io.println("{text}")
    if argc > 1 {{ io.println(argv[1]) }}
}}
''')


def cli():
    assert check("--version") == "jpm 0.1.0\n"
    assert "open a terminal" in check(code=1)
    assert check("list") == "" and not prefix.exists()
    assert "folio" in check("search", "MARKDOWN")
    assert "jtop" in check("search", "단어")
    assert "jihoop-script" in check("info", "jtop")
    path = work / "공백 $(false)"
    project(path)
    check("install", path, "--offline")
    assert (bin_dir / "demo").is_symlink()
    assert check("run", "demo", "--", "- one") == "first\n- one\n"
    assert subprocess.check_output([bin_dir / "demo"]) == b"first\n"
    assert "already installed" in check("install", path, code=1)
    before = (bin_dir / "demo").read_bytes()
    (path / "app.jhp").write_text("fn broken(")
    assert "build failed" in check("update", "demo", code=1)
    assert (bin_dir / "demo").read_bytes() == before
    assert "Version    1" in check("info", "demo")
    assert not list((prefix / "share/jpm").glob("install.tmp.*"))
    project(path, "둘", "2")
    check("update", "demo")
    assert check("run", "demo") == "둘\n"
    assert "Version    2" in check("info", "demo")
    command = bin_dir / "demo"
    target = command.readlink()
    command.unlink()
    command.write_text("keep")
    for op in ["remove", "update", "run"]:
        check(op, "demo", code=1)
        assert command.read_text() == "keep"
    command.unlink()
    command.symlink_to(target)
    shutil.rmtree(path)
    check("remove", "demo")
    assert not command.is_symlink()
    (work / "simple.jhp").write_text("fn main() -> i64 { 42 }")
    check("install", "simple.jhp", "--name", "answer")
    check("run", "answer", code=42)
    check("remove", "answer")
    command.symlink_to("unrelated-missing-file")
    assert "already exists" in check("install", "simple.jhp", "--name", "demo", code=1)
    assert str(command.readlink()) == "unrelated-missing-file"
    command.unlink()
    check("install", "simple.jhp", "--name", "../bad", code=2)
    check("remove", "../bad", code=1)
    check("install", ".", "--entry", "../escape.jhp", code=2)
    assert not (prefix / "bad").exists()
    assert check("list") == ""
    print("CLI, standalone programs, updates, rollback and command ownership passed")


def script():
    compiler = config.get("JIHOOP_SCRIPT") or shutil.which("jihoop-script")
    if not compiler and not (ROOT / "out/jihoop-script").exists():
        print("Jihoop Script tests skipped (set JIHOOP_SCRIPT to enable)")
        return
    folder = work / "script"
    folder.mkdir()
    (folder / "jihoop.jihoop").write_text('package "greet" { entry "main.jhps" version "2" }')
    entry = folder / "main.jhps"
    entry.write_text('println(args[0])')
    check("install", folder)
    check("install", entry, "--name", "standalone")
    for name in ["greet", "standalone"]:
        assert "jihoop-script" in check("info", name)
        entry_data = check("run", name, "--", "한글 !", env=dict(config, PATH=""))
        assert entry_data == "한글 !\n"
        check("remove", name)
    print("Jihoop Script project and standalone builds passed")


def git_packages():
    repo = work / "repo"

    def git(*args):
        return subprocess.check_output(["git", "-C", repo, "-c", "user.name=Test", "-c",
                                       "user.email=test@example.invalid", "-c", "commit.gpgSign=false",
                                       "-c", "core.hooksPath=/dev/null", *args], text=True).strip()

    project(repo)
    git("init", "-q", "-b", "main")
    git("add", ".")
    git("commit", "-qm", "initial")
    first = git("rev-parse", "HEAD")
    git("tag", "-a", "v1", "-m", "tag")
    check("install", repo.as_uri(), "--branch", "main")
    assert first in check("info", "demo")
    project(repo, "second", "2")
    git("commit", "-qam", "new")
    check("update", "demo")
    assert check("run", "demo") == "second\n"
    check("install", repo.as_uri(), "--name", "tagged", "--tag", "v1")
    assert check("run", "tagged") == "first\n"
    shutil.rmtree(repo)
    check("update", "demo", code=1)
    check("update", "demo", "--offline", env=dict(config, PATH=""))
    assert check("run", "demo") == "second\n"
    check("install", repo.as_uri(), "--name", "pinned", "--rev", first, "--offline")
    assert check("run", "pinned") == "first\n"
    for name in ["demo", "tagged", "pinned"]:
        check("remove", name)
    print("Branch updates, annotated tags, commits and offline Git cache passed")


def terminal():
    folder = work / "shelf"
    project(folder, "화면")
    catalog = work / "apps"
    catalog.write_text('app "book" path "shelf" about "Books" ko "도서"\n')
    env = dict(config, JPM_CATALOG=str(catalog))
    assert "book" in check("search", "도서", env=env)

    def resize(w, h):
        fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", h, w, 0, 0))

    def until(text):
        data = b""
        deadline = time.monotonic() + 5
        while text.encode() not in data:
            wait = deadline - time.monotonic()
            assert wait > 0 and select.select([master], [], [], wait)[0], (text, data[-500:])
            data += os.read(master, 65536)
        return data

    def send(text):
        os.write(master, text.encode())

    master, slave = pty.openpty()
    try:
        resize(90, 25)
        original = termios.tcgetattr(slave)
        with subprocess.Popen([JPM], cwd=work, env=env, stdin=slave, stdout=slave, stderr=slave) as p:
            try:
                until("Books")
                assert not termios.tcgetattr(slave)[3] & termios.ICANON
                send("/\x1b[200~도서\x1b[201~\r\r")
                until("Install  book")
                send("n")
                until("Enter  Install")
                assert not (bin_dir / "book").exists()
                send("\ry")
                until("Installed book")
                assert check("run", "book") == "화면\n"
                project(folder, "changed")
                send("uy")
                until("Updated book")
                assert check("run", "book") == "changed\n"
                send("ry")
                until("Removed book")
                assert not (bin_dir / "book").is_symlink()
                send("asimple.jhp\ry")
                until("Installed simple")
                send("ry")
                until("Removed simple")
                send("l")
                until("프로그램")
                resize(30, 9)
                p.send_signal(signal.SIGWINCH)
                until("36 × 13")
                resize(45, 15)
                p.send_signal(signal.SIGWINCH)
                until("프로그램")
                p.terminate()
                until("\x1b[?1049l")
                assert p.wait(4) == 0
                assert termios.tcgetattr(slave) == original
            finally:
                if p.poll() is None:
                    p.kill()
    finally:
        os.close(master)
        os.close(slave)
    print("PTY search, paste, cancel, install, update, remove, resize and terminal restoration passed")


with tempfile.TemporaryDirectory(dir=ROOT / "out") as tmp:
    work = Path(tmp)
    prefix = work / "prefix"
    bin_dir = prefix / "bin"
    config = dict(os.environ, JPM_PREFIX=str(prefix), LC_ALL="C")
    config.pop("JPM_CATALOG", None)
    config.pop("JPM_LANG", None)
    cli()
    script()
    git_packages()
    terminal()
