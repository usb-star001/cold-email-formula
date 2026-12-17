"""Cold-Email Subject Line Formula entry.

Writes one reusable fill-in subject-line formula plus one filled example
to /output/entry.txt. The text is fixed: every run writes the same bytes.
"""

import os
from pathlib import Path

TEXT = (
    "Formula: [Name], [trigger event] at [Company]: [number] fixes for [bottleneck] — [minutes]-minute teardown?\n"
    "Example: Maya, 4 support hires this month at Northwind: 3 fixes for its 6-week onboarding backlog — 2-minute teardown?\n"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
