"""从 CPS Theory 模板生成工程包。
用法：python3 工具/创建工程包.py <名称> --产出 "<一句话>" [--场景 通用] [--位置 ~/CPS]
  名称：英文小写加连字符（如 coffee-video）
  场景：场景库/ 里的目录名，默认 通用
  位置：工程包放在哪，默认和母包同级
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
    f = 母包 / "场景库" / 名 / "场景.md"
    if not f.exists():
        有 = sorted(p.name for p in (母包 / "场景库").iterdir() if (p / "场景.md").exists())
        sys.exit(f"没有场景「{名}」。可选：{'、'.join(有)}")
    正文 = f.read_text(encoding="utf-8").split("\n---\n", 1)
    return 正文[1].strip() if len(正文) == 2 else 正文[0].strip()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("名称")
    p.add_argument("--产出", required=True)
    p.add_argument("--场景", default="通用")
    p.add_argument("--位置", default=str(母包.parent))
    a = p.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.名称):
        sys.exit("名称用英文小写字母、数字和连字符，如 coffee-video")
    目标 = Path(a.位置).expanduser() / a.名称
    if 目标.exists():
        sys.exit(f"{目标} 已经存在，不覆盖")

    工作流 = 读场景(a.场景)
    模板 = 母包 / "模板"
    shutil.copytree(模板 / "工具", 目标 / "工具", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for f in ("偏好.md", "结论.md"):
        shutil.copy2(模板 / f, 目标 / f)
    shutil.copy2(模板 / "gitignore", 目标 / ".gitignore")
    附件 = 母包 / "场景库" / a.场景 / "附件"
    if 附件.is_dir():
        shutil.copytree(附件, 目标, dirs_exist_ok=True)

    宪法 = (模板 / "宪法.md").read_text(encoding="utf-8")
    for k, v in {"名称": a.名称, "日期": f"{datetime.date.today():%Y-%m-%d}", "产出": a.产出,
                 "场景": a.场景, "工作流": 工作流}.items():
        宪法 = 宪法.replace("{{" + k + "}}", v)
    (目标 / "AGENTS.md").write_text(宪法, encoding="utf-8")
    (目标 / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")

    git = lambda *x: subprocess.run(["git", "-C", str(目标), *x], capture_output=True, text=True)
    if shutil.which("git"):
        git("init", "-q")
        git("add", "-A")
        r = git("commit", "-q", "-m", f"创建工程包：{a.名称}（场景：{a.场景}）")
        状态 = "已 git init 并提交" if r.returncode == 0 else "已 git init，提交失败：" + r.stderr.strip()
    else:
        状态 = "没有 git，跳过版本管理"

    sys.path.insert(0, str(目标 / "工具"))
    import paths
    print(f"工程包：{目标}（{状态}）")
    print(f"输出包：{paths.OUTPUT}（用到时再建）")
    print(f"发布包：{paths.PUBLISH}（用到时再建）")
    print("下一步：在工程包里把 AGENTS.md 的「场景工作流」改成你的场景")


if __name__ == "__main__":
    main()
