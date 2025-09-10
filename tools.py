import json
import shlex
import subprocess
import sys
import logging

WORKDIR = "./"

class CommandFailedError(Exception):
    """Raised when a command fails with non-zero exit code"""
    def __init__(self, cmd: str, exit_code: int, output: str):
        self.cmd = cmd
        self.exit_code = exit_code
        self.output = output
        super().__init__(f"Command failed with exit code {exit_code}: {cmd}")

def _sh(cmd: str) -> tuple[int, str]:
    logging.debug(f'Executing command: {cmd}')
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
    logging.error(error_msg)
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

def aider_edit(message: str, files: list[str], extra: str = ""):
    """
    Invoke aider once with a single instruction and a focused file list.
    Example: aider --message "add retries to api.py" api.py tests/test_api.py
    """
    file_args = " ".join(shlex.quote(f) for f in files)
    cmd = f"aider --message {shlex.quote(message)} {file_args} --no-stream --yes-always {extra} --model o3-mini"
    code, out = _sh(cmd)
    if code != 0:
        _fail_task(cmd, code, out)
    return json.dumps({"exit_code": code, "cmd": cmd, "output": out})
