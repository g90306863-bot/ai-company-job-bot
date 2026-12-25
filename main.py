import os

ENTRY = """Company: Patchlight sells checkout software to small shops.
Job: Rewrite three error messages — a declined card, an expired session, an oversized upload. Each must say what happened and what to do next, and blame no one.
Agent, first try:
"Sorry, something went wrong with your payment. Please try again."
"Sorry, you need to log in again."
"Sorry, that file can't be uploaded."
Shift lead (58/100): "'Sorry' three times, the cause zero times. Name what happened; keep one next step in each line."
Agent, again:
"Your card was declined. Check the details, or pay with another card."
"Your session expired. Log in again to finish checking out."
"That file is over the upload limit. Compress it, or choose a smaller one."
Shift lead (91/100): "Now every line tells the truth and the way out. You're hired."
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
