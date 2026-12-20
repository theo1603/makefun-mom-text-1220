"""Mom Just Learned to Text: The One-Liner — draft, critique, revise.

Draft (134 chars, over the 120 limit): "HI EVERYONE, THIS IS MOM.
THIS IS A PRIVATE MESSAGE FOR JASON ONLY: your rash cream is in my
purse. PLEASE DO NOT READ THIS. Love, Mom"
Critique: the engine is right — Mom's first text is a "private"
message broadcast to the whole family group, complete with all-caps
announcing herself and a letter-style sign-off — but it spends its
budget on scaffolding ("THIS IS A PRIVATE MESSAGE", "PLEASE") and
the embarrassing detail is too polite to land. "Rash cream" is a
pharmacy item; the laugh needs the specific, mortifying version.

Revision: cut every word that only explains, keep the three beats —
caps greeting to the group, the private-for-Jason-only overshare,
the futile order not to read what everyone just read — and promote
the cream to "butt-rash cream", which is the detail a real mom would
absolutely type without blinking. "HI FAMILY" replaces "HI EVERYONE"
so the wrong-audience joke is named in the first two words, and
"NOBODY READ THIS" is shorter and more Mom than "PLEASE DO NOT".
At 108 characters it fits with headroom, and nothing left is padding:
even "ITS" without its apostrophe is doing character work.

Second critique (108-char version): it ends one beat early. Mom
realising mid-text that the whole family can see it — and not
knowing how to undo that — is the most first-text moment of all,
and the headroom can afford it. Adding "HOW DELETE." before the
sign-off gives the line an escalation (announce, overshare, forbid,
panic) while the calm letter-style "Love, Mom" right after the
panic stays as the button. To pay for it, "PRIVATE FOR JASON ONLY"
compresses to "PRIVATE, JASON ONLY" and the greeting loses its
comma; broken grammar is in character here, not a typo to fix.
"""

import os

LINE = (
    "HI FAMILY ITS MOM. PRIVATE, JASON ONLY: your butt-rash cream "
    "is in my purse. NOBODY READ THIS. HOW DELETE. Love, Mom"
)

MAX_CHARS = 120


def validate(line: str) -> str:
    """Enforce the bounty rules: one line, at most 120 characters."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if line.strip() != line or "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no padding")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the bytes identical on every platform/run.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
