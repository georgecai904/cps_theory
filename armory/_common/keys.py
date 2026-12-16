"""统一读取 key：脚本里只写服务名，不写 key 本身。

读取顺序：
  1. 环境变量 CPS_KEY_<服务名>（大写，连字符换成下划线），如 CPS_KEY_OPENAI_API_KEY
  2. macOS 钥匙串：security add-generic-password -a "$USER" -s <服务名> -w   （回车后输入 key）
  3. ~/.cps/keys.env 里的 <服务名>=<key>（不在任何 git 仓库里；建议 chmod 600）

用法：
  import sys; sys.path.insert(0, "<武器库>/_common"); import keys
  key = keys.get("openai-api-key")

  python3 keys.py --check <服务名>   看这个 key 能不能读到（不打印 key）
  python3 keys.py --scan <目录>      扫描目录里疑似 key / token 明文
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ENV_FILE = Path.home() / ".cps" / "keys.env"


def _env_name(service):
    return "CPS_KEY_" + re.sub(r"[^A-Za-z0-9]", "_", service).upper()


def get(service, required=True):
    v = os.environ.get(_env_name(service))
    if v:
        return v.strip()
    if sys.platform == "darwin":
        r = subprocess.run(["security", "find-generic-password", "-s", service, "-w"],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            k, _, v = line.partition("=")
            if k.strip() == service and v.strip():
                return v.strip().strip('"').strip("'")
    if required:
        sys.exit(f"读不到 key「{service}」：设环境变量 {_env_name(service)}，"
                 f"或放进钥匙串（服务名 {service}），或写进 {ENV_FILE}")
    return None


PATTERNS = [
    r"sk-[A-Za-z0-9_\-]{20,}",                 # OpenAI / Anthropic 风格
    r"AKIA[0-9A-Z]{16}",                        # AWS
    r"gh[pousr]_[A-Za-z0-9]{30,}",              # GitHub
    r"xox[baprs]-[A-Za-z0-9\-]{10,}",           # Slack
    r"AIza[0-9A-Za-z_\-]{35}",                  # Google
    r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"\s]{16,}['\"]",
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}


def scan(root):
    hits = 0
    for p in Path(root).expanduser().rglob("*"):
        if not p.is_file() or SKIP_DIRS & set(p.parts) or p.stat().st_size > 2_000_000:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if any(re.search(pt, line) for pt in PATTERNS):
                print(f"{p}:{i}")
                hits += 1
    print(f"疑似明文 {hits} 处" if hits else "没有发现明文 key")
    return hits


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "--check":
        print("能读到" if get(a[1], required=False) else "读不到")
    elif len(a) == 2 and a[0] == "--scan":
        sys.exit(1 if scan(a[1]) else 0)
    else:
        print(__doc__)
