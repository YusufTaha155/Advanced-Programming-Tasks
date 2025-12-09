import re

def extract_dates(text):
  return re.findall(r"\d{4}-\d{2}-\d{2}", text)

print(extract_dates("The events are on 2023-05-12 and 2024-01-01."))