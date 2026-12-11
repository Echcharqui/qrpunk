"""Encode text locally and display a QR code in the terminal."""

import argparse
from itertools import zip_longest
import os
import shutil
import sys

import segno


# One character cell displays two vertically stacked QR modules.
CELLS = (" ", "▄", "▀", "█")
RESET = "\x1b[0m"
QR_COLORS = "\x1b[38;5;16;48;5;231m"
PANEL = "\x1b[48;5;233m"
RAIL = "\x1b[38;5;45m"
TITLE = "\x1b[1;38;5;51m"
READY = "\x1b[38;5;213m"
META = "\x1b[38;5;250m"
SIDE_PADDING = "   "
FRAME_WIDTH = (len(SIDE_PADDING) + 1) * 2


def render_rows(qr):
    modules = iter(qr.matrix_iter(border=4))
    blank_row = bytes(qr.symbol_size(border=4)[0])
    for upper, lower in zip_longest(modules, modules, fillvalue=blank_row):
        yield "".join(CELLS[2 * top + bottom] for top, bottom in zip(upper, lower))


def print_frame(qr, width, byte_count):
    inner_width = width + 2 * len(SIDE_PADDING)
    title = " QRPUNK "
    status = " SCAN READY "
    top_rule = "─" * (inner_width - len(title) - len(status) - 2)
    print(f"{PANEL}{RAIL}╭─{TITLE}{title}{RESET}{PANEL}{RAIL}{top_rule}"
          f"{READY}{status}{RAIL}─╮{RESET}")

    blank = f"{PANEL}{RAIL}│{' ' * inner_width}│{RESET}"
    print(blank)
    for row in render_rows(qr):
        print(f"{PANEL}{RAIL}│{SIDE_PADDING}{QR_COLORS}{row}"
              f"{PANEL}{RAIL}{SIDE_PADDING}│{RESET}")
    print(blank)

    left = " LOCAL QR "
    right = f" {byte_count} {'BYTE' if byte_count == 1 else 'BYTES'} "
    bottom_rule = "─" * (inner_width - len(left) - len(right) - 2)
    print(f"{PANEL}{RAIL}╰─{META}{left}{RAIL}{bottom_rule}"
          f"{META}{right}{RAIL}─╯{RESET}")


def main():
    parser = argparse.ArgumentParser(
        prog="qrpunk",
        description="Turn a URL or text into a scannable terminal QR code.",
    )
    parser.add_argument("data", nargs="?", help="URL or text. Quote it as one argument.")
    parser.add_argument("--plain", action="store_true", help="Omit ANSI styling.")
    args = parser.parse_args()

    data = args.data
    if data is None and not sys.stdin.isatty():
        data = sys.stdin.read()
    if not data:
        parser.error("provide a URL or text as an argument or on stdin")

    try:
        qr = segno.make_qr(data, error="L", encoding="utf-8", eci=True)
    except segno.DataOverflowError:
        parser.error("input is too long for one QR code")

    interactive = sys.stdout.isatty()
    width, _ = qr.symbol_size(border=4)
    columns = shutil.get_terminal_size().columns if interactive else 0
    if interactive and width > columns:
        parser.error(f"this QR code needs {width} columns. Widen the terminal or zoom out")

    styled = interactive and not args.plain and os.environ.get("TERM") != "dumb"
    if styled and not os.environ.get("NO_COLOR") and width + FRAME_WIDTH <= columns:
        print_frame(qr, width, len(data.encode("utf-8")))
    else:
        for row in render_rows(qr):
            print(f"{QR_COLORS}{row}{RESET}" if styled else row)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
