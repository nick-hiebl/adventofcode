from utils import *
import re

def processInput(data):
  out = []

  for line in data:
    out.append(line)

  return out

def get_weight(n):
  return n//3 - 2

def rec_weight(n):
  fuel = n // 3 - 2
  if fuel <= 0:
    return 0
  else:
    return fuel + rec_weight(fuel)

def main(raw, part):
  total = 0

  data = processInput(raw)

  if part == 1:
    for cmd in data:
      total += get_weight(int(cmd))
    return total
  elif part == 2:
    for cmd in data:
      total += rec_weight(int(cmd))
    return total

if __name__ == '__main__':
  test('p1 s1', 33583, main(readFileName('s.txt'), 1))
  test('p1 real', 3538016, main(readFileName('r.txt'), 1))
  test('p2 s1', 50346, main(readFileName('s.txt'), 2))
  test('p2 real', 5304147, main(readFileName('r.txt'), 2))
