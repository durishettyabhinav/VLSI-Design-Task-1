"""Task 01 - Specify logic. Reference model + checker (synthetic practice data only).
Spec: Y = (NOT reset) AND enable AND input_a AND input_b   (reset has priority)
"""
import csv, sys, json

FIELDS = ["case_id","reset","enable","input_a","input_b","expected_output"]

def model(reset, enable, a, b):
    return int((not reset) and enable and a and b)

def parse_bit(name, raw):
    if raw is None or raw.strip() == "":
        raise ValueError(f"MISSING value in '{name}' (not silently replaced)")
    if raw.strip() not in ("0","1"):
        raise ValueError(f"CONSTRAINT VIOLATION: '{name}'={raw!r} is not 0/1")
    return int(raw.strip())

def evaluate(row):
    r,e,a,b = (parse_bit(k,row[k]) for k in ("reset","enable","input_a","input_b"))
    return model(r,e,a,b)

def run_file(path):
    results = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            try:
                obs = evaluate(row)
                exp = int(row["expected_output"])
                results.append((row["case_id"], exp, obs, "PASS" if exp==obs else "FAIL"))
            except ValueError as ex:
                results.append((row["case_id"], row.get("expected_output",""), "REJECTED", str(ex)))
    return results

if __name__ == "__main__":
    for r in run_file(sys.argv[1]): print(*r, sep=" | ")
