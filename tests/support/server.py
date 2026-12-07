"""Own one isolated Java server and always release its resources."""

from contextlib import contextmanager
import os
from pathlib import Path
import shutil
import socket
import subprocess
from tempfile import TemporaryDirectory
import time

import requests


SERVER = Path(__file__).resolve().parents[2] / "server"


def java_executable() -> str:
    home = os.environ.get("JAVA_HOME")
    candidate = str(Path(home) / "bin/java") if home else shutil.which("java")
    if not candidate or not Path(candidate).is_file():
        raise RuntimeError("Install JDK 17+ and set JAVA_HOME or add java to PATH")
    return str(Path(candidate).resolve())


def wait_ready(process, log_path: Path, timeout: float = 15) -> None:
    deadline = time.monotonic() + timeout
    with requests.Session() as http:
        http.trust_env = False
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise RuntimeError(f"Java server exited: {log_path.read_text()}")
            try:
                response = http.get("http://127.0.0.1:7000/", timeout=0.3)
                if response.status_code == 200:
                    return
            except requests.RequestException:
                time.sleep(0.1)
            time.sleep(0.1)
    raise RuntimeError(f"Java server startup timeout: {log_path.read_text()}")


def stop_server(process) -> None:
    if process.poll() is not None:
        process.stdin.close()
        return
    try:
        process.stdin.write("stop\n")
        process.stdin.flush()
        process.wait(timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        process.terminate()
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=3)
    finally:
        process.stdin.close()


@contextmanager
def running_server():
    # Do not connect to or stop somebody else's listener.
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 7000))
    with TemporaryDirectory(prefix="task6-server-") as directory:
        work = Path(directory)
        for jar in SERVER.glob("*.jar"):
            shutil.copy2(jar, work / jar.name)
        log_path = work / "server.log"
        with log_path.open("w") as log:
            process = subprocess.Popen(
                [java_executable(), "-jar", "HomeTask04Java.jar"],
                cwd=work,
                stdin=subprocess.PIPE,
                stdout=log,
                stderr=subprocess.STDOUT,
                text=True,
            )
            try:
                wait_ready(process, log_path)
                yield process
            finally:
                stop_server(process)
