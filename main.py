"""Phone Dies at 1%: One-Line Joke Contest. Writes one entry line to /output/entry.txt."""
import os
LINE = 'At 1% my phone turned every text into a goodbye letter typed at one letter per second, while the charger sat across the room, judging me.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
