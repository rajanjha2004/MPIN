
def generate_mpin_report(pin: str, strength: str, reasons: list[str], dob: str, spouse_dob: str, anniversary: str) -> None:
  
    print("\n <<< MPIN Evaluation Report >>> ")
    print("─" * 50)
    print(f"[Input MPIN]       : {pin}")
    print(f"[DOB]              : {dob or 'Not Provided'}")
    print(f"[Spouse DOB]       : {spouse_dob or 'Not Provided'}")
    print(f"[Anniversary]      : {anniversary or 'Not Provided'}")

    print("\n<<< Rule Checks:")
    all_rules = {
        "COMMONLY_USED": ">> COMMONLY_USED",
        "DEMOGRAPHIC_DOB_SELF": ">> DEMOGRAPHIC_DOB_SELF",
        "DEMOGRAPHIC_DOB_SPOUSE": ">> DEMOGRAPHIC_DOB_SPOUSE",
        "DEMOGRAPHIC_ANNIVERSARY": ">> DEMOGRAPHIC_ANNIVERSARY",
        "INVALID_PIN": "!INVALID_PIN!"
    }

    matched = set(reasons)
    for key, label in all_rules.items():
        if key in matched:
            print(f"   {label:<30} [Not Passed] Found in: {key}")
        else:
            print(f"   {label:<30} [Passed] Not Found in: {key}")

    print("─" * 50)
    print("\n<<< Strength Evaluation:")
    base_score = 100
    penalty = 25 * len(reasons) if strength == "WEAK" else 0
    score = max(0, base_score - penalty)

    print(f"\n<<< Final Score      : {score} / 100")
    print(f"<<< Strength         : {'[STRONG]' if strength == 'STRONG' else '[WEAK]'}")

    if reasons:
        print("\n <<< Weakness Reasons:")
        for r in reasons:
            print(f" - {r}")

    if strength == "WEAK":
        print("\n<<< Suggestions:")
        if "INVALID_PIN" in reasons:
            print(" - Use only 4 or 6 digits, numbers only.")
        if "COMMONLY_USED" in reasons:
            print(" - Avoid using common PINs like 1234, 0000, etc.")
        if any(r.startswith("DEMOGRAPHIC") for r in reasons):
            print(" - Avoid using DOBs or anniversary dates directly.")
        print(" - Try a random but memorable combination like 8391, 726419.")

    print("─" * 50 + "\n")
