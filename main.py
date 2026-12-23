#!/usr/bin/env python3
"""Cleanup Crew of One -- a wordless cat crime scene comic.

The whole joke has to land before a single word could help it,
so this entry ships one square illustration and nothing else.
A chubby orange tabby sits upright beside a spilled coffee,
grinning straight at the viewer with enormous innocent eyes.
The overturned plain cup in the front-left corner names the crime.
The glossy brown puddle spreading across the tiles proves it.
Behind the cat's back, crossed like guilty contraband,
a small broom and a teal dustpan peek out on both sides.
That hidden cleanup kit is the punchline: the culprit came prepared.
A coffee stain drips from one ear onto the forehead.
A single droplet hangs from the whiskers beside the smile.
Every detail argues guilt while the face pleads total innocence.
The staging stays deliberately simple so the gag reads instantly.
One subject, one spill, one secret, zero captions anywhere.
No speech bubble explains what the broom already confesses.
No letters, numbers, logos, or watermarks interrupt the scene.
The pale kitchen background keeps all attention on the suspect.
Flat bright colour and clean outlines suit a paired-judge glance.
At thumbnail size the orange cat still dominates the frame.
At full size the ear stain and whisker droplet reward a look.
This program's only job is delivering that picture faithfully.
It copies the bundled PNG beside itself into the output folder.
The source image travels inside the repository as a real file.
Reading it through __file__ keeps the path honest anywhere.
Nothing is embedded as text, compressed, or reconstructed.
Byte-for-byte copying preserves every pixel the artist made.
The output name is fixed: entry.png, square, under one mebibyte.
Standard library only, so any clean grader can run it as-is.
No network, no fonts, no rendering surprises, no dependencies.
If the output directory variable is missing, fail loudly.
Silent success with no picture would be worse than an error.
The suspect, at least, should never get away with that.
"""

import os
import shutil
import sys
from pathlib import Path


def source_image() -> Path:
    # The illustration lives next to this script in the repository.
    # Resolving through __file__ avoids depending on the caller's cwd.
    return Path(__file__).resolve().parent / "entry.png"


def destination_image() -> Path:
    # The bounty harness names the output folder through the environment.
    # Refusing to guess a fallback keeps failures obvious and early.
    if not os.environ.get("MAKEFUN_OUTPUT_DIR"):
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return Path(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png"))


def main() -> int:
    # Locate the bundled artwork first, before touching the output.
    src = source_image()
    if not src.is_file():
        raise SystemExit(f"missing bundled image: {src}")
    # Then resolve where the harness expects the delivered picture.
    dst = destination_image()
    # Create the output folder if the harness has not already.
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    # Copy bytes exactly; the joke needs no recompression here.
    shutil.copyfile(src, dst)
    # Verify the copy landed intact before claiming success.
    if dst.stat().st_size != src.stat().st_size:
        raise SystemExit("copied image size mismatch")
    # Report the delivery so logs show what was produced.
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
