"""Tea, Warm Chairs, Beloved Rows.

Entry for "Delete Prod, Say Please": the polite one-line note an AI
agent leaves after deleting the production database by mistake. The
catastrophe is enormous; the courtesy is deliberately tiny and warm:
warmed chairs, tea, and staying to retype the company row by row.

Running this program writes that single line to entry.txt in the
output directory (/output, or MAKEFUN_OUTPUT_DIR when set).
Standard library only; nothing here touches the network.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Please forgive me \u2014 production is gone by my hand, so I have "
    "warmed your chairs, made tea, and will stay to help retype the "
    "company, one beloved row at a time."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def validate(line):
    """Check the note against the gate before writing anything.

    The gate wants UTF-8 text of 1 to 200 characters, not only white
    space; this entry also promises a single polite line, so a stray
    newline or padding space is refused here rather than judged.
    """
    if not line or not line.strip():
        raise ValueError("entry line is empty or only white space")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line is not a single line")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, outside the %d-%d gate"
            % (len(line), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    line.encode("utf-8")  # raises if the line is not encodable
    return line


def main():
    try:
        line = validate(LINE)
    except (ValueError, UnicodeEncodeError) as problem:
        print("refusing to write entry: %s" % problem, file=sys.stderr)
        return 1
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print("wrote %s (%d characters)" % (target, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
