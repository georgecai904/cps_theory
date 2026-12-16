"""Resolve paths with import paths. Never hardcode local roots.
PACKAGE is the root above the tools directory. OUTPUT and PUBLISH use the package name.
Override with CPS_OUTPUT_ROOT and CPS_PUBLISH_ROOT. Inputs go under 素材/.
Run paths.py to print OUTPUT or pass a name for a dated task folder.
Use --publish NAME for a flat folder with the finished item and copy.txt.
Use --delivery NAME for listing sheets, upload bundles and other user action items.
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
ARMORY = Path(os.environ.get("CPS_HOME") or PACKAGE.parent / "cps-theory").expanduser() / "armory"


def _安全(name):
    return name.replace("/", "／").replace("\\", "＼").replace(":", "：")


def task_dir(task):
    """Create a dated task directory in OUTPUT."""
    d = OUTPUT / f"{datetime.date.today():%Y%m%d}_{_安全(task)}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def 找(pattern):
    """Search OUTPUT by pattern and sort by name, newest dated match last."""
    return sorted(OUTPUT.glob(pattern)) if OUTPUT.exists() else []


def publish_dir(name):
    """Reuse a publication folder if available, otherwise create one."""
    name = _安全(name)
    if PUBLISH.exists():
        old = sorted(p for p in PUBLISH.iterdir() if p.is_dir() and p.name.split("_", 1)[-1] == name)
        if old:
            return old[-1]
    d = PUBLISH / f"{datetime.date.today():%Y%m%d}_{name}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def 交付(name):
    """Create a directory for other items requiring user action."""
    d = PUBLISH / _安全(name)
    d.mkdir(parents=True, exist_ok=True)
    return d


find_tasks = 找
delivery_dir = 交付


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] in ("--publish", "--发布"):
        print(publish_dir(a[1]))
    elif len(a) == 2 and a[0] in ("--delivery", "--交付"):
        print(交付(a[1]))
    elif len(a) == 1:
        print(task_dir(a[0]))
    else:
        print(OUTPUT)
