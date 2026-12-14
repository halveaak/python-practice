def calculateAverage(numbers):
  total = 0
  count = 0
  for num in numbers:
    total = total + num
    count = count + 1
  average = total / count
  return average
