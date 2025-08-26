import pytest
from mpin.checker import analyze_pin

@pytest.mark.parametrize("pin, dob, spouse_dob, anniversary, expected_strength, expected_reasons", [

    # --- Common PIN only ---
    ("1234", "", "", "", "WEAK", ["COMMONLY_USED"]),
    ("0000", "", "", "", "WEAK", ["COMMONLY_USED"]),

    # --- Invalid PIN cases ---
    ("abcd", "", "", "", "WEAK", ["INVALID_PIN"]),
    ("12", "", "", "", "WEAK", ["INVALID_PIN"]),
    ("1234567", "", "", "", "WEAK", ["INVALID_PIN"]),

    # --- Demographic DOB_SELF only ---
    ("0101", "01012000", "", "", "WEAK", ["DEMOGRAPHIC_DOB_SELF"]),
    ("2001", "01012001", "", "", "WEAK", ["DEMOGRAPHIC_DOB_SELF"]),

    # --- Demographic DOB_SPOUSE only ---
    ("2305", "", "23051998", "", "WEAK", ["DEMOGRAPHIC_DOB_SPOUSE"]),
    ("9805", "", "05051998", "", "WEAK", ["DEMOGRAPHIC_DOB_SPOUSE"]),

    # --- Demographic ANNIVERSARY only ---
    ("1508", "", "", "15082015", "WEAK", ["DEMOGRAPHIC_ANNIVERSARY"]),
    ("082015", "", "", "15082015", "WEAK", ["DEMOGRAPHIC_ANNIVERSARY"]),

    # --- Multiple reasons ---
    ("0101", "01012000", "", "01012000", "WEAK", ["COMMONLY_USED", "DEMOGRAPHIC_DOB_SELF", "DEMOGRAPHIC_ANNIVERSARY"]),
    ("2305", "23051998", "23051998", "23051998", "WEAK", ["DEMOGRAPHIC_DOB_SELF", "DEMOGRAPHIC_DOB_SPOUSE", "DEMOGRAPHIC_ANNIVERSARY"]),

    # --- Strong PINs ---
    ("9753", "", "", "", "STRONG", []),
    ("839201", "", "", "", "STRONG", []),

    # --- 6-digit common PIN ---
    ("123456", "", "", "", "WEAK", ["COMMONLY_USED"]),
    ("121212", "", "", "", "WEAK", ["COMMONLY_USED"]),

    # --- Invalid date (should be ignored) ---
    ("0101", "abcd1990", "", "", "WEAK", ["COMMONLY_USED"]),

    # --- Edge cases ---
    ("", "", "", "", "WEAK", ["INVALID_PIN"]),
    ("9999", "", "", "", "STRONG", []),
    ("2000", "01012000", "", "", "WEAK", ["DEMOGRAPHIC_DOB_SELF"]),
    ("2580", "", "", "", "WEAK", ["COMMONLY_USED"]),  # Mobile vertical pattern

    # --- Complex 6-digit match from anniversary ---
    ("150820", "", "", "15082023", "WEAK", ["DEMOGRAPHIC_ANNIVERSARY"]),

])
def test_analyze_pin(pin, dob, spouse_dob, anniversary, expected_strength, expected_reasons):
    strength, reasons = analyze_pin(pin, dob, spouse_dob, anniversary)
    assert strength == expected_strength
    assert set(reasons) == set(expected_reasons)
