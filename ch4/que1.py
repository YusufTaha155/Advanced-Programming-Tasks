import re

def validate_email(email):
  pattern = r'^[A-Za-z0-9._]+@[A-Za-z0-9.-]+\.(com|org|edu)$'
  return bool(re.match(pattern, email))

emails = ["user@example.com", "bad-email", "test@domain.org"]
for e in emails:
  print(e, validate_email(e))