import subprocess
import os
import sys

# Force the child Python's stdout to utf-8 so emoji output survives the pipe on Windows.
UTF8_ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}


def run_cli_command(command):
    """Helper to run CLI command and capture output"""
    return subprocess.run(
        command, capture_output=True, text=True, encoding="utf-8", env=UTF8_ENV
    )

def test_add_task():
    result = run_cli_command([sys.executable, "-m", "lib.cli_tool", "add-task", "Alice", "Submit report"])
    assert "📌 Task 'Submit report' added to Alice." in result.stdout

def test_complete_task_with_script(tmp_path):
    """Runs everything in one subprocess so state is shared."""
    script_path = tmp_path / "script.py"
    cwd = os.getcwd().replace("\\", "/")
    script_content = f"""
import sys
sys.path.insert(0, '{cwd}')

from lib.models import Task, User

users = {{}}
user = User("Bob")
users["Bob"] = user
task = Task("Finish lab")
user.add_task(task)
task.complete()
"""
    script_path.write_text(script_content, encoding="utf-8")

    result = subprocess.run(
        [sys.executable, str(script_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=UTF8_ENV,
    )
    assert "✅ Task 'Finish lab' completed." in result.stdout
