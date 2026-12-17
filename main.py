import os
from pathlib import Path

ENTRY = "You hit snooze six times and somehow I'm the accomplice because I stayed soft and supportive."


def validate_entry(line: str) -> str:
    """Ensure the entry is a clean, single-line string within the 160-char gate."""
    if not line or line != line.strip():
        raise ValueError("Entry must not be empty or have edge whitespace.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if len(line) > 160:
        raise ValueError(f"Entry exceeds 160 characters ({len(line)}).")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered:
        raise ValueError("Entry must not contain URLs.")
    return line


def main() -> None:
    line = validate_entry(ENTRY)
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir)
    if output_path.is_dir():
        try:
            (output_path / "entry.txt").write_text(f"{line}\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
