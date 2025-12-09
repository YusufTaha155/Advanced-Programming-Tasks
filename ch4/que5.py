import re

def find_duplicate_words(text):
  return re.findall(r"\b(\w+)\s+\1\b", text)
  
print(find_duplicate_words("This is is a test test"))