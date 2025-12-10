from utils import *
import re
import itertools

def processInput(data):
  out = []

  for line in data:
    out.append(tuple(map(int, line.split(','))))

  return out

def area(a, b):
  h = abs(a[0] - b[0]) + 1
  w = abs(a[1] - b[1]) + 1
  return h * w

def overlap(a, b):
  if min(a) <= max(b) and min(b) <= max(a):
    return True
  return False

def xs(a,b):
  return (a[0], b[0])

def ys(a,b):
  return (a[1], b[1])

def main(raw, part):
  best = 0

  data = processInput(raw)

  if part == 1:
    for a,b in itertools.combinations(data, r=2):
      best = max(best, area(a, b))
    return best
  elif part == 2:
    for a,b in itertools.combinations(data, r=2):
      any_inside = False
      A = area(a, b)
      # print('Considering area:', a, b, A)
      # if A != 50:
      #   continue
      for c,d in zip(data, data[1:] + [data[0]]):
        # if A == 50:
        #   print('. Considering', a, b, 'with edge', c, d)
        if c[0] == d[0]:
          x_inside = min(a[0], b[0]) < c[0] < max(a[0], b[0])
          y_overlap = overlap(ys(a, b), ys(c, d))
          # print(' ----- Considering X equality', x_inside, y_overlap)
          if x_inside and y_overlap:
            # print('.   break X inside')
            any_inside = True
            break
        elif c[1] == d[1]:
          # print(' ----- Considering Y equality')
          if min(a[1], b[1]) < c[1] < max(a[1], b[1]) and overlap(xs(a, b), xs(c, d)):
            # print('.   break Y inside')
            any_inside = True
            break
        
        # if overlap(xs(a,b), xs(c,d)) and overlap(ys(a,b), ys(c,d)):
        #   any_inside = True
        #   break
      
      if any_inside:
        continue
      best = max(best, area(a, b))
    return best

if __name__ == '__main__':
  test('p1 s1', 50, main(readFileName('s.txt'), 1))
  test('p1 real', 4754955192, main(readFileName('r.txt'), 1))
  test('p2 s1', 24, main(readFileName('s.txt'), 2))
  test('p2 real', 0, main(readFileName('r.txt'), 2))
