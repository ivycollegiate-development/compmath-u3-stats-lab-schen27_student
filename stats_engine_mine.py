import csv

COMMENT = "#"

def load(path):
    """Load a data file that has a comment preamble, then a real header.
    Returns a list of dicts. Raises on a file with no data rows."""
    with open(path) as f:
        lines = [ln for ln in f.read().splitlines()
                 if ln.strip() and not ln.strip().startswith(COMMENT)]
    if len(lines) < 2:
        raise ValueError(f"{path}: need a header and at least one data row")
    rows = list(csv.DictReader(lines))
    if not rows:
        raise ValueError(f"{path}: header present but no data rows")
    return rows

def mean(values):
    if not values:
        raise ValueError("mean of empty list")
    return sum(values) / len(values)

def median(values):
    s = sorted(values)
    if not s:
        raise ValueError("median of empty list")
    mid = len(s) // 2
    if len(s) % 2:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2

def percentile(values, p):
    """Linear interpolation at position (n-1) x p — the 'inclusive' method,
    same as the L08 lab. (statistics.quantiles defaults to 'exclusive' and
    returns different numbers on the same data.)"""
    s = sorted(values)
    if not s:
        raise ValueError("percentile of empty list")
    k = (len(s) - 1) * p
    lo = int(k)
    hi = min(lo + 1, len(s) - 1)
    if lo == hi:
        return s[lo]
    return s[lo] + (s[hi] - s[lo]) * (k - lo)

def stdev(values):
    """Population standard deviation."""
    if not values:
        raise ValueError("stdev of empty list")
    m = mean(values)
    return (sum((x - m) ** 2 for x in values) / len(values)) ** 0.5

def five_number(values):
    """(min, Q1, median, Q3, max) — the five numbers, in that order."""
    s = sorted(values)
    if not s:
        raise ValueError("five_number of empty list")
    return (s[0], percentile(s, 0.25), percentile(s, 0.50),
            percentile(s, 0.75), s[-1])
def numeric(rows, col):
    """Extract a column as floats, skipping anything non-numeric."""
    out = []
    for r in rows:
        try:
            out.append(float(r[col]))
        except (ValueError, TypeError):
            continue
    return out

def summarise(rows, col):
    """n, centre, spread and the five numbers for one numeric column."""
    values = numeric(rows, col)
    if not values:
        raise ValueError(f"no numeric values in {col}")
    lo_v, q1, med, q3, hi_v = five_number(values)
    return {
        "column": col,
        "n": len(values),
        "mean": mean(values),
        "median": med,
        "min": lo_v,
        "max": hi_v,
        "stdev": stdev(values),
        "iqr": q3 - q1,
    }

def group_summary(rows, col, by):
    """Summarise col for each value of by, in a stable order."""
    groups = {}
    for r in rows:
        groups.setdefault(r[by], []).append(r)
    return {key: summarise(grp, col) for key, grp in sorted(groups.items())}

rows = load("data/u3_project_dataset.csv")
print(f"{len(rows)} members, {len(rows[0])} columns\n")

for col in ("Age", "Monthly_Visits", "Spend_USD"):
    s = summarise(rows, col)
    print(f"== {col} ==  n={s['n']}")
    print(f"   mean={s['mean']:.2f} median={s['median']:.2f}")
    print(f"   min={s['min']:.2f} max={s['max']:.2f}")
    print(f"   stdev={s['stdev']:.2f} IQR={s['iqr']:.2f}")

    def test_engine():
    # known-answer tests on tiny inputs you can verify by eye
        assert mean([1, 2, 3, 4]) == 2.5
    assert median([1, 2, 3, 4]) == 2.5
    assert median([1, 2, 3]) == 2
    assert percentile([1, 2, 3, 4], 0.5) == 2.5
    assert stdev([2, 4, 4, 4, 5, 5, 7, 9]) == 2.0   # the classic worked example
    assert five_number([4, 7, 9, 12, 15, 19, 22, 26, 31, 38, 44, 55]) == (4, 11.25, 20.5, 32.75, 55)

    # error path: the engine must complain, not return None silently
    for bad in ([], ["x", "y"]):
        try:
            mean(numeric([{"c": v} for v in bad], "c"))
        except ValueError:
            pass
        else:
            raise AssertionError("mean() should have raised on no numeric values")

    # a mixed column keeps the numbers and drops the junk
    assert numeric([{"c": 1}, {"c": "x"}, {"c": 3}], "c") == [1.0, 3.0]

    print("all engine tests passed")


if __name__ == "__main__":
    test_engine()