"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast for BTC/USD at 21:00 WIB
(14:00 UTC) on 5 December 2026 to the grader output file.
"""

import os
import sys

FORECAST = (
    "BTC/USD $53,400 at 21:00 WIB, 5 Dec 2026. Capitulation is spent: "
    "$2B+ longs flushed, $51k-52k support held at the $50.8k low, and "
    "the quantum scare has no proven attack - so price grinds back "
    "toward $55.1k resistance. Break below $50.8k voids it, opening $46k."
)


def emit_forecast(destination):
    """Write the forecast text to the given file path."""
    parent = os.path.dirname(os.path.abspath(destination))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(FORECAST)


def pick_output_target():
    """Resolve where the forecast goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR ->
    /output/entry.txt -> entry.txt in the current directory.
    """
    explicit = os.environ.get("ENTRY_OUT", "").strip()
    if explicit:
        if os.path.isdir(explicit):
            return os.path.join(explicit, "entry.txt")
        return explicit
    grader_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if grader_dir:
        return os.path.join(grader_dir, "entry.txt")
    return "/output/entry.txt"


def check_forecast(text):
    """The sealed gate needs 1-280 non-whitespace characters."""
    if not text or not text.strip():
        raise ValueError("forecast text is empty")
    if len(text) > 280:
        raise ValueError("forecast text exceeds 280 characters: %d" % len(text))
    return text


def main():
    check_forecast(FORECAST)
    target = pick_output_target()
    try:
        emit_forecast(target)
    except (OSError, PermissionError):
        fallback = os.path.join(os.getcwd(), "entry.txt")
        if os.path.abspath(fallback) != os.path.abspath(target):
            emit_forecast(fallback)
        else:
            raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
