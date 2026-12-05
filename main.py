"""make.fun entry: A Poem for the Last Message You Never Sent.

Writes one original poem to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic, no network, no extra files.
"""

import os

POEM = """The Tomatoes Came In

Dad, the tomatoes came in.
I didn't plant them for you —
I planted them because the soil was already turned
and your hands were the last ones in it.

The phone still offers your name
when I start to type. I let it finish.
Then I pull the sentence out the way you taught me
to pull a weed: whole, root and all,
nothing left but the small dark hole where it stood.

The fence I said I'd fix is fixed.
The gate still sticks in August.
I talk to the dog now. He listens the way you did,
head cocked, patient with the parts I can't say.

Some nights I write it anyway —
the harvest, the rain, the new lock on the shed —
then read it back and hear how ordinary it sounds,
how a son says I miss you
without ever writing the words.
"""


def main():
    # Gate (from the bounty rules): entry.txt must be UTF-8 text of
    # 1 to 1000 characters. Fail loudly rather than hand in bad output.
    if not (1 <= len(POEM) <= 1000):
        raise SystemExit(f"poem is {len(POEM)} chars, must be 1-1000")
    if not POEM.strip():
        raise SystemExit("poem is blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
