import re

def mask_card_number(text):
  return re.sub(r"\d(?=\d{4})", "*", text)
  
print(mask_card_number("Card: 1234-5678-9012-3456"))