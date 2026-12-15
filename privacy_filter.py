
"""U3 privacy filter -- SUPPLIED MODULE (U3 L17).

You did not write this file, and you are not asked to rewrite it. It is the
gate your dashboard calls BEFORE it draws anything, provided so the dashboard
lab can run. Read check_identifiers, k_value, check_small_cells and
privacy_gate before you use them: the Unit 3 assessment asks you to explain
why ok is False blocks the chart and why a warning does not.

Nothing in this module prints anything on import, and nothing runs a demo on
import -- so `from privacy_filter import privacy_gate` is silent.
"""
from collections import Counter

DIRECT_IDENTIFIERS = {
    "Member_ID", "First_Name", "Last_Name", "Name", "Patient_ID",
}
QUASI_IDENTIFIERS = {
    "Age", "Zip_Code", "City", "Signup_Date", "Visit_Date",
}
SENSITIVE = {"Membership_Tier", "Condition", "Insurance_Plan"}

MIN_K = 5


def check_identifiers(rows):
    """Return (problems, quasi-identifiers present). Empty problems means pass."""
    present = set(rows[0].keys())
    problems = []
    for col in sorted(DIRECT_IDENTIFIERS & present):
        problems.append(f"direct identifier present: {col!r}")
    quasi = sorted(QUASI_IDENTIFIERS & present)
    return problems, quasi


def k_value(rows, fields):
    """Smallest group size over the given fields. 0 if rows is empty."""
    if not rows:
        return 0
    return min(Counter(tuple(r[f] for f in fields) for r in rows).values())


def check_k(rows, published_fields, min_k=MIN_K):
    if not published_fields:
        return []
    k = k_value(rows, published_fields)
    if k >= min_k:
        return []
    counts = Counter(tuple(r[f] for f in published_fields) for r in rows)
    singles = [key for key, c in counts.items() if c == 1]
    return [f"k={k} over {published_fields} is below k>={min_k}: "
            f"{len(singles)} individually identifiable rows"]


def check_small_cells(rows, group_col, min_k=MIN_K):
    counts = Counter(r[group_col] for r in rows)
    return [f"small cell: {group_col}={name!r} has only {c} row(s)"
            for name, c in sorted(counts.items()) if c < min_k]


def privacy_gate(rows, published_fields, group_cols, min_k=MIN_K):
    """Return (ok, problems, warnings).

    ok is False when ANY problem is found -- a warning alone does not block,
    but a warning is still reported so the report can mention it.
    The caller MUST NOT draw a chart when ok is False."""
    problems = []
    warnings = []
    if not rows:
        return False, ["no rows to publish"], []

    id_problems, quasi = check_identifiers(rows)
    problems.extend(id_problems)

    problems.extend(check_k(rows, published_fields, min_k))

    for col in group_cols:
        problems.extend(check_small_cells(rows, col, min_k))

    if quasi:
        warnings.append(
            f"quasi-identifiers still published: {quasi} -- "
            f"state in the report how each is generalised"
        )
    return (not problems), problems, warnings


def describe_result(ok, problems, warnings):
    if ok:
        out = ["Privacy check PASSED. Safe to publish."]
        for w in warnings:
            out.append(f"  note: {w}")
        return "\n".join(out)
    lines = ["Privacy check FAILED. Nothing will be published.", ""]
    lines += [f"  - {p}" for p in problems]
    lines += ["", "Fix the data or the report fields, then try again."]
    return "\n".join(lines)


def anonymize(rows, age_width=15):
    out = []
    for r in rows:
        new = {k: v for k, v in r.items()
               if k not in ("First_Name", "Last_Name", "Member_ID",
                            "Zip_Code", "Signup_Date")}
        a = int(new["Age"]); lo = a // age_width * age_width
        new["Age"] = f"{lo}-{lo + age_width - 1}"
        out.append(new)
    return out

