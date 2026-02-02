#!/usr/bin/env python3

import re
import json
from pathlib import Path

#Read raw text from file
BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "sample_input.txt"
OUTPUT_FILE = BASE_DIR / "output.json"

if not INPUT_FILE.exists():
    print(f"Error: {INPUT_FILE} not found!")
    exit(1)

#to check if file exists before opening to avoid errors
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    raw_text = file.read()


#Coding the regex patterns
email_pattern = re.compile(
    r'\b[a-z][a-zA-Z0-9.-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'
)

phone_pattern = re.compile(
    r'(?:\+?\(?\d{1,4}\)?[\d\s-]{7,15})'
)

url_pattern = re.compile(
    r'\bhttps:\/\/[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:\/\S*)?\b'
)

time_pattern = re.compile(
    r'\b(?:[01]?\d|2[0-3]):[0-5]\d(?:\s?[AaPp][Mm])?\b'
)

#To extract the data in a list form
extracted_data = {
    "emails": list(set(email_pattern.findall(raw_text))),
    "phone_numbers": list(set(phone_pattern.findall(raw_text))),
    "urls": list(set(url_pattern.findall(raw_text))),
    "times": list(set(time_pattern.findall(raw_text))),
}

print(json.dumps(extracted_data, indent=4))

with open(OUTPUT_FILE, "w", encoding="utf-8") as json_file:
    json.dump(extracted_data, json_file, indent=4)
