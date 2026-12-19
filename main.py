import os
import shutil
from pathlib import Path

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "entry.png"
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"Wrote {out_dir / 'entry.png'}")

if __name__ == "__main__":
    main()
