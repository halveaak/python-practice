def pyramid(blocks):
  total = 0
  for blocks in range(1, blocks + 1):
    total = total + (blocks ** 2)
  return total
