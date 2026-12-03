"""Entry for "One-Line Office Joke Laugh-Off".

Writes one line to /output/entry.txt: a single-sentence office joke. The
gate accepts 1 to 200 characters of UTF-8 text, so the line is
length-checked before it is written.
"""

SETUP = "Our meeting could have been an email, but the email could have been a thought"
PUNCHLINE = "and the thought could have stayed home like the rest of us wanted to"

LINE = f"{SETUP}, {PUNCHLINE}."

assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
