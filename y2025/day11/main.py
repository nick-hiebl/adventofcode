from utils import *
import re
from functools import cache

def processInput(data):
  graph = {}

  for line in data:
    start, ends = line.split(': ')
    graph[start] = list(ends.split(' '))

  return graph

GRAPH = {}

# @cache
def findAllPaths(graph, start, end):
  if start == end:
    return 1

  total = 0
  if start in graph:
    for ne in graph[start]:
      total += findAllPaths(graph, ne, end)

  return total

@cache
def findAllPaths2(start, end, seenDac, seenFft):
  if start == end and seenDac and seenFft:
    return 1

  seenDac = seenDac or start == 'dac'
  seenFft = seenFft or start == 'fft'

  total = 0
  if start in GRAPH:
    for ne in GRAPH[start]:
      total += findAllPaths2(ne, end, seenDac, seenFft)
      # for path in findAllPaths2(graph, ne, end):
      #   yield [start] + path
      # total += findAllPaths2(graph, ne, end, vDac, vFft)
  return total
  # return total


def main(raw, part):
  total = 0

  graph = processInput(raw)

  if part == 1:
    return findAllPaths(graph, 'you', 'out')
    # for cmd in data:
    #   pass
    return total
  elif part == 2:
    global GRAPH
    GRAPH = graph
    return findAllPaths2('svr', 'out', False, False)
      # print(path)
      # if 'dac' in path and 'fft' in path:
      #   total += 1
    # return findAllPaths2(graph, 'svr', 'out', False, False)
    # for cmd in data:
    #   pass
    return total

if __name__ == '__main__':
  test('p1 s1', 5, main(readFileName('s.txt'), 1))
  test('p1 real', 613, main(readFileName('r.txt'), 1))
  # test('p2 s1', 2, main(readFileName('s2.txt'), 2))
  test('p2 real', 0, main(readFileName('r.txt'), 2))
