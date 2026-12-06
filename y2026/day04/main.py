from utils import *
import re

def processInput(data):
  out = []

  for line in data:
    out.append(line)

  return out

def is_possible_with(s, n):
  power = [None] * n
  for i, v in enumerate(s):
    if v == '?':
      continue
    elif not power[i % n]:
      power[i % n] = v
    else:
      if power[i % n] == v:
        continue
      return False
  return True

def min_instructions(s):
  for i in range(1, len(s) + 1):
    if is_possible_with(s, i):
      return i

def main(raw, part, real):
  total = 0

  data = processInput(raw)

  if part == 1:
    for cmd in data:
      total += min_instructions(cmd)
    return total
  elif part == 2:
    mega_key = ''.join(data)

    return min_instructions(mega_key)

if __name__ == '__main__':
  test('p1 s1', 16, main(readFileName('s.txt'), 1, False))
  test('p1 real', 8027, main(readFileName('r.txt'), 1, True))
  test('p2 s1', 16, main(readFileName('s2.txt'), 2, False))
  test('p2 real', 1696, main(readFileName('r.txt'), 2, True))
