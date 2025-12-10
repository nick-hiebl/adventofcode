from utils import *
import re

def processInput(data):
  out = []

  for line in data:
    out.append(tuple(map(int, line.split(','))))

  return out

def dist333(a, b):
  return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2

def all_edges(items):
  edges = []
  for i, a in enumerate(items):
    for j, b in enumerate(items[i+1:]):
      edges.append((dist333(a, b), (i, i + 1 + j)))

  return [x for _, x in sorted(edges)]

def main(raw, part, joins):
  total = 0

  data = processInput(raw)

  next_group_id = 0
  edge_list = all_edges(data)
  print(len(edge_list))

  rainbow = [i for i in range(len(data))]

  def get_group(key):
    val = rainbow[key]
    if val == key:
      return key
    
    root = get_group(val)
    rainbow[key] = root
    return root

  def join(a, b):
    b_root = get_group(b)
    rainbow[b_root] = get_group(a)
    rainbow[b] = get_group(a)

  def connected(a, b):
    return get_group(a) == get_group(b)

  if part == 1:
    print(data)
    num_joins = 0
    for a,b in edge_list:
      if num_joins >= joins:
        break
      
      print('joining', data[a], data[b], a, b)
      join(a, b)
      num_joins += 1

      if not connected(a, b):
        print('uh oh')

      if num_joins >= joins:
        break

    group_sizes = {}
    for x in range(len(data)):
      v = get_group(x)
      group_sizes[v] = group_sizes.get(v, 0) + 1

    print(group_sizes)
    print(group_sizes.values())

    best = sorted(group_sizes.values(), reverse=True)
    print(best)
    x,y,z = best[:3]
    return x * y * z

  elif part == 2:
    print(data)

    for a,b in edge_list:
      print('joining', data[a], data[b], a, b)
      join(a, b)

      if not connected(a, b):
        print('uh oh')

      all_joined = True
      first = get_group(0)
      for x in range(1, len(data)):
        v = get_group(x)
        if v != first:
          all_joined = False
          break
      
      if all_joined:
        c1, c2 = data[a], data[b]

        return c1[0] * c2[0]

    best = sorted(group_sizes.values(), reverse=True)
    print(best)
    x,y,z = best[:3]
    return x * y * z

if __name__ == '__main__':
  test('p1 s1', 40, main(readFileName('s.txt'), 1, 10))
  test('p1 real', 79056, main(readFileName('r.txt'), 1, 1000))
  test('p2 s1', 25272, main(readFileName('s.txt'), 2, 10))
  test('p2 real', 0, main(readFileName('r.txt'), 2, 1000))
