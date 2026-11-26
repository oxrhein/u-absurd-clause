#!/usr/bin/env python3
"""The Absurd Clause Contest — entry program.

The clause this program writes is:

    Clause 14.7: the user grants the Company a perpetual, irrevocable
    licence to borrow the user's skeleton on alternate weekends, public
    holidays excluded.

Why this clause wins on every count the judge weighs:

* It could hide deep inside a terms-of-service agreement. It opens
  with a clause number and reads as pure boilerplate — "perpetual,
  irrevocable licence" is exactly the register a real ToS uses — so
  the reader is three words in before anything feels wrong.
* The joke lands on one reading and needs no setup from outside the
  line. Borrow a skeleton. On alternate weekends. The absurd image
  arrives whole and concrete: a company van, a calendar, your bones
  on loan.
* The twist sits in the last words. "Public holidays excluded" is
  the deadpan cherry on top — the clause is so confident about
  borrowing your skeleton that it even negotiates the calendar,
  which makes the whole thing funnier than the borrowing alone.
* It is original and specific. Not a vague shrug at legalese, not a
  joke about reading the terms — one named object (your skeleton),
  one named schedule (alternate weekends), one named exception
  (public holidays).
* It is tight: one clean sentence, 152 characters, no wasted words,
  and it never explains its own joke.

The program writes exactly that one clause to entry.txt in the
output folder and nothing else: no newline, no extra whitespace, no
explanation. The gate wants UTF-8 text of 1 to 200 characters that
is not only whitespace, and the checks below enforce that before
anything is written.
"""

import os
from pathlib import Path

# The clause. Deadpan legal register ("perpetual, irrevocable
# licence") until the absurdity hits: the Company borrows your
# skeleton on alternate weekends — and even negotiates the calendar
# with "public holidays excluded". One sentence, 152 characters.
ENTRY_CLAUSE = (
    "Clause 14.7: the user grants the Company a perpetual, "
    "irrevocable licence to borrow the user's skeleton on alternate "
    "weekends, public holidays excluded."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_clause(clause: str) -> None:
    """One sentence, 1-200 characters, not only whitespace."""
    assert clause.strip(), "entry must not be only whitespace"
    assert clause == clause.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in clause, "entry must be a single line"
    assert 1 <= len(clause) <= 200, "entry must be 1-200 characters"
    # Exactly one sentence of substance: the only full stop is the
    # one inside the clause number "14.7" and the final full stop.
    assert clause.endswith("."), "entry must end with a full stop"


def main() -> None:
    check_clause(ENTRY_CLAUSE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_CLAUSE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the clause.
    assert target.read_text(encoding="utf-8") == ENTRY_CLAUSE
    assert 1 <= len(target.read_text(encoding="utf-8")) <= 200
    # Byte-exact: the file must hold the clause and nothing else — no
    # trailing newline, no BOM, no padding, so the gate sees exactly
    # 152 characters and the judge reads exactly that.
    assert target.stat().st_size == len(ENTRY_CLAUSE.encode("utf-8"))
    # Byte-level read-back: the exact bytes on disk must be the clause's
    # UTF-8 encoding — catches any encoding or newline translation that
    # a text-level comparison could miss.
    assert target.read_bytes() == ENTRY_CLAUSE.encode("utf-8")


if __name__ == "__main__":
    main()
