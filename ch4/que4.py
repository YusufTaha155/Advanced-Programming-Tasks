import re
from collections import Counter

def word_frequency(text):
  words = re.findall(r"\w+", text)
  return Counter(words)

text = "Python, Python! AI is great; Python AI."
print(word_frequency(text))