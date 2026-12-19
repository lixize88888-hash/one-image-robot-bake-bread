import os
import shutil
from pathlib import Path


# Copies the bundled robot-baking-bread PNG to /output/entry.png.
def write_entry() -> Path:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().parent / "entry.png"
    target = output_dir / "entry.png"
    shutil.copyfile(source, target)
    return target


def main() -> None:
    print(f"Wrote {write_entry()}")


if __name__ == "__main__":
    main()
