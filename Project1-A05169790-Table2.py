import csv
from itertools import combinations

FILE_PATH = "Table2_dataset.csv"   # change path if needed
PARAMS = ["A", "B", "C", "D"]

rows = []
with open(FILE_PATH, newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append({k: int(v) for k, v in row.items()})


def psr(predicate):
    covered = [r for r in rows if predicate(r)]
    total = len(covered)
    good = sum(1 for r in covered if r["Y"] == 1)
    value = (good / total) if total else 0.0
    labels_good = [r["Label"] for r in covered if r["Y"] == 1]
    labels_bad = [r["Label"] for r in covered if r["Y"] == 0]
    return good, total, value, labels_good, labels_bad


print("SINGLE PARAMETER PSR VALUES")
for p in PARAMS:
    good, total, value, _, _ = psr(lambda r, p=p: r[p] == 1)
    print(f"PSR({p}) = {good}/{total} = {value:.4f}")

print("\nPAIR PSR VALUES")
for p, q in combinations(PARAMS, 2):
    good, total, value, _, bad = psr(lambda r, p=p, q=q: r[p] == 1 and r[q] == 1)
    print(f"PSR({p}{q}) = {good}/{total} = {value:.4f} | bad labels = {bad}")

# Final perfect rules
rule1 = lambda r: r["A"] == 1 and r["D"] == 1
rule2 = lambda r: r["B"] == 1 and r["C"] == 1

good1, total1, value1, labels1, _ = psr(rule1)
good2, total2, value2, labels2, _ = psr(rule2)

print("\nFINAL PERFECT RULES")
print(f"Rule 1: IF A=1 AND D=1 THEN Y=1   -> PSR(AD) = {good1}/{total1} = {value1:.4f}")
print(f"Rule 2: IF B=1 AND C=1 THEN Y=1   -> PSR(BC) = {good2}/{total2} = {value2:.4f}")
print("Default: ELSE Y=0")

print(f"Rule 1 labels: {labels1}")
print(f"Rule 2 labels: {labels2}")
print(f"Overlap labels: {sorted(set(labels1) & set(labels2))}")
print(f"Union size: {len(set(labels1) | set(labels2))}")
print(f"Total Y=1 rows: {sum(1 for r in rows if r['Y'] == 1)}")

# Verification
mismatches = []
for r in rows:
    pred = 1 if (rule1(r) or rule2(r)) else 0
    if pred != r["Y"]:
        mismatches.append((r["Label"], pred, r["Y"]))

print("\nVERIFICATION")
if not mismatches:
    print("All rows are satisfied. Mismatches = 0")
else:
    print("Mismatches found:", mismatches)