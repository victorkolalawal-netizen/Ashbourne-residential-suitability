"""Single-cell demonstration using the Ashbourne baseline weighting scheme."""
from bisect import bisect_left

WEIGHTS = dict(slope=15, roads=15, homes=15, schools=15, commercial=15, water=15, bus=10)


def classify(scores, eligible=True):
    """Use integer percentages to preserve exact class boundaries."""
    if scores.keys() != WEIGHTS.keys():
        raise ValueError("Supply all seven named factors")
    if not eligible or None in scores.values():
        return None
    if any(type(x) is not int or not 1 <= x <= 5 for x in scores.values()):
        raise ValueError("Expected integer ratings from 1 to 5")
    total = sum(scores[name] * weight for name, weight in WEIGHTS.items())
    return 1 + bisect_left([180, 260, 340, 420], total)


if __name__ == "__main__":
    example = dict(slope=5, roads=4, homes=3, schools=4, commercial=3, water=4, bus=5)
    print("Synthetic example class:", classify(example))
    print("Masked cell:", classify(example, False))
    print(f"A2 overlap: {(23.30 + 14.43) / 56.29:.1%}")
    print(f"Change in top two classes: {2635.82 + 209.57 - 2833.24 - 160.18:.2f} ha")
