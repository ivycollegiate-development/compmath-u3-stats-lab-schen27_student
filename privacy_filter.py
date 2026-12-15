from stats_engine import load, summarise, numeric
def privacy_gate(rows, published_fields, group_cols, min_k=MIN_K):
    """Return (ok, problems, warnings).
DIRECT_IDENTIFIERS = {
    "Member_ID", "First_Name", "Last_Name", "Name", "Patient_ID",
}
QUASI_IDENTIFIERS = {
    "Age", "Zip_Code", "City", "Signup_Date", "Visit_Date",
}
SENSITIVE = {"Membership_Tier", "Condition", "Insurance_Plan"}

MIN_K = 5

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

    safe = anonymize(rows)
print("surviving columns:", list(safe[0].keys()))
print("k(Age band) =", k_value(safe, ["Age"]))               # 15
print("k(Age band + City) =", k_value(safe, ["Age", "City"]))  # 1 -- read this

# 1. the anonymized data, identifying by age band only -- must PASS
ok, probs, warns = privacy_gate(safe, ["Age"], ["City", "Membership_Tier"])
print(describe_result(ok, probs, warns))

# 2. the raw data -- must BLOCK
ok, probs, warns = privacy_gate(rows, ["Age", "Zip_Code"], ["Zip_Code"])
print(describe_result(ok, probs, warns))

# 3. anonymized data, but publishing Age AND City -- must ALSO block
ok, probs, warns = privacy_gate(safe, ["Age", "City"], ["City", "Membership_Tier"])
print(describe_result(ok, probs, warns))
