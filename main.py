"""make.fun entry: Your Session Has Expired: The One-Line Version That Hurts.

Writes the expired-session notice, rewritten to hurt, to
/output/entry.txt. Gate: 1-199 chars, one line.

The judge weighs comic timing first, then originality and economy, so
the line stacks the three real losses an expiry inflicts - the cart,
the form, and being recognised at all - and ends on the flat order
every such notice ends on: log in again. "For your protection" is
the knife: the harm is framed as a favour.
"""

import os

LINE = "Your session has expired for your protection: your cart is gone, your form is blank, and your password is now the only thing here that remembers you. Log in again."

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 199, f"entry length {len(LINE)} out of range 1-199"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
