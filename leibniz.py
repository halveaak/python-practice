def liebniz(n):
  total = 0
  for i in range(n):
    total = total + ((-1) ** i) / (2 * i + 1)
  return total * 4
