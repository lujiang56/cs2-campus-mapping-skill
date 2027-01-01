"""Fit a 2D similarity transform from plan pixels to preview metres."""
import argparse
import json
import math
from pathlib import Path


def rows(data, key, width):
    values = data[key]
    if not isinstance(values, list) or not values:
        raise ValueError(f"{key} must be a nonempty array")
    for row in values:
        if not isinstance(row, list) or len(row) != width:
            raise ValueError(f"expected {width} numbers per {key} row")
        if not all(type(v) in (int, float) and math.isfinite(v) for v in row):
            raise ValueError(f"invalid number in {key}")
    return values


def align(data, units):
    if not isinstance(data, dict) or not math.isfinite(units) or units <= 0:
        raise ValueError("expected a JSON object and a positive unit scale")
    anchors = rows(data, "anchors", 4)
    points = rows(data, "points", 3)
    if len(anchors) < 2:
        raise ValueError("provide at least two anchors")
    u0, v0, x0, z0 = [sum(col) / len(col) for col in zip(*anchors)]
    # Fit X+iZ = (a+ib) * (u+iv) + translation in centred coordinates.
    centered = [(u-u0, v-v0, x-x0, z-z0) for u, v, x, z in anchors]
    spread = sum(u*u + v*v for u, v, x, z in centered)
    if spread == 0:
        raise ValueError("anchors have identical pixel coordinates")
    a = sum(u*x + v*z for u, v, x, z in centered) / spread
    b = sum(u*z - v*x for u, v, x, z in centered) / spread
    scale = math.hypot(a, b)
    if not math.isfinite(scale) or scale == 0:
        raise ValueError("degenerate fit; check anchor order and axes")

    def project(u, v):
        x = x0 + a*(u-u0) - b*(v-v0)
        z = z0 + b*(u-u0) + a*(v-v0)
        return x, z

    errors = [math.dist(project(u, v), (x, z)) for u, v, x, z in anchors]
    result = []
    for u, v, height in points:
        x, z = project(u, v)
        result.append({
            "preview_xyz_m": [round(x, 5), height, round(z, 5)],
            "hammer_xyz": [round(n*units, 3) for n in (x, -z, height)],
        })
    return {
        "metres_per_pixel": scale,
        "angle_deg": math.degrees(math.atan2(b, a)),
        "anchor_errors_m": [round(e, 5) for e in errors],
        "rms_error_m": round(math.sqrt(sum(e*e for e in errors)/len(errors)), 5),
        "points": result,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="JSON file with anchors and points")
    parser.add_argument("--units", type=float, default=39.37, help="Hammer units per metre")
    args = parser.parse_args()
    try:
        data = json.loads(args.plan.read_text(encoding="utf-8-sig"))
        print(json.dumps(align(data, args.units), indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, OverflowError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
