from utils import *
import re
from functools import cache

def processInput(data):
  out = []

  for line in data:
    out.append(line)

  return out

@cache
def get_timelines(data, x, y):
  if y >= len(data):
    return 1
  
  if data[y][x] == '^':
    return get_timelines(data, x - 1, y + 1) + get_timelines(data, x + 1, y + 1)
  
  return get_timelines(data, x, y + 1)

def main(raw, part):
  total = 0

  # data = processInput(raw)

  if part == 1:
    beams = [raw[0].index('S')]
    print(beams)
    for row in raw:
      next_beams = set()

      for v in beams:
        if row[v] == '^':
          total += 1
          next_beams.add(v - 1)
          next_beams.add(v + 1)
        else:
          next_beams.add(v)

      beams = list(next_beams)
    return total
  elif part == 2:
    data = tuple(raw)
    start = raw[0].index('S')

    return get_timelines(data, start, 0)

if __name__ == '__main__':
  test('p1 s1', 21, main(readFileName('s.txt'), 1))
  test('p1 real', 1560, main(readFileName('r.txt'), 1))
  test('p2 s1', 40, main(readFileName('s.txt'), 2))
  test('p2 real', 0, main(readFileName('r.txt'), 2))
