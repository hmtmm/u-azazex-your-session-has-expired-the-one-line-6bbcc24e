"""Write a one-line rewrite of the expired-session notice.

The notice stays recognisable up front, then the sting lands on the
final words: the lost work is reframed as a free trial of your own
work, which is the part anyone who has retyped a form recognises.
"""

from pathlib import Path

LINE = (
    "Session expired — please log in again, retype everything, "
    "and call the last 40 minutes a free trial of your own work."
)
MAX_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip() == LINE

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == LINE
    assert 1 <= len(written) <= MAX_CHARS
    assert "\n" not in written and "\r" not in written
    assert written.strip() == written and "log in again" in written
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
