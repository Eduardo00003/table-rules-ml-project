# Machine Learning from Tables (PSR Rules)

This project finds **simple decision rules** from data tables.

If you are wondering, **yes, this is a form of machine learning**: instead of training a neural network, it learns clear `IF ... THEN ...` rules from data.

## What this project does (in plain language)

Each table has columns:
- `A, B, C, D` (inputs)
- `Y` (the output we want to predict)
- `Label` (just row number)

The scripts:
1. Read a CSV table
2. Measure how strongly each input is connected to `Y=1` using PSR
3. Build perfect rules
4. Check the rules against all rows

A **perfect** rule set means it matches every row with no mistakes.

## Final rules found

### Table 1
- Rule 1: If `B=1` and `D=1`, then `Y=1`
- Rule 2: If `A=1` and `B=1` and `C=1`, then `Y=1`
- Otherwise `Y=0`
- Formula: `Y = (B AND D) OR (A AND B AND C)`

### Table 2
- Rule 1: If `A=1` and `D=1`, then `Y=1`
- Rule 2: If `B=1` and `C=1`, then `Y=1`
- Otherwise `Y=0`
- Formula: `Y = (A AND D) OR (B AND C)`

### Table 3
- Rule 1: If `A=1` and `B=1`, then `Y=1`
- Rule 2: If `C=1` and `D=0`, then `Y=1`
- Otherwise `Y=0`
- Formula: `Y = (A AND B) OR (C AND NOT D)`

## Verified results

All three tables are fully matched by their rules:
- Table 1: `100/100` correct, `0` mismatches
- Table 2: `100/100` correct, `0` mismatches
- Table 3: `100/100` correct, `0` mismatches

## Output screenshots

### Table 1 output
![Table 1 output](Project1-A05169790-Table1-output.png)

### Table 2 output
![Table 2 output](Project1-A05169790-Table2-output.png)

### Table 3 output
![Table 3 output](Project1-A05169790-Table3-output.png)

## How to run

This project uses Python 3 and only built-in libraries (`csv`, `itertools`, `pathlib`).

From this folder, run:

```bash
python3 Project1-A05169790-Table1.py
python3 Project1-A05169790-Table2.py
python3 Project1-A05169790-Table3.py
```

### Important note about CSV names

The scripts currently expect these filenames:
- `Table1_dataset.csv`
- `Table2_dataset.csv`
- `Table3_dataset.csv`

But this folder currently has:
- `Project1-A05169790-Table1.csv.csv`
- `Project1-A05169790-Table2.csv.csv`
- `Project1-A05169790-Table3.csv.csv`

You can either rename/copy the files, or edit the filename in each Python script.

Example copy commands:

```bash
cp Project1-A05169790-Table1.csv.csv Table1_dataset.csv
cp Project1-A05169790-Table2.csv.csv Table2_dataset.csv
cp Project1-A05169790-Table3.csv.csv Table3_dataset.csv
```

## Project files

- `Project1-A05169790-Table1.py`
- `Project1-A05169790-Table2.py`
- `Project1-A05169790-Table3.py`
- `Project1-A05169790-Table1.csv.csv`
- `Project1-A05169790-Table2.csv.csv`
- `Project1-A05169790-Table3.csv.csv`
- `Project1-A05169790-Table1-output.png`
- `Project1-A05169790-Table2-output.png`
- `Project1-A05169790-Table3-output.png`
- `Project1-A05169790-Report.pdf`
- `Project1-A05169790-README.pdf`
