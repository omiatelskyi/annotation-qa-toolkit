"""Dataset validation and inter-annotator agreement for labelled data."""
from collections import Counter

def validate_records(records, allowed_labels) -> dict:
    problems, seen = [], set()
    for i, r in enumerate(records):
        rid = r.get("id")
        if rid is None: problems.append(f"record {i}: missing id")
        elif rid in seen: problems.append(f"record {i}: duplicate id {rid}")
        seen.add(rid)
        if not str(r.get("text","")).strip(): problems.append(f"record {i}: empty text")
        if r.get("label") not in allowed_labels: problems.append(f"record {i}: label {r.get('label')!r} not allowed")
    return {"records": len(records), "problems": problems, "valid": not problems}

def class_balance(records) -> dict:
    counts = Counter(r.get("label") for r in records)
    total = sum(counts.values()) or 1
    return {k: {"count": v, "share": round(v/total, 4)} for k, v in sorted(counts.items())}

def cohens_kappa(a, b) -> float:
    if len(a) != len(b) or not a: raise ValueError("equal non-empty label lists required")
    n = len(a); po = sum(1 for x, y in zip(a, b) if x == y) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[k]/n) * (cb[k]/n) for k in set(a) | set(b))
    return round((po - pe) / (1 - pe), 4) if pe != 1 else 1.0

def agreement_report(a, b) -> dict:
    k = cohens_kappa(a, b)
    level = "almost perfect" if k >= 0.81 else "substantial" if k >= 0.61 else "moderate" if k >= 0.41 else "fair" if k >= 0.21 else "slight"
    return {"kappa": k, "level": level, "n": len(a)}

def jaccard(a: str, b: str) -> float:
    sa, sb = set(a.lower().split()), set(b.lower().split())
    return round(len(sa & sb) / len(sa | sb), 4) if sa | sb else 1.0
def near_duplicates(records, threshold: float = 0.9) -> list:
    pairs=[]
    for i in range(len(records)):
        for j in range(i+1, len(records)):
            s=jaccard(records[i].get("text",""), records[j].get("text",""))
            if s >= threshold: pairs.append({"a": records[i].get("id"), "b": records[j].get("id"), "similarity": s})
    return pairs
def leakage_check(train, test) -> list:
    train_texts={r.get("text","").strip().lower() for r in train}
    return [r.get("id") for r in test if r.get("text","").strip().lower() in train_texts]
