"""Check the term assurance premiums using backward recursion.

Excel and R sum year-by-year cash flows. This works backwards from expiry:
    A(x) = v * (q(x) + p(x) * A(x+1))     death benefit of 1
    a(x) = 1 + v * p(x) * a(x+1)          annuity-due of 1
Only the mortality rates are read from the workbook.
"""
from pathlib import Path

from openpyxl import load_workbook

FILE = (Path(__file__).resolve().parent.parent
        / "Excel_Model" / "Term_Assurance_Pricing_Model.xlsx")


def load_mortality(path):
    sheet = load_workbook(path, data_only=True)["Mortality Table"]
    table = {}
    for age, qx in sheet.iter_rows(min_col=1, max_col=2, values_only=True):
        if isinstance(age, (int, float)) and isinstance(qx, (int, float)):
            table[int(age)] = float(qx)
    return table


def price(table, age=30, term=20, sa=1_000_000, i=0.06,
          initial=3000, renewal=500, comm=0.10, mult=1.0):
    v = 1 / (1 + i)
    benefit = annuity = 0.0
    for x in range(age + term - 1, age - 1, -1):
        q = min(1.0, table[x] * mult)
        benefit = v * (q + (1 - q) * benefit)
        annuity = 1 + v * (1 - q) * annuity
    net = sa * benefit / annuity
    gross = (sa * benefit + initial + renewal * (annuity - 1)) / (annuity * (1 - comm))
    return net, gross


# (test name, changes to the base case, Excel gross premium)
TESTS = [
    ("Base", {}, 2506.79),
    ("Term 1", {"term": 1}, 4357.44),
    ("Term 2", {"term": 2}, 3023.93),
    ("Term 15", {"term": 15}, 2262.39),
    ("Term 25", {"term": 25}, 2887.38),
    ("Interest 4%", {"i": 0.04}, 2592.24),
    ("Interest 8%", {"i": 0.08}, 2434.65),
    ("Mortality 80%", {"mult": 0.8}, 2163.40),
    ("Mortality 120%", {"mult": 1.2}, 2849.61),
    ("Renewal 250", {"renewal": 250}, 2252.09),
    ("Renewal 750", {"renewal": 750}, 2761.49),
    ("Age 20", {"age": 20}, 1856.77),
    ("Age 25", {"age": 25}, 2054.02),
    ("Age 35", {"age": 35}, 3425.92),
    ("Age 40", {"age": 40}, 5011.25),
    ("Age 45", {"age": 45}, 7427.26),
    ("Age 50", {"age": 50}, 10936.21),
    ("Age 55", {"age": 55}, 15913.05),
    ("Age 60", {"age": 60}, 23191.90),
]


# (test name, changes to the base case, Excel net premium)
NET_TESTS = [
    ("Base", {}, 1548.39),
    ("Term 2", {"term": 2}, 934.51),
    ("Age 20", {"age": 20}, 963.96),
    ("Age 25", {"age": 25}, 1141.32),
    ("Age 35", {"age": 35}, 2374.67),
    ("Age 40", {"age": 40}, 3799.69),
    ("Age 45", {"age": 45}, 5971.03),
    ("Age 50", {"age": 50}, 9124.36),
    ("Age 55", {"age": 55}, 13596.99),
    ("Age 60", {"age": 60}, 20138.63),
]


def probability_total(table, age=30, term=20, mult=1.0):
    """P(death within the term) + P(survival to the end). Should equal 1."""
    alive, deaths = 1.0, 0.0
    for x in range(age, age + term):
        q = min(1.0, table[x] * mult)
        deaths += alive * q
        alive *= 1 - q
    return deaths + alive


def run(table):
    passed = total = 0
    for label, position, tests in (("Gross", 1, TESTS), ("Net", 0, NET_TESTS)):
        print(f"\n{label} premium")
        for name, changes, excel in tests:
            total += 1
            try:
                value = price(table, **changes)[position]
            except KeyError as missing:
                print(f"{name:16} age {missing} not in table")
                continue
            ok = abs(value - excel) <= 0.01
            passed += ok
            print(f"{name:16} Python {value:10.2f}  Excel {excel:10.2f}  {'PASS' if ok else 'FAIL'}")

    print("\nProbability total")
    cases = [("Base", {}), ("Term 1", {"term": 1}), ("Term 40", {"term": 40}),
             ("Mortality 300%", {"mult": 3.0}), ("Age 65, term 40", {"age": 65, "term": 40})]
    for name, changes in cases:
        total += 1
        try:
            value = probability_total(table, **changes)
        except KeyError as missing:
            print(f"{name:16} age {missing} not in table")
            continue
        ok = abs(value - 1) <= 1e-9
        passed += ok
        print(f"{name:16} {value:.10f}  {'PASS' if ok else 'FAIL'}")

    print(f"\nPassed {passed} of {total}")


if __name__ == "__main__":
    run(load_mortality(FILE))