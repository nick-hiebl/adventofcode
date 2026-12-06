from utils import *
import re

def processInput(data):
  out = []

  for line in data:
    out.append(int(line))

  return out

def main(raw, part):
  total = 0

  data = processInput(raw)

  count = dict()

  if part == 1:
    for num in data:
      if num in count:
        count[num] += 1
      else:
        count[num] = 1

    keys = [(k,count[k]) for k in count]
    keys.sort(key=lambda x: -x[1])
    a,b,c = [v for v,_ in keys[0:3]]
    return a * b * c
  elif part == 2:
    for num in data:
      if num in count:
        count[num] += 1
      else:
        count[num] = 1

    keys = [(k,count[k]) for k in count]
    keys.sort(key=lambda x: x[1])
    a,b,c = [v for v,_ in keys[0:3]]
    return a * b * c

if __name__ == '__main__':
  test('p1 s1', 186276, main(readFileName('s.txt'), 1))
  test('p1 real', 41573070, main(readFileName('r.txt'), 1))
  test('p2 s1', 193050, main(readFileName('s.txt'), 2))
  test('p2 real', 1, main(readFileName('r.txt'), 2))
