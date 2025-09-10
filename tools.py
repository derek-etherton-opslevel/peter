import json
import shlex
import subprocess

WORKDIR = "./"

def _sh(cmd: str) -> tuple[int, str]:
    p = subprocess.run(cmd, shell=True, cwd=WORKDIR,
                       capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr)

def run_cmd(cmd: str):
    code, out = _sh(cmd)
    return json.dumps({"exit_code": code, "output": out})

def repo_files(glob="**/*"):
    cmd = f"git ls-files {glob}"
    code, out = _sh(cmd)
    print(f"Command: {cmd}")
    print(f"Return code: {code}")
    print(f"Output: '{out}'")
    if code != 0:
        return []
    return out.strip().splitlines()

def git_branch(name: str):
    code, out = _sh(f"git checkout -b {shlex.quote(name)} || git checkout {shlex.quote(name)}")
    return out

def aider_edit(message: str, files: list[str], extra: str = ""):
    """
    Invoke aider once with a single instruction and a focused file list.
    Example: aider --message "add retries to api.py" api.py tests/test_api.py
    """
    file_args = " ".join(shlex.quote(f) for f in files)
    cmd = f"aider --message {shlex.quote(message)} {file_args} --no-stream --yes-always {extra}"
    code, out = _sh(cmd)
    return json.dumps({"exit_code": code, "cmd": cmd, "output": out})
