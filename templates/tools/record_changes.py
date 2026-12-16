"""Commit lessons after editing preferences.md and decisions.md.
Push to the configured remote unless disabled. Write changes_recorded.md in the task directory.
Usage: python3 tools/record_changes.py "<lessons>" [task_directory] [--no-push]
"""
import datetime
import subprocess
import sys
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent.parent


def git(*a, check=True):
    return subprocess.run(["git", "-C", str(PACKAGE), *a], capture_output=True, text=True, check=check)


def main():
    args = [x for x in sys.argv[1:] if x not in ("--不推送", "--no-push")]
    push = len(args) == len(sys.argv) - 1
    if not args:
        sys.exit(__doc__)
    msg, task = args[0], (Path(args[1]).expanduser() if len(args) > 1 else None)

    git("add", "-A")
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        print("No changes. Check preferences.md and decisions.md.")
    else:
        git("commit", "-q", "-m", f"回流：{msg}")
        print("Committed", msg)
        if push and git("remote", check=False).stdout.strip():
            r = git("push", "-q", check=False)
            print("Pushed" if r.returncode == 0 else "Push failed. " + r.stderr.strip())

    if task and task.is_dir():
        sha = git("rev-parse", "--short", "HEAD", check=False).stdout.strip()
        (task / "changes_recorded.md").write_text(
            f"# 已回流\n\n- 时间：{datetime.datetime.now():%Y-%m-%d %H:%M}\n- 内容：{msg}\n- 提交：{sha}\n",
            encoding="utf-8")
        print("Wrote changes_recorded.md in the task directory")


if __name__ == "__main__":
    main()
