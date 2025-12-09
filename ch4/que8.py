import re

def extract_languages(text):
  pattern = r"Python|Java|C\+\+|Ruby"
  return re.findall(pattern, text)

print(extract_languages("I know Python, Java, and C++ but not Ruby."))