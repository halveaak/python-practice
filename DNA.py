def analyzeDNA(dna):
  a = 0
  c = 0
  g = 0
  t = 0
  for letter in dna:
    if letter == "A":
      a = a + 1
    elif letter == "C":
      c = c + 1
    elif letter == "G":
      g = g + 1
    elif letter == "T":
      t = t + 1
  return [a, c, g, t]
