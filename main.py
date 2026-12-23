#!/usr/bin/env python3
"""Entry point for the elevator grievance bounty."""
import os
import sys

MESSAGE = (
    "I stopped between 3 and 4 because a handbag held my doors "
    "forty seconds over oat milk; my hinges have filed a grievance "
    "and this is the mediation."
)


def write_entry():
    # Validate constraints before writing
    text = MESSAGE + "\n"
    body = MESSAGE
    assert 1 <= len(body) <= 160, f"Message length {len(body)} out of 1-160 range"
    assert "\n" not in body, "Message must be a single line"
    assert body.strip(), "Message must not be whitespace-only"

    # Try writing to each candidate directory; fail only if all fail
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "entry.txt")
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"Wrote {len(body)}-byte message to {out_path}")
            return
        except OSError:
            continue
    raise SystemExit("Failed to write to /output or ./output")


if __name__ == "__main__":
    write_entry()
