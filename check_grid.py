"""Check the centred Anet A8 step.stl slice with one gradual step and 10% Grid.

Run with Python 3 and the Marlin G-code exported from Cura. The profile
uses absolute extrusion. Layers here are one-based, as in Cura Preview.
"""

from collections import defaultdict
from math import sqrt
from pathlib import Path
import sys


def grid_offsets(path):
    crossings = defaultdict(list)
    layer = 0
    filling = False
    x = y = e = 0
    for line in path.read_text().splitlines():
        if line.startswith(";LAYER:"):
            layer = int(line[7:]) + 1
            filling = False
        if line.startswith(";TYPE:"):
            filling = line == ";TYPE:FILL"
        words = line.partition(";")[0].split()
        if not words or words[0] not in {"G0", "G1", "G92"}:
            continue
        args = {word[0]: float(word[1:]) for word in words[1:] if word[0] in "XYE"}
        x0, y0, e0 = x, y, e
        x, y, e = args.get("X", x), args.get("Y", y), args.get("E", e)
        if not filling or words[0] != "G1" or e <= e0:
            continue

        # Sample both diagonals inside each half, away from connectors.
        for section in (80, 140):
            if min(x0, x) <= section < max(x0, x):
                height = y0 + (section - x0) * (y - y0) / (x - x0)
                if 75 < height < 145:
                    slope = 1 if (y - y0) * (x - x0) > 0 else -1
                    offset = (height - 110 - slope * (section - 110)) / sqrt(2)
                    crossings[layer, section, slope].append(round(offset, 1))
    return crossings


def check(path):
    offsets = grid_offsets(path)
    for layer in range(25, 32):
        for section in (80, 140):
            pitch = 8 if layer >= 26 and section == 80 else 16
            for slope in (-1, 1):
                expected = [
                    d for d in range(-64, 65, pitch)
                    if abs(slope * (section - 110) + sqrt(2) * d) < 35
                ]
                actual = sorted(offsets[layer, section, slope])
                if actual != expected:
                    sys.exit(f"Layer {layer}, X={section}, slope {slope} expected {expected}, got {actual}")
    print("Grid offsets match both diagonal families on both halves of layers 25–31.")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
