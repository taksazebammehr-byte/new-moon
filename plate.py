"""Estimate rectangular steel plate mass and material cost.

>>> estimate(2000, 1000, 10, 2, 100)
(314.0, 31400.0)
>>> estimate(1320, 300, 25, 4)
(310.86, 0.0)
"""
import argparse
from math import isfinite


def estimate(length_mm, width_mm, thickness_mm, count=1, price_per_kg=0):
    """Return total kilograms and cost using 7850 kg/m³."""
    if type(count) is not int or count < 1:
        raise ValueError("Count must be a positive integer")
    if not all(isfinite(x) and x > 0 for x in (length_mm, width_mm, thickness_mm)):
        raise ValueError("Dimensions must be positive and finite")
    if not isfinite(price_per_kg) or price_per_kg < 0:
        raise ValueError("Price must be finite and nonnegative")
    kg = length_mm * width_mm * thickness_mm * count * 7850 / 1e9
    return kg, kg * price_per_kg


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Steel plate mass and cost")
    for dimension in ("length_mm", "width_mm", "thickness_mm"):
        parser.add_argument(dimension, type=float)
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--price", type=float, help="Price per kg")
    args = parser.parse_args()
    try:
        mass, cost = estimate(args.length_mm, args.width_mm, args.thickness_mm,
                              args.count, args.price or 0)
    except ValueError as error:
        parser.error(str(error))
    print(f"{mass:,.3f} kg")
    if args.price is not None:
        print(f"Cost: {cost:,.2f}")
