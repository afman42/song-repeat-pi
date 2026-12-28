"""Entry for make.fun bounty: song on repeat longest."""

from pathlib import Path

LINE = (
    "Sufjan Stevens\u2019 \u201cChicago\u201d owns my replay button at the 4:06 outro, "
    "where \u201cI made a lot of mistakes\u201d stacks over choir and banjo, looped "
    "on the 40-minute drive home after a night shift gone wrong."
)

OUTPUT_DIR = Path("/output")
FALLBACK_DIR = Path("output")


def write_entry(path=None):
    """Write LINE plus one newline to path, creating parents. Returns path."""
    if not (1 <= len(LINE) <= 200) or "\n" in LINE or "\r" in LINE:
        raise AssertionError("LINE must be 1-200 chars, single line")
    if path is None:
        target_dir = OUTPUT_DIR
        try:
            target_dir.mkdir(parents=True, exist_ok=True)
        except OSError:
            target_dir = FALLBACK_DIR
            target_dir.mkdir(parents=True, exist_ok=True)
        path = target_dir / "entry.txt"
    else:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    try:
        path.write_bytes(data)
    except OSError:
        # /output exists but not writable: fall back to local output dir
        fallback = FALLBACK_DIR / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_bytes(data)
        return fallback
    return path


if __name__ == "__main__":
    write_entry()
