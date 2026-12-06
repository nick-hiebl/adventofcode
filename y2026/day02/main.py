from utils import *
import re

def processInput(data):
  return list(data[0])

NAMES = list('roygbv')

def get_distance(data):
  pos = 0
  for cmd in data:
    pos += 1
    current = NAMES[pos % len(NAMES)]
    while current != cmd:
      pos += 1
      current = NAMES[pos % len(NAMES)]

  return pos

PREF = {
  'r': list('rvbgyo'),
  'o': list('orvbgy'),
  'y': list('yorvbg'),
  'g': list('gyorvb'),
  'b': list('bgyorv'),
  'v': list('vbgyor'),
}

def make_longest(data):
  counts = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
  for cmd in data:
    counts[cmd] += 1

  pos = 0
  print(counts)
  while any(v > 0 for v in counts.values()):
    current = NAMES[pos % len(NAMES)]
    target = None
    for av in PREF[current]:
      print('AT', pos, current, 'CONSIDERING', av)
      if counts[av] > 0:
        target = av
        break
      continue
    if not target:
      return pos
    else:
      print('chose', target)
      counts[target] -= 1
    pos += 1
    current = NAMES[pos % len(NAMES)]
    while current != target:
      pos += 1
      current = NAMES[pos % len(NAMES)]
    print(target, pos)

  return pos

def main(raw, part, real):
  total = 0

  data = processInput(raw)

  if part == 1:
    return get_distance(data)
  elif part == 2:
    return make_longest(data)

if __name__ == '__main__':
  # test('p1 s1', 35, main(readFileName('s.txt'), 1, False))
  test('p1 real', 3798, main(readFileName('r.txt'), 1, True))
  test('p2 s1', 32, main(readFileName('s.txt'), 2, False))
  test('p2 real', 999, main(readFileName('r.txt'), 2, True))
