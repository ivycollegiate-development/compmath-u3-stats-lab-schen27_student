import csv
import statistics as st

with open("data/u3_wage_comparison.csv") as f:
    lines = [ln for ln in f.read().splitlines() if not ln.strip().startswith("#")]
rows = list(csv.DictReader(lines))

def wages(family):
    return sorted(int(r["Annual_USD"]) for r in rows if r["Job_Family"] == family)

analyst = wages("Analyst")
coord   = wages("Coordinator")
print("loaded", len(analyst), len(coord))

for label, v in (("Analyst", analyst), ("Coordinator", coord)):
    print(f"{label:<12} mean={st.mean(v):>10.2f} median={st.median(v):>10.2f} "
          f"min={min(v):>9.2f} max={max(v):>9.2f}")

print(f"mean gap:   {st.mean(analyst) - st.mean(coord):.2f}")
print(f"median gap: {st.median(analyst) - st.median(coord):.2f}")

truncated = [v for v in analyst if v >= 80000]
print(f"Analysts at or above 80,000: {len(truncated)} of {len(analyst)}")
print(f"their range: {max(truncated) - min(truncated):.2f}")
print(f"full range:  {max(analyst) - min(analyst):.2f}")

exp = [int(r["Years_Experience"]) for r in rows if r["Job_Family"] == "Analyst"]
west = [int(r["Annual_USD"]) for r in rows
        if r["Job_Family"] == "Analyst" and r["Region"] == "West"]
print(f"Analysts in West: n={len(west)} mean={st.mean(west):.2f}")
print(f"All Analysts:     n={len(analyst)} mean={st.mean(analyst):.2f}")

print(f"Analyst mean with    top earner: {st.mean(analyst):.2f}")
trimmed = analyst[:-1]
print(f"Analyst mean without top earner: {st.mean(trimmed):.2f}")
print(f"difference: {st.mean(analyst) - st.mean(trimmed):.2f}")

body = [v for v in analyst if v <= 300000]
print(f"mean of the other {len(body)}: {st.mean(body):.2f}")
print(f"median of the other {len(body)}: {st.median(body):.2f}")

def percentile(values, p):
    s = sorted(values)
    k = (len(s) - 1) * p
    lo = int(k); hi = min(lo + 1, len(s) - 1)
    return s[lo] if lo == hi else s[lo] + (s[hi] - s[lo]) * (k - lo)

for label, v in (("Analyst", analyst), ("Coordinator", coord)):
    print(f"{label:<12} min={min(v):>9.2f} Q1={percentile(v,.25):>9.2f} "
          f"med={percentile(v,.50):>9.2f} Q3={percentile(v,.75):>9.2f} "
          f"max={max(v):>9.2f}")