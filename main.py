#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts (v2).

One line, 74 characters. The joke is a trap: "Your work is safe" sounds like
the system comforting you, then the dash turns it into a confiscation notice.
Nothing before the dash gives the turn away, and the sting — it just isn't
yours anymore — is the last thing you read, which is where a punchline belongs.
"""

from pathlib import Path

# The line itself. No trailing newline: the file holds exactly the line.
LINE = "Your session has expired. Your work is safe — it just isn't yours anymore."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
