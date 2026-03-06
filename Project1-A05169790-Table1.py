import csv

filename = "Table1_dataset.csv"   # put the CSV in the same folder as this script

rows = []
with open(filename, newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append({k: int(v) for k, v in row.items()})

def psr(rows_subset, param):
    denominator = sum(1 for r in rows_subset if r[param] == 1)
    numerator = sum(1 for r in rows_subset if r[param] == 1 and r["Y"] == 1)
    value = numerator / denominator if denominator else 0.0
    return numerator, denominator, value

def show_psr(rows_subset, params, title):
    print(title)
    for p in params:
        num, den, value = psr(rows_subset, p)
        print(f"{p}: {num}/{den} = {value:.6f}")
    print()

print("PSR(P) = #(rows where P=1 and Y=1) / #(rows where P=1)\n")

# Step 1: overall PSR values
show_psr(rows, ["A", "B", "C", "D"], "Step 1: overall PSR values")

# Highest PSR is B
b_subset = [r for r in rows if r["B"] == 1]
show_psr(b_subset, ["A", "C", "D"], "Step 2: inside subset B=1")

print("Since PSR(D | B=1) = 1, Rule 1 is:")
print("R1: IF B=1 AND D=1 THEN Y=1\n")

# Remove rows covered by Rule 1
remaining = [r for r in rows if not (r["B"] == 1 and r["D"] == 1)]
remaining_b = [r for r in remaining if r["B"] == 1]
show_psr(remaining_b, ["A", "C"], "Step 3: remaining rows after removing Rule 1 rows and keeping B=1")

print("A and C tie, choose A.\n")

remaining_ba = [r for r in remaining_b if r["A"] == 1]
show_psr(remaining_ba, ["C"], "Step 4: inside remaining subset A=1 and B=1")

print("Since PSR(C | remaining, A=1, B=1) = 1, Rule 2 is:")
print("R2: IF A=1 AND B=1 AND C=1 THEN Y=1\n")

def predict(r):
    rule1 = (r["B"] == 1 and r["D"] == 1)
    rule2 = (r["A"] == 1 and r["B"] == 1 and r["C"] == 1)
    return 1 if (rule1 or rule2) else 0

correct = 0
false_positives = 0
false_negatives = 0

for r in rows:
    pred = predict(r)
    if pred == r["Y"]:
        correct += 1
    if pred == 1 and r["Y"] == 0:
        false_positives += 1
    if pred == 0 and r["Y"] == 1:
        false_negatives += 1

print("Final perfect rules:")
print("R1: IF B=1 AND D=1 THEN Y=1")
print("R2: IF A=1 AND B=1 AND C=1 THEN Y=1")
print("Equivalent Boolean form: Y = (B AND D) OR (A AND B AND C)\n")

print("Verification:")
print(f"Correct rows = {correct}/{len(rows)}")
print(f"False positives = {false_positives}")
print(f"False negatives = {false_negatives}")
print("All rows satisfied? YES" if false_positives == 0 and false_negatives == 0 else "All rows satisfied? NO")