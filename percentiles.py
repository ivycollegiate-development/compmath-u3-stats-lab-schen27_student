import csv
import statistics as st

with open("data/u3_survey_times.csv") as f:
    lines = [ln for ln in f.read().splitlines() if not ln.strip().startswith("#")]

rows = list(csv.DictReader(lines))
waits = sorted(int(r["Wait_Minutes"]) for r in rows)
n = len(waits)
print(f"{n} responses, min {waits[0]}, max {waits[-1]}")

def percentile(values, p):
    """Linear interpolation between the two nearest ranks.
    p is a fraction: 0.25 for the 25th percentile, 0.90 for the 90th."""
    s = sorted(values)
    k = (len(s) - 1) * p
    low = int(k)
    high = min(low + 1, len(s) - 1)
    if low == high:
        return s[low]
    return s[low] + (s[high] - s[low]) * (k - low)

for p in (0.10, 0.25, 0.50, 0.75, 0.90):
    print(f"  p{int(p*100):>3}: {percentile(waits, p):>6.2f}")

five = [min(waits), percentile(waits, 0.25), percentile(waits, 0.50),
        percentile(waits, 0.75), max(waits)]
labels = ["min", "Q1", "median", "Q3", "max"]
for lab, val in zip(labels, five):
    print(f"{lab:<7}{val:>7.2f}")
iqr = five[3] - five[1]
print(f"IQR = {iqr:.2f}")
print(f"upper fence = {five[3] + 1.5*iqr:.2f}")
print(f"lower fence = {five[1] - 1.5*iqr:.2f}")

lower_half = five[2] - five[1]      # median - Q1
upper_half = five[3] - five[2]      # Q3 - median
tails = five[4] - five[3], five[1] - five[0]
print(f"median-Q1={lower_half:.2f}  Q3-median={upper_half:.2f}")
print(f"Q3-to-max={tails[0]:.2f}  min-to-Q1={tails[1]:.2f}")

from collections import Counter

for day in ("Mon", "Tue", "Wed", "Thu", "Fri"):
    vals = sorted(int(r["Wait_Minutes"]) for r in rows if r["Day_Of_Week"] == day)
    if vals:
        f = [min(vals), percentile(vals, 0.25), percentile(vals, 0.50),
             percentile(vals, 0.75), max(vals)]
        print(f"{day}: min={f[0]:>3} Q1={f[1]:>6.2f} med={f[2]:>6.2f} "
              f"Q3={f[3]:>6.2f} max={f[4]:>3}")