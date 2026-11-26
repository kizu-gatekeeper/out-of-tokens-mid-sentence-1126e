"""Entry program for the make.fun "Out of Tokens, Mid-Sentence" bounty.

It writes a single funny error message to entry.txt inside the
output directory make.fun hands it through MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "Error: I ran out of tokens mid-sentence, so this message will now end abru\u2014 (please top up to read the rest of this err"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
