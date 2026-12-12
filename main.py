"""Emit the contest entry line to the configured output directory.

Reads ``line.txt`` relative to this script's directory and writes its exact
contents to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (or ``/output`` when
unset), ensuring deterministic output with world-readable ``0644`` mode.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR or /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Copy the co-located line.txt verbatim into the output entry.txt file."""
    # Resolve line.txt relative to this file so execution works from any CWD.
    source = Path(__file__).resolve().parent / "line.txt"
    content = source.read_bytes()

    # Ensure the target output directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write raw bytes untouched and set mode 0644 explicitly (ignoring umask).
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(content)
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
