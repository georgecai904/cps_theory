"""工程包的三个位置。脚本里一律 `import paths` 取路径，不手写。

  工程包  本文件的上一级目录
  输出包  ${CPS_OUTPUT_ROOT:-~/Desktop/cps_输出包}/<名称>/
          素材/                 输入素材
          <YYYYMMDD_任务名>/    每次任务一个目录（过程和成品）
  发布包  ${CPS_PUBLISH_ROOT:-~/Desktop/cps_发布包}/<名称>/
          <YYYYMMDD_发布名>/    一条要发的内容（平铺，只放成品和 文案.txt）
          <交付名>/            别的要用户动手处理的（上架表、上传包……）

用法：python3 工具/paths.py                 打印输出包路径
      python3 工具/paths.py <任务名>        创建并打印本次任务目录
      python3 工具/paths.py --发布 <发布名>  创建并打印这条内容的发布包目录
      python3 工具/paths.py --交付 <交付名>  创建并打印发布包里的交付目录
"""
import datetime
import os
import sys
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent.parent
NAME = PACKAGE.name
OUTPUT = Path(os.environ.get("CPS_OUTPUT_ROOT") or "~/Desktop/cps_输出包").expanduser() / NAME
MATERIAL = OUTPUT / "素材"
PUBLISH = Path(os.environ.get("CPS_PUBLISH_ROOT") or "~/Desktop/cps_发布包").expanduser() / NAME
ARMORY = Path(os.environ.get("CPS_HOME") or PACKAGE.parent / "cps-theory").expanduser() / "武器库"


def _安全(name):
    return name.replace("/", "／").replace("\\", "＼").replace(":", "：")


def task_dir(task):
    """本次任务目录：<输出包>/<YYYYMMDD>_<任务名>/"""
    d = OUTPUT / f"{datetime.date.today():%Y%m%d}_{_安全(task)}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def 找(pattern):
    """在输出包里找以前的任务目录（如 "*_选题"），按名字排序，最后一个最新"""
    return sorted(OUTPUT.glob(pattern)) if OUTPUT.exists() else []


def publish_dir(name):
    """发布包里一条内容的文件夹；这条内容已经有文件夹就沿用"""
    name = _安全(name)
    if PUBLISH.exists():
        old = sorted(p for p in PUBLISH.iterdir() if p.is_dir() and p.name.split("_", 1)[-1] == name)
        if old:
            return old[-1]
    d = PUBLISH / f"{datetime.date.today():%Y%m%d}_{name}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def 交付(name):
    """要用户动手处理、又不是一条发布内容的东西"""
    d = PUBLISH / _安全(name)
    d.mkdir(parents=True, exist_ok=True)
    return d


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "--发布":
        print(publish_dir(a[1]))
    elif len(a) == 2 and a[0] == "--交付":
        print(交付(a[1]))
    elif len(a) == 1:
        print(task_dir(a[0]))
    else:
        print(OUTPUT)
