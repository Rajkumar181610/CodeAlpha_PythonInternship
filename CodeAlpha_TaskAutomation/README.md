# CodeAlpha Task Automation — Email Extractor

A Python automation script built for the **CodeAlpha Python Programming
Internship** (Task 3). This project automates a real-life repetitive task:
extracting every email address from a `.txt` file and saving them to a
separate output file.

## Description
The script scans an input text file, finds all email addresses using a
regular expression, removes duplicates, sorts them alphabetically, and
writes them to an output file — one email per line.

## Features
- Regex-based email detection
- Duplicate removal and alphabetical sorting
- Configurable input/output file paths (with sensible defaults)
- Includes a `sample_input.txt` for a quick demo

## Key Concepts Used
`os`, `re`, file handling

## How to Run
```bash
python email_extractor.py
```
Press Enter to use the defaults (`sample_input.txt` → `extracted_emails.txt`),
or provide your own file paths when prompted.

## Example
```
Found 5 unique email address(es):
  - dev-team@example.co.in
  - hr.codealpha@codealpha.tech
  - services.codealpha@gmail.com
  - services@codealpha.tech
  - support@example.com

Saved to 'extracted_emails.txt'.
```

## Author
Built as part of the CodeAlpha Python Programming Internship.
