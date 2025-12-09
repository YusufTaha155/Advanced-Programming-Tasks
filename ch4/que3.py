import re

def validate_phone(number):
  pattern = r'^(\+1-)?\d{3}-\d{3}-\d{4}$'
  return bool(re.match(pattern, number))

phones = ["+1-555-1234", "123-456-7890", "5551234"]
for p in phones:
  print(p, validate_phone(p))