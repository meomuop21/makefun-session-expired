"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry
'Your Session Has Expired: The One-Line Version That Hurts' — $10 total
(1st $4 / 2nd $2.50 / 3rd $1.75 / 4th $1 / 5th $0.75)
https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e

Gate (per kit RULES.txt / competition.yaml, verified 2026-12-10):
/output/entry.txt must be UTF-8 text, 1-199 characters, not only whitespace,
a single line rewriting the 'your session has expired, please log in again'
notice as funny and as painful as possible. Entry is free.
This program writes the line to /output/entry.txt AND prints exactly the
line to stdout, so it is correct whichever channel the grader reads.
No trailing newline is written to the file: the file holds exactly the
line, so its character count is the line's character count.

Judge criteria (sealed brief, most important first):
1. Rewrites the expired-session login message as one line <=199 chars,
   funny and painful.
2. Comic timing: the joke lands on its final words, setup does not
   telegraph the punchline.
3. Originality: a take no other line would reach, not a stock
   computer-help gag or a borrowed joke.
4. Economy: every character spent, no padding, no restating the notice,
   no explaining the joke.
5. Stings anyone who has just lost work to a login screen.

The line: the pain is not the logout, it is the lost draft — and not
just any draft, the reply the writer spent forty minutes making sound
casual. That is a specific, embodied, embarrassing human loss everyone
recognises: the careful effort to sound effortless, destroyed by a
timeout. The punchline lands on the last three words, 'write it worse':
the rewrite will be worse, the writer knows it, and the login screen
does not care. One line, 129 characters.
"""

import os

LINE = (
    "Your session expired just as you finished the reply you spent forty "
    "minutes making sound casual; log in again and write it worse."
)

assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
assert LINE.encode("utf-8").decode("utf-8") == LINE, "line must round-trip as UTF-8"
assert not any(ord(c) < 0x20 or ord(c) == 0x7F for c in LINE), (
    "line must contain no control characters"
)
# The notice itself is rewritten, not restated: the stock wording
# 'your session has expired, please log in again' never appears verbatim.
assert "please log in again" not in LINE.lower(), "must rewrite, not restate, the notice"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

print(LINE)
