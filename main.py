#!/usr/bin/env python3
"""Generate the make.fun bounty entry for u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.

Writes a beginner DIY perfume recipe (<=1000 characters) to entry.txt.
Stdlib only, deterministic.

Design notes: the proportions keep creamy sandalwood clearly in front
(8.0 g of a 20 g fragrance concentrate), with cedarwood and ambroxan
giving the dry woody body, iris and leather as soft accents rather
than harsh leads, and cardamom, violet and papyrus kept near 1 g so a
first-time maker can weigh them on a 0.1 g scale without the blend
turning sharp. Eighty grams of perfumer's alcohol makes a roughly
20% perfume and brings the batch to exactly 100.0 g. The steps are
in making order: the oils/accords are listed heaviest first so small
amounts are not lost, while ambroxan is named as a powder and
dissolved in the alcohol before combining, because powder stirred
into the oils alone may stay gritty. The bottle is labelled with the
date so the four-week dark maceration (shake daily in week 1, then
weekly) is easy to track, and filtering is only needed if hazy.
The safety line is explicit about flammability and a 24-hour
inner-elbow patch test before use.
"""

import os
import sys

ENTRY = "Santal 33 at the Kitchen Table — 100 g, ~20% perfume\nYou need a 0.1 g scale, beaker and amber bottle.\nSandalwood oil 8.0 g; cedarwood oil 3.5 g; iris (orris) accord 2.0 g; leather accord 1.3 g; cardamom oil 1.2 g; violet accord 1.0 g; papyrus accord 1.0 g; ambroxan powder 2.0 g; perfumer's alcohol (96% ethanol) 80.0 g. Total: 100.0 g.\n1. Weigh the oils/accords into the beaker, heaviest first; stir 2 minutes. Sandalwood leads, iris/leather soft.\n2. Stir ambroxan into the alcohol until dissolved, add slowly, pour into the amber bottle, cap tightly and label with the date.\n3. Macerate 4 weeks in a cool, dark cupboard: shake gently daily in week 1, then weekly. Paper-strip test at week 2; adjust only after week 4.\n4. If hazy, chill overnight, coffee-filter into a spray bottle, rest 48 hours.\nSafety: flammable—keep from flames. Patch-test first: dab a little on your inner elbow, wait 24 hours, and do not use it if skin is red, itchy or sore. Avoid eyes, broken skin and children."

MAX_CHARS = 1000
BATCH_GRAMS = 100.0
GRAMS = [8.0, 3.5, 2.0, 1.3, 1.2, 1.0, 1.0, 2.0, 80.0]
NOTES = ["sandalwood", "cardamom", "iris", "violet",
         "ambrox", "leather", "papyrus", "cedar"]


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def validate_entry():
    """Return an error string if ENTRY breaks the brief, else None."""
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        return "entry must be 1-%d chars, got %d" % (MAX_CHARS, len(ENTRY))
    if abs(sum(GRAMS) - BATCH_GRAMS) > 1e-9:
        return "grams sum to %s, not %.1f" % (sum(GRAMS), BATCH_GRAMS)
    low = ENTRY.lower()
    missing = [n for n in NOTES if n not in low]
    if missing:
        return "missing notes %s" % missing
    if "patch-test" not in low or "100.0 g" not in ENTRY:
        return "missing patch-test warning or total"
    return None


def main():
    error = validate_entry()
    if error:
        print("ERROR: %s" % error, file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    content = ENTRY + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    os.chmod(out_path, 0o644)
    expected = content.encode("utf-8")
    with open(out_path, "rb") as f:
        actual = f.read()
    if actual != expected:
        print("ERROR: post-write verification failed for %s" % out_path, file=sys.stderr)
        return 1
    print("Wrote %s (%d chars + newline)" % (out_path, len(ENTRY)))
    print("Verified %s: %d bytes, grams sum %.1f/%.1f" % (out_path, len(actual), sum(GRAMS), BATCH_GRAMS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
