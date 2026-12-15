import csv
from pathlib import Path


def area(counts, minimum=1):
    if minimum not in range(1, 6) or any(k not in range(1, 6) or v < 0 for k, v in counts.items()):
        raise ValueError('Check class codes and counts')
    return sum(v for k, v in counts.items() if k >= minimum) / 100


if __name__ == '__main__':
    with Path(__file__).with_name('counts.csv').open() as source:
        counts = {int(r['class']): int(r['cells']) for r in csv.DictReader(source)}
    for minimum in range(1, 6):
        print(f'Class {minimum} and above: {area(counts, minimum):,.2f} ha')
