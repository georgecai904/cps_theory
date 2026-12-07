"""回流：把本次学到的东西提交进工程包的 git，有远端就推送，并在任务目录留下 已回流.md。
先手动更新 偏好.md / 结论.md，再运行：
  python3 工具/回流.py "<学到了什么>" [本次任务目录] [--不推送]
"""
import datetime
import subprocess
import sys
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent.parent


def git(*a, check=True):
    return subprocess.run(["git", "-C", str(PACKAGE), *a], capture_output=True, text=True, check=check)


def main():
    args = [x for x in sys.argv[1:] if x != "--不推送"]
    push = "--不推送" not in sys.argv
    if not args:
        sys.exit(__doc__)
    msg, task = args[0], (Path(args[1]).expanduser() if len(args) > 1 else None)

    git("add", "-A")
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        print("工程包没有改动（偏好.md / 结论.md 写了吗？）")
    else:
        git("commit", "-q", "-m", f"回流：{msg}")
        print("已提交：", msg)
        if push and git("remote", check=False).stdout.strip():
            r = git("push", "-q", check=False)
            print("已推送" if r.returncode == 0 else "推送失败：" + r.stderr.strip())

    if task and task.is_dir():
        sha = git("rev-parse", "--short", "HEAD", check=False).stdout.strip()
        (task / "已回流.md").write_text(
            f"# 已回流\n\n- 时间：{datetime.datetime.now():%Y-%m-%d %H:%M}\n- 内容：{msg}\n- 提交：{sha}\n",
            encoding="utf-8")
        print("已在任务目录写 已回流.md")


if __name__ == "__main__":
    main()
