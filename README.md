# MPIN Strength Analyzer

## Overview

This project implements an MPIN (Mobile Personal Identification Number) strength analyzer to determine whether a user's chosen MPIN is secure or not. It validates MPINs based on two core criteria:

1. Whether the MPIN is commonly used and easily guessable.
2. Whether the MPIN can be derived from the user’s demographic information like date of birth, spouse's date of birth, or anniversary.

The system supports both 4-digit and 6-digit MPINs and returns a clear result with the strength and reasons for weakness (if any).

## Project Setup Instructions

1. As Per Instructions I have Zipped this assigment into zip folder, therefore extract it to a folder

2. Create a virtual environment
   Use a Python virtual environment to manage dependencies cleanly.

   > > python -m venv venv

3. Activate the virtual environment

   > > venv\Scripts\activate

4. Install dependencies
   > > pip install -r requirements.txt

## How to Run the Application

1. Option 1: Command Line Interface (CLI)
   > > python cli.py --pin 1234 --dob 01012000 --spouse_dob 05051998 --anniversary 15082015
   > > It will output the MPIN strength and reasons (if any).

Option 2: Interactive Input (Bank-style)

> > python banking_style_input.py
> > This will prompt the user step-by-step for DOBs and MPIN like a mobile banking app setup.

## Understanding the Output

The program returns:
-> Strength: STRONG or WEAK
Reasons: A list of triggered rules, empty if MPIN is strong.

-> Each rule corresponds to:
COMMONLY_USED: MPIN is among the most frequently used PINs (e.g., 1234, 1111).
DEMOGRAPHIC_DOB_SELF: MPIN matches a pattern from the user's own date of birth.
DEMOGRAPHIC_DOB_SPOUSE: MPIN matches a pattern from the spouse's date of birth.
DEMOGRAPHIC_ANNIVERSARY: MPIN matches a pattern from the anniversary date.
INVALID_PIN: MPIN is not a valid 4-digit or 6-digit number.

## Expected Outcomes as per Problem Statement

1. Part A: Common PIN Check (4-digit only)
   Input: 1234
   Output: Strength = WEAK
   Reason = ["COMMONLY_USED"]
   The system checks if the entered 4-digit PIN is in the common_pins.txt list.

2. Part B: Demographics-Based Analysis
   Input: MPIN = 2004, DOB = 28092004
   Output: Strength = WEAK
   Reason = ["DEMOGRAPHIC_DOB_SELF"]
   The system identifies if MPIN contains patterns derived from demographic dates.

3. Part C: Detailed Reason Output
   If MPIN is weak, output all triggered reasons from:
   COMMONLY_USED
   DEMOGRAPHIC_DOB_SELF
   DEMOGRAPHIC_DOB_SPOUSE
   DEMOGRAPHIC_ANNIVERSARY
   If MPIN is strong, the reason list is empty.

4. Part D: 6-digit MPIN
   Input: 150820, Anniversary = 15082023
   Output: Strength = WEAK
   Reason = ["DEMOGRAPHIC_ANNIVERSARY"]
   Both 4-digit and 6-digit MPINs are supported and checked accordingly.

## Running Tests

The test suite is implemented using pytest. It includes 20+ test scenarios covering:
-> Common PINs
-> Valid/invalid demographics
-> All individual rule matches
-> Combined rule triggers
-> Invalid PIN formats and edge cases
To run the test cases:
-> pytest

Additional Notes

> > All file paths, values, and rules are configurable and no hardcoded values are used in the logic.
> > File: config.py holds constants and configuration.
> > File: common_pins.txt contains a list of commonly used PINs.
> > Output can be easily extended into UI or integrated with a mobile banking interface.

Thankyou
