def vowelCount(word):
  lowercase = word.lower()
  total = 0
  for letter in lowercase:
    if letter == "a":
      total = total + 1
    elif letter == "e":
      total = total +1
    elif letter == "i":
      total = total + 1
    elif letter == "o":
      total = total + 1
    elif letter == "u":
      total = total + 1
  return total
  