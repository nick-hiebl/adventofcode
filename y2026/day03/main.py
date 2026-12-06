from utils import *
import re

def processInput(data):
  out = []

  for line in data:
    out.append(line)

  return out

def count_squares(data):
  count = 0
  for r, row in enumerate(data):
    for c, col in enumerate(row):
      if col == '#':
        for j in range(1, min(len(row) - c, len(data) - r)):
          if data[r + j][c + j] == '#' and data[r + j][c] == '#' and data[r][c + j] == '#':
            count += 1

  return count

def count_diamonds(data):
  count = 0
  for r, row in enumerate(data):
    for c, col in enumerate(row):
      if data[r][c] == '#':
        for j in range(1, len(row)):
          for k in range(0, len(row)):
            if r - k < 0 or r + j - k < 0:
              continue
            try:
              if data[r + j][c + k] == '#' and data[r - k][c + j] == '#' and data[r + j - k][c + j + k] == '#':
                count += 1
                # print('Found', (r, c), (r + j, c + k), (r - k, c + j), (r + j - k, c + j + k))
            except:
              # if (r, c) == (0, 2):
              #   print((r, c), (r + j, c + k), (r - k, c + j), (r + j - k, c + j + k))
              pass

  return count

def main(raw, part, real):
  total = 0

  data = processInput(raw)

  if part == 1:
    return count_squares(data)
  elif part == 2:
    return count_diamonds(data)

if __name__ == '__main__':
  # test('p1 s1', 5, main(readFileName('s.txt'), 1, False))
  test('p1 real', 402, main(readFileName('r.txt'), 1, True))
  # test('p2 s1', 6, main(readFileName('s.txt'), 2, False))
  # test('p2 s2', 196, main(readFileName('s2.txt'), 2, False))
  test('p2 real', 10, main(readFileName('r.txt'), 2, True))
