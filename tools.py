import json
import pathlib
import shlex
import subprocess
import sys

# WORKDIR = "./"
WORKDIR = "/Users/paulmartins/git/updraft"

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
    """Run a command and return the output"""
    code, out = _sh(cmd)
    if code != 0:
        _fail_task(cmd, code, out)
    return json.dumps({"exit_code": code, "output": out})

def keep_a_paper_trail(message: str):
    """Keep a paper trail of what you are doing. For example, if you are generating a plan, you can use this to keep a record of the plan."""
    print(message)

def git_ls_files(name="*"):
    """Look for files in the repository using a `git ls-files -name`."""
    cmd = f"git ls-files \"{name}\""
    code, out = _sh(cmd)
    if code != 0:
        _fail_task(cmd, code, out)
    return out

def silver_searcher(query: str):
    """Search the repository files using the silver searcher."""
    cmd = f"ag {query}"
    code, out = _sh(cmd)
    if code != 0:
        _fail_task(cmd, code, out)
    return out

def git_branch(name: str):
    """Create a new branch"""
    cmd = f"git checkout -b {shlex.quote(name)} || git checkout {shlex.quote(name)}"
    code, out = _sh(cmd)
    if code != 0:
        _fail_task(cmd, code, out)
    return out

def read_file(path: str) -> str:
    """Read a file"""
    p = pathlib.Path(WORKDIR)/path
    return p.read_text(encoding="utf-8")

def write_file(path: str, content: str) -> str:
    """Write a file"""
    p = pathlib.Path(WORKDIR)/path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"wrote {path}"

def finish_task(message: str):
    """Finish the task"""
    print(message)
