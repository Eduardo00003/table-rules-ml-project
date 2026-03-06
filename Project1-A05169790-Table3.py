import csv
from itertools import combinations, product
from pathlib import Path

CSV_PATH = Path(__file__).with_name("Table3_dataset.csv")


def load_rows(csv_path):
    with csv_path.open(newline="") as f:
        reader = csv.DictReader(f)
        return [{k: int(v) for k, v in row.items()} for row in reader]


rows = load_rows(CSV_PATH)
if not rows:
    raise ValueError("Table3_dataset.csv is empty.")

params = [c for c in rows[0].keys() if c not in ("Label", "Y")]


def row_matches_term(row, term):
    # term = list of (column, value) pairs, e.g. [("A",1), ("B",1)] or [("C",1), ("D",0)]
    return all(row[col] == val for col, val in term)

def term_name(term):
    pieces = []
    for col, val in term:
        pieces.append(col if val == 1 else f"~{col}")
    return "".join(pieces)

def psr(rows, term):
    covered = [r for r in rows if row_matches_term(r, term)]
    total = len(covered)
    pos = sum(1 for r in covered if r["Y"] == 1)
    bad_labels = [r["Label"] for r in covered if r["Y"] == 0]
    value = (pos / total) if total else 0.0
    return pos, total, value, bad_labels

print("SINGLE PARAMETER PSR VALUES")
for p in params:
    pos, total, value, bad = psr(rows, [(p, 1)])
    print(f"PSR({p}) = {pos}/{total} = {value:.4f} | bad labels = {bad}")

print("\nSINGLE NEGATED PARAMETER PSR VALUES")
for p in params:
    pos, total, value, bad = psr(rows, [(p, 0)])
    print(f"PSR(~{p}) = {pos}/{total} = {value:.4f} | bad labels = {bad}")

# Search all conjunctions of literals up to all variables
perfect_terms = []
for r in range(1, len(params) + 1):
    for cols in combinations(params, r):
        for vals in product([0, 1], repeat=r):
            term = list(zip(cols, vals))
            pos, total, value, bad = psr(rows, term)
            if total == 0:
                continue
            covered_pos_labels = {x["Label"] for x in rows if row_matches_term(x, term) and x["Y"] == 1}
            info = {
                "term": term,
                "name": term_name(term),
                "pos": pos,
                "total": total,
                "psr": value,
                "bad": bad,
                "covered": covered_pos_labels,
            }
            if abs(value - 1.0) < 1e-12:
                perfect_terms.append(info)

print("\nPERFECT TERMS (PSR = 1)")
for t in sorted(perfect_terms, key=lambda x: (len(x["term"]), -x["total"], x["name"])):
    covered = sorted(t["covered"])
    print(f'{t["name"]}: {t["pos"]}/{t["total"]} = {t["psr"]:.4f} | positive labels = {covered}')

positive_labels = {r["Label"] for r in rows if r["Y"] == 1}

# Find smallest exact cover of all positive rows using perfect terms
best_solution = None
for k in range(1, 6):
    for combo in combinations(perfect_terms, k):
        union_cov = set()
        for t in combo:
            union_cov |= t["covered"]
        if union_cov == positive_labels:
            best_solution = combo
            break
    if best_solution is not None:
        break

print("\nFINAL MINIMAL PERFECT RULE SET")
if best_solution is None:
    print("No exact cover found using perfect terms.")
else:
    for i, t in enumerate(best_solution, start=1):
        print(f"Rule {i}: {t['name']} -> Y=1")

# Regenerate Y from the discovered rules
pred = []
for row in rows:
    yhat = 1 if best_solution and any(row_matches_term(row, t["term"]) for t in best_solution) else 0
    pred.append(yhat)

mismatch = [r for r, yhat in zip(rows, pred) if yhat != r["Y"]]

print("\nVERIFICATION")
print(f"Total rows              = {len(rows)}")
print(f"Original Y=1 rows       = {sum(1 for r in rows if r['Y'] == 1)}")
print(f"Regenerated Y=1 rows    = {sum(pred)}")
print(f"Mismatched rows         = {len(mismatch)}")
if len(mismatch) == 0:
    print("All rows satisfied exactly.")
else:
    for r in mismatch:
        print(f"Label={r['Label']}, A={r['A']}, B={r['B']}, C={r['C']}, D={r['D']}, Y={r['Y']}")

print("\nREGENERATED FORMULA")
if best_solution is None:
    print("No regenerated formula available.")
else:
    print("Y = 1 iff " + " OR ".join(term_name(t["term"]) for t in best_solution))
