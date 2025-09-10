import json
import pathlib
import shlex
import subprocess
import sys

WORKDIR = "./"

class CommandFailedError(Exception):
    """Raised when a command fails with non-zero exit code"""
    def __init__(self, cmd: str, exit_code: int, output: str):
        self.cmd = cmd
        self.exit_code = exit_code
        self.output = output
        super().__init__(f"Command failed with exit code {exit_code}: {cmd}")

def _sh(cmd: str) -> tuple[int, str]:
    p = subprocess.run(cmd, shell=True, cwd=WORKDIR,
                       capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr)

def _fail_task(cmd: str, exit_code: int, output: str):
    """Mark task as failed and print error details"""
    error_msg = f"""
🚨 TASK FAILED 🚨
Command: {cmd}
Exit Code: {exit_code}
Output: {output}
==========================================
"""
    print(error_msg, file=sys.stderr)
    raise CommandFailedError(cmd, exit_code, output)

def run_cmd(cmd: str):
    code, out = _sh(cmd)
    if code != 0:
        _fail_task(cmd, code, out)
    return json.dumps({"exit_code": code, "output": out})

def repo_files(glob="**/*"):
    cmd = "git ls-files"
    code, out = _sh(cmd)
    if code != 0:
        _fail_task(cmd, code, out)
    return out.strip().splitlines()

def git_branch(name: str):
    cmd = f"git checkout -b {shlex.quote(name)} || git checkout {shlex.quote(name)}"
    code, out = _sh(cmd)
    if code != 0:
        _fail_task(cmd, code, out)
    return out

def read_file(path: str) -> str:
    p = pathlib.Path(WORKDIR)/path
    return p.read_text(encoding="utf-8")

def write_file(path: str, content: str) -> str:
    p = pathlib.Path(WORKDIR)/path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"wrote {path}"
