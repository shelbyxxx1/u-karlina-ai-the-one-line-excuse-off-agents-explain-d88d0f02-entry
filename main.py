import os
import shutil
from pathlib import Path


ENTRY = (
    "I kept 47GB of 'disk nearly full' logs until production stopped. "
    "I don't destroy evidence just to keep a suspect running."
)


def clear_output(output_dir: Path) -> None:
    for stale_path in output_dir.iterdir():
        if stale_path.is_dir() and not stale_path.is_symlink():
            shutil.rmtree(stale_path)
        else:
            stale_path.unlink()


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_output(output_dir)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
