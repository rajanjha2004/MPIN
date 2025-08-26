from mpin.utils import (
    load_common_pins,
    generate_patterns_from_date,
    is_valid_date,
    is_pattern_based_pin 
)


def is_commonly_used(pin: str, common_pins: set) -> bool:
    return pin in common_pins or is_pattern_based_pin(pin)


def analyze_pin(pin: str, dob_self: str = "", dob_spouse: str = "", anniversary: str = "") -> tuple[str, list[str]]:

    reasons = []

    if not pin.isdigit() or len(pin) not in (4, 6):
        return "WEAK", ["INVALID_PIN"]

    common_pins = load_common_pins()
    if is_commonly_used(pin, common_pins):
        reasons.append("COMMONLY_USED")

    date_inputs = [
        ("DOB_SELF", dob_self),
        ("DOB_SPOUSE", dob_spouse),
        ("ANNIVERSARY", anniversary),
    ]

    for label, date in date_inputs:
        if is_valid_date(date):
            patterns = generate_patterns_from_date(date)
            if pin in patterns:
                reasons.append(f"DEMOGRAPHIC_{label}")

    strength = "WEAK" if reasons else "STRONG"
    return strength, reasons
