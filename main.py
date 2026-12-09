#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula - make.fun program/v1 entry.

Writes one text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local checks). Runs on Python 3.13, standard library only; no network.
The text is validated against the competition gate BEFORE anything is written:
a missing/blank text or a text over the character limit fails loudly
(a clear message and a non-zero exit) instead of leaving a bad file behind
a success exit code.
"""
import os
import sys

TEXT = "Milo formula: lock one scene, one camera, one light. Milo — orange tabby, green eyes, red scarf — never changes; the room never changes. Camera: static wide shot, eye level, no cuts for the first 3 seconds. Action happens inside the frame, not across it: Milo enters, reacts, exits. Light stays warm and fixed; shadows move only when Milo does. Sound: one clear effect per beat, no music until the punchline. Caption: six words max, on screen at 0.5s. End on Milo's reaction shot, held one full second, so the loop restarts clean. Change the joke, never the scene — consistency is what makes Milo recognizable in one second."
MAX_CHARS = 1000
OUT_NAME = "entry.txt"
MARKERS = ()


def main() -> int:
    # Gate first, write second: a failing gate must never leave a partial file.
    text = TEXT
    if not text.strip():
        print("gate: text is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate: text is {len(text)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    for marker in MARKERS:
        if marker not in text:
            print(f"gate: text is missing required element {marker!r}", file=sys.stderr)
            return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"gate: text is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, OUT_NAME)
    tmp_path = path + ".tmp"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except OSError as exc:
        print(f"error: could not write {path}: {exc}", file=sys.stderr)
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        return 1
    with open(path, encoding="utf-8", newline="\n") as f:
        if f.read() != text + "\n":
            print(f"error: wrote {path} but contents do not match", file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
