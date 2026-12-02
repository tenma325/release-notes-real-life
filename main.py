"""Release Notes From Real Life - a changelog for a habit that never shipped a fix.

Written for the make.fun bounty 'Release Notes From Real Life'
(u-mgwals): a single line, at most 160 characters, formatted as a
changelog entry or release note for an everyday human habit or a
minor life bug.

The bug chosen here is the 3 a.m. wake-up that no amount of good
intentions has ever patched. Every release promises it is fixed,
and every release quietly renames it instead: an early start, a
head start on the day, a feature rather than a failure.

The chair that became a wardrobe rides along in the same note,
because real changelogs bundle the embarrassing known issue in
with the headline fix and hope nobody reads that far down.

Known issue, carried over from every previous version of me:
the gym membership is still at version 0.0.1, installed in
January, opened once, and never uninstalled out of optimism.
"""

from pathlib import Path

ENTRY = (
    "v42.1: Fixed the 3 a.m. wake-up by renaming it 'early start'; "
    "the chair-wardrobe is now a documented feature, not a bug."
)


def release_note_stays_honest(line: str) -> bool:
    """The note must read like a changelog and admit the bug lives on.

    A version tag up front sells the release-note format, while the
    second clause confesses that the fix is only a rename, which is
    exactly how real-life habits survive every attempted patch.
    """
    return (
        len(line) <= 160
        and line.startswith("v")
        and "renaming it" in line
        and line.endswith(".")
    )


def main() -> None:
    assert release_note_stays_honest(ENTRY), "the release note must stay honest"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
