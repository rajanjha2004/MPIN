from mpin.checker import analyze_pin
from mpin.utils import is_valid_date
from mpin.report import generate_mpin_report  # NEW

print("\n<<< Welcome to MPIN Setup and Analysis >>>")

dob_self = input("Enter your DOB (DDMMYYYY): ").strip()
if dob_self and not is_valid_date(dob_self):
    print("<<< Invalid DOB format. Ignoring it. >>>")
    dob_self = ""

dob_spouse = input("Enter your Spouse's DOB (DDMMYYYY) [optional]: ").strip()
if dob_spouse and not is_valid_date(dob_spouse):
    print("<<< Invalid Spouse DOB. Ignoring it. >>>")
    dob_spouse = ""

anniversary = input("Enter your Anniversary Date (DDMMYYYY) [optional]: ").strip()
if anniversary and not is_valid_date(anniversary):
    print("<<< Invalid Anniversary. Ignoring it. >>>")
    anniversary = ""

pin = input("\n<<< Set your 4 or 6-digit MPIN: ").strip()

strength, reasons = analyze_pin(pin, dob_self, dob_spouse, anniversary)

generate_mpin_report(pin, strength, reasons, dob_self, dob_spouse, anniversary)
