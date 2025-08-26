import argparse
from mpin.checker import analyze_pin

def main():
    parser = argparse.ArgumentParser(description="Check the strength of a 4/6-digit MPIN.")
    parser.add_argument("--pin", required=True, help="4 or 6 digit MPIN")
    parser.add_argument("--dob", default="", help="Your DOB in DDMMYYYY format")
    parser.add_argument("--spouse_dob", default="", help="Spouse DOB in DDMMYYYY format")
    parser.add_argument("--anniversary", default="", help="Anniversary date in DDMMYYYY format")

    args = parser.parse_args()

    strength, reasons = analyze_pin(args.pin, args.dob, args.spouse_dob, args.anniversary)

    print(f"\nMPIN: {args.pin}")
    print(f"Strength: {strength}")
    print(f"Reasons: {', '.join(reasons) if reasons else []}")

    if strength == "WEAK":
        if "INVALID_PIN" in reasons:
            print("-->> Invalid PIN format. Please use only 4 or 6 digits (numeric only).")
        else:
            print("-->> Your MPIN is weak. Try avoiding predictable patterns or demographic info.")
    else:
        print("-->> Your MPIN looks strong and secure.")

if __name__ == "__main__":
    main()
