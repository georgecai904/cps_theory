"""Generate a CPS engineering package from a template.
Example: python3 tools/create_package.py coffee-video --deliverable "A coffee video"
Use a scenario directory name and optionally specify a parent directory.
"""
import argparse
import datetime
import re
import shutil
import subprocess
import sys
from pathlib import Path

母包 = Path(__file__).resolve().parent.parent


def 读场景(名):
    f = 母包 / "scenarios" / 名 / "scenario.md"
    if not f.exists():
        有 = sorted(p.name for p in (母包 / "scenarios").iterdir() if (p / "scenario.md").exists())
        sys.exit(f"Unknown scenario {名}. Available options: {', '.join(有)}")
    正文 = f.read_text(encoding="utf-8").split("\n---\n", 1)
    return 正文[1].strip() if len(正文) == 2 else 正文[0].strip()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("名称")
    p.add_argument("--产出", "--deliverable", required=True)
    p.add_argument("--场景", "--scenario", default="general")
    p.add_argument("--位置", "--location", default=str(母包.parent))
    a = p.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.名称):
        sys.exit("名称用英文小写字母, 数字和连字符，如 coffee-video")
    目标 = Path(a.位置).expanduser() / a.名称
    if 目标.exists():
        sys.exit(f"{目标} already exists. No files were overwritten.")

    工作流 = 读场景(a.场景)
    模板 = 母包 / "templates"
    shutil.copytree(模板 / "tools", 目标 / "tools", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for f in ("preferences.md", "decisions.md"):
        shutil.copy2(模板 / f, 目标 / f)
    shutil.copy2(模板 / "gitignore", 目标 / ".gitignore")
    附件 = 母包 / "scenarios" / a.场景 / "attachments"
    if 附件.is_dir():
        shutil.copytree(附件, 目标, dirs_exist_ok=True)

    宪法 = (模板 / "constitution.md").read_text(encoding="utf-8")
    for k, v in {"名称": a.名称, "日期": f"{datetime.date.today():%Y-%m-%d}", "产出": a.产出,
                 "场景": a.场景, "工作流": 工作流}.items():
        宪法 = 宪法.replace("{{" + k + "}}", v)
    (目标 / "AGENTS.md").write_text(宪法, encoding="utf-8")
    (目标 / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")

    git = lambda *x: subprocess.run(["git", "-C", str(目标), *x], capture_output=True, text=True)
    if shutil.which("git"):
        git("init", "-q")
        git("add", "-A")
        r = git("commit", "-q", "-m", f"Create {a.名称} (scenario {a.场景})")
        状态 = "Git initialized and committed" if r.returncode == 0 else "Git initialized but commit failed: " + r.stderr.strip()
    else:
        状态 = "Git unavailable, skipping version control"

    sys.path.insert(0, str(目标 / "tools"))
    import paths
    print(f"Engineering package {目标} ({状态})")
    print(f"Output package {paths.OUTPUT} (created on demand)")
    print(f"Publication package {paths.PUBLISH} (created on demand)")
    print("Next, customize the Scenario Workflow section in the package's AGENTS.md.")


if __name__ == "__main__":
    main()
