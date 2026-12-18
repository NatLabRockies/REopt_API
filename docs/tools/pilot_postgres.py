import os
import secrets
import shutil
import socket
import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def temporary_postgres(bin_dir: Path):
    bin_dir = bin_dir.resolve(strict=True)
    suffix = ".exe" if os.name == "nt" else ""
    executables = {name: bin_dir / f"{name}{suffix}" for name in ("postgres", "initdb", "pg_ctl")}
    environment = {key: value for key, value in os.environ.items() if not key.upper().startswith("PG")}

    def run(name, *args, **kwargs):
        return subprocess.run(
            [str(executables[name]), *map(str, args)], check=True, env=environment,
            cwd=bin_dir, text=True, **kwargs,
        )

    version = run("postgres", "--version", capture_output=True).stdout.strip()
    if not version.startswith(("postgres (PostgreSQL) 18.", "postgres (PostgreSQL) 18 ")):
        raise RuntimeError(f"Pilot requires PostgreSQL 18; found {version}")

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
    username = f"pilot_{secrets.token_hex(8)}"
    password = secrets.token_hex(24)
    work = Path(tempfile.mkdtemp(prefix="reopt-docs-pg-")).resolve()
    data = work / "data"
    started = False
    try:
        password_file = work / "pw"
        password_file.write_text(password + "\n", encoding="ascii")
        try:
            run("initdb", "-D", data, "-U", username, f"--pwfile={password_file}",
                "--auth=scram-sha-256", "--encoding=UTF8", "--no-locale", timeout=60, capture_output=True)
        except subprocess.CalledProcessError as error:
            raise RuntimeError(f"Disposable PostgreSQL initdb failed: {error.stderr.strip()}") from error
        finally:
            password_file.unlink()

        log = work / "server.log"
        startup = work / "startup.log"
        try:
            # A Windows postmaster can inherit pg_ctl's pipe handles even when it logs to a file.
            with startup.open("w", encoding="utf-8") as output:
                run("pg_ctl", "-D", data, "-l", log, "-o", f"-h 127.0.0.1 -p {port}",
                    "-w", "-t", "20", "start", timeout=30, stdout=output, stderr=subprocess.STDOUT)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
            detail = (log if log.exists() else startup).read_text(encoding="utf-8", errors="replace")
            raise RuntimeError(f"Disposable PostgreSQL startup failed: {detail.strip()}") from error
        started = True
        yield {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": "postgres",
            "HOST": "127.0.0.1",
            "PORT": port,
            "USER": username,
            "PASSWORD": password,
            "OPTIONS": {"sslmode": "disable", "connect_timeout": 5},
        }, data
    finally:
        if started or (data / "postmaster.pid").exists():
            run("pg_ctl", "-D", data, "-w", "-t", "20", "-m", "fast", "stop", timeout=30)
        shutil.rmtree(work)
