import os
from pathlib import Path

LINE = "I'm the nightly backup cron: I logged 'success' first, so when the disk died we restored six months of confident 'success' messages."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
