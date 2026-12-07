import csv
from collections import Counter

DIRECT_IDENTIFIERS = {"First_Name", "Last_Name", "Member_ID"}
QUASI_IDENTIFIERS = {"Age", "Zip_Code", "City", "Signup_Date"}
MIN_K = 5

with open("data/u3_project_dataset.csv") as f:
    lines = [ln for ln in f.read().splitlines() if not ln.strip().startswith("#")]

rows = list(csv.DictReader(lines))
print(len(rows), "members")
print("columns:", list(rows[0].keys()))
def k_value(rows, fields):
    """Smallest group size when we publish exactly these fields.
    k=1 means every single person is uniquely identified.
    Returns 0 for an empty result, so suppression can never crash."""
    if not rows:
        return 0
    counts = Counter(tuple(r[f] for f in fields) for r in rows)
    return min(counts.values())

combos = [
    (["Zip_Code"],                 "zip code alone"),
    (["Age"],                      "age alone"),
    (["Age", "Zip_Code"],          "age + zip"),
    (["City", "Age", "Zip_Code"],  "city + age + zip"),
    (["Age", "City", "Membership_Tier"], "age + city + tier"),
]
for fields, label in combos:
    c = Counter(tuple(r[f] for f in fields) for r in rows)
    singles = sum(1 for k in c if c[k] == 1)
    print(f"{label:<22} groups={len(c):>4}  k={min(c.values()):>3}  unique people={singles:>3}")
def suppress(rows, field, min_k=MIN_K):
    counts = Counter(r[field] for r in rows)
    keep = [r for r in rows if counts[r[field]] >= min_k]
    dropped = len(rows) - len(keep)
    return keep, dropped

for field in ("City", "Membership_Tier", "Zip_Code", "Age"):
    kept, dropped = suppress(rows, field)
    print(f"group by {field:<16} keep {len(kept):>3} drop {dropped:>3}  "
          f"k_now={k_value(kept, [field])}")
for rule in (3, 5, 10):
    kept, dropped = suppress(rows, "Zip_Code", rule)
    print(f"k>={rule:<3} keep {len(kept):>3} drop {dropped:>3}")

def age_band(age_str, width=10):
    a = int(age_str)
    lo = a // width * width
    return f"{lo}-{lo + width - 1}"

def zip_prefix(zip_str, digits=3):
    return zip_str[:digits]

banded = [dict(r, Age_Band=age_band(r["Age"]), Zip3=zip_prefix(r["Zip_Code"])) for r in rows]
print("Age_Band values:", sorted(Counter(b["Age_Band"] for b in banded)))
print("Zip3 values:", sorted(Counter(b["Zip3"] for b in banded)))

for fields, label in ((["Age_Band"],               "age band (10-wide)"),
                      (["Zip3"],                   "zip prefix (3)"),
                      (["Age_Band", "City"],       "age band + city"),
                      (["Age_Band", "City", "Membership_Tier"], "age band + city + tier")):
    c = Counter(tuple(b[f] for f in fields) for b in banded)
    singles = sum(1 for k in c if c[k] == 1)
    print(f"{label:<26} groups={len(c):>3}  k={min(c.values()):>3}  unique={singles:>3}")

cross = Counter((b["Zip3"], b["City"]) for b in banded)
for (z, city), n in sorted(cross.items()):
    print(f"  {z} -> {city:<10} {n}")