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
"""

import os

LINE = (
    "HI FAMILY, ITS MOM. PRIVATE FOR JASON ONLY: your butt-rash "
    "cream is in my purse. NOBODY READ THIS. Love, Mom"
)

assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, limit is 120"
assert LINE.strip() == LINE and "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
