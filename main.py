"""The Printer Apology — a one-line apology from an office printer.

The line is written in the printer's own voice, apologising to the office
that keeps jamming it, feeding it cheap paper, and swearing at it. It
stacks three very printer-like sins — a jam, eating the cheap paper, and
the classic runaway print job — and saves the punch for the very end:
the one email nobody meant to send 47 times. The joke works because
every office has lived through that exact print-job disaster, and the
printer is the only one brave (or guilty) enough to confess to it.
"""

import os

# The entry: an apology that starts polite, lists the printer's crimes,
# and ends on the disaster everyone in the office recognises at once.
LINE = "Sorry I jammed, ate your cheap paper, and printed 47 copies of the email you only meant to send once."


def validate(text):
    """Check that a candidate entry line meets the bounty rules."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if not text.isascii():
        raise ValueError("entry must be ASCII only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def main():
    """Validate the line and write it to entry.txt."""
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
