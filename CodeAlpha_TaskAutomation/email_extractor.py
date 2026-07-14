"""
CodeAlpha Python Programming Internship - Task 3
Task Automation with Python Scripts

Automates a real-life repetitive task: extracting all email addresses
from a .txt file and saving them to another file.

Key Concepts Used: os, re, file handling.
"""

import os
import re

EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")


def extract_emails_from_file(input_path):
    """Read a text file and return a sorted list of unique email addresses found."""
    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    emails = EMAIL_PATTERN.findall(content)
    unique_sorted_emails = sorted(set(emails))
    return unique_sorted_emails


def save_emails_to_file(emails, output_path):
    """Write the list of emails to an output file, one per line."""
    with open(output_path, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")


def main():
    print("=" * 50)
    print("Email Address Extractor")
    print("=" * 50)

    input_path = input("Enter path to the input .txt file (default: sample_input.txt): ").strip()
    if not input_path:
        input_path = "sample_input.txt"

    output_path = input("Enter path for the output file (default: extracted_emails.txt): ").strip()
    if not output_path:
        output_path = "extracted_emails.txt"

    try:
        emails = extract_emails_from_file(input_path)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return

    if not emails:
        print("No email addresses were found in the input file.")
        return

    save_emails_to_file(emails, output_path)

    print(f"\nFound {len(emails)} unique email address(es):")
    for email in emails:
        print(f"  - {email}")
    print(f"\nSaved to '{output_path}'.")


if __name__ == "__main__":
    main()
