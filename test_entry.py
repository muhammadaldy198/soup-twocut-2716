"""Gate tests for the two-cut soup rescue plan."""

import re

from main import PLAN


def test_caps():
    assert 1 <= len(PLAN.encode("utf-8")) <= 780
    assert len(PLAN.split()) <= 120
    assert PLAN.strip()


def test_numbered_amounts_times():
    for n in range(1, 5):
        assert re.search(rf"^{n}\. ", PLAN, re.M), n
    for token in ("1 litre", "400g", "500ml", "150g", "100g",
                  "225ml", "100ml", "6 minutes", "5 minutes",
                  "10 minutes"):
        assert token in PLAN, token


def test_mechanism_branches_waste():
    low = PLAN.lower()
    for token in ("ladle", "keep it", "unsalted tinned tomatoes",
                  "meanwhile", "test bowl", "harsh", "bland",
                  "half couscous", "freeze leftover broth",
                  "no couscous"):
        assert token in low, token
    assert low.rstrip().splitlines()[-1].startswith("why:")


def test_no_brands_links():
    assert "http" not in PLAN
    assert "www" not in PLAN


def test_salt_model():
    # Pot 2.0-3.5 litres: remove 1 litre broth, add 900ml unsalted.
    # Bowl one-third couscous, harsh branch one-half.
    for volume in (2.0, 2.5, 3.0, 3.5):
        pot = (volume - 1.0) / (volume - 0.1)
        assert pot * (2 / 3) < 0.52, (volume, pot)
        assert pot * 0.5 < 0.39, (volume, pot)


if __name__ == "__main__":
    test_caps()
    test_numbered_amounts_times()
    test_mechanism_branches_waste()
    test_no_brands_links()
    test_salt_model()
    print("5/5 OK", len(PLAN.split()), "words",
          len(PLAN.encode("utf-8")), "bytes")
