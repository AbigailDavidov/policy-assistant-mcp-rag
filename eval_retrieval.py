"""Compare source retrieval with and without graph expansion."""

from retrieval import search

CASES = [
    ("Travel reimbursement submission", {"TRAVEL-1", "APPROVAL-1"}),
    ("Vendor onboarding", {"VENDOR-1", "APPROVAL-2"}),
    ("Meal expense limits", {"EXPENSE-1"}),
    ("Cryptocurrency wallet recovery", set()),
]


def evaluate(expand_graph):
    passed = 0
    for question, expected in CASES:
        actual = {row["id"] for row in search(question, limit=1, expand_graph=expand_graph)}
        matches = actual == expected
        passed += matches
        print(f"{'PASS' if matches else 'FAIL'} {question}: {sorted(actual)}")
    return passed


if __name__ == "__main__":
    for expand_graph in (False, True):
        print(f"Graph expansion: {expand_graph}")
        print(f"Exact source matches: {evaluate(expand_graph)}/{len(CASES)}\n")
