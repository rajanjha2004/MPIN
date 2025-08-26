from datetime import datetime


def load_common_pins(filepath: str = "data/common_pins.txt") -> set:
    try:
        with open(filepath, "r") as file:
            return set(line.strip() for line in file if line.strip())
    except FileNotFoundError:
        print(f"Error: Could not find {filepath}.")
        return set()


def is_valid_date(date_str: str) -> bool:

    if len(date_str) != 8 or not date_str.isdigit():
        return False

    try:
        datetime.strptime(date_str, "%d%m%Y")
        return True
    except ValueError:
        return False


def generate_patterns_from_date(date: str) -> set:

    if not is_valid_date(date):
        return set()

    dd = date[:2]
    mm = date[2:4]
    yyyy = date[4:]
    yy = date[6:]

    patterns = set()

    patterns.update({dd, mm, yy, yyyy})

    patterns.update({
        dd + mm,
        mm + dd,
        dd + yy,
        yy + dd,
        mm + yy,
        yy + mm,
        yyyy[:2] + dd,
        dd + yyyy[:2],
        yyyy[-2:] + mm,
    })

    patterns.update({
        dd + mm + yy,
        mm + dd + yy,
        dd + mm + yyyy[:2],
        dd + mm + yyyy,
        yy + mm + dd,
        mm + dd + yyyy,
        dd + yy + mm,
        mm + yy + dd
    })

    return patterns


def is_pattern_based_pin(pin: str) -> bool:
    if not pin.isdigit():
        return False
    if len(pin) < 4:
        return False

    if len(set(pin)) == 1:
        return True

    inc_sequence = "01234567890123456789"
    if pin in inc_sequence:
        return True

    dec_sequence = "98765432109876543210"
    if pin in dec_sequence:
        return True
    if pin in {"1234", "0000", "1111", "2222", "3333", "4444", "5555", "6666", "7777", "8888", "9999"}:
        return True
    if pin == pin[::-1]:
        return True

    known_patterns = {"2580", "1379", "159", "147", "3210", "456", "789", "7410"}
    if pin in known_patterns:
        return True

    return False
