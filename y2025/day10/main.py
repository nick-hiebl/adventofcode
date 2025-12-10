from utils import *
import re
from collections import deque
from pulp import *

def processInput(data):
  out = []

  for line in data:
    target = tuple()
    buttons = []
    joltage = tuple()

    for block in line.split(' '):
      if block.startswith('['):
        target = tuple(1 if a == '#' else 0 for a in block[1:-1])
      elif block.startswith('('):
        buttons.append(tuple(map(int, block[1:-1].split(','))))
      elif block.startswith('{'):
        joltage = tuple(map(int, block[1:-1].split(',')))

    out.append((target, tuple(buttons), joltage))

  return out

def apply_button(state, button):
  return tuple(1 - x if i in button else x for i,x in enumerate(state))

def min_presses_to_solve(target, start, buttons):
  seen = set()
  queue = deque()
  queue.append((0, start))

  while len(queue):
    steps_to, current = queue.popleft()

    if current in seen:
      continue

    seen.add(current)

    if current == target:
      return steps_to
    
    for b in buttons:
      next_state = apply_button(current, b)
      queue.append((steps_to + 1, next_state))

def min_presses_for_joltage(target, buttons):
  varbs = list(LpVariable('x' + str(i), 0, 100000, cat='Integer') for i in range(len(buttons)))

  prob = LpProblem('myThing', LpMinimize)

  for i, v in enumerate(target):
    prob += sum(symbol for b, symbol in zip(buttons, varbs) if i in b) == v

  prob += lpSum(varbs)

  prob.solve(PULP_CBC_CMD())
  # print(LpStatus[status])

  rest = value(lpSum(varbs))
  print('TESTME', rest)
  return rest

def main(raw, part):
  total = 0

  data = processInput(raw)

  if part == 1:
    for cmd in data:
      target, buttons, joltages = cmd

      total += min_presses_to_solve(target, tuple(0 for _ in target), buttons)
    return total
  elif part == 2:
    for i,cmd in enumerate(data):
      target, buttons, joltages = cmd

      total += min_presses_for_joltage(joltages, buttons)
      print('solved', i, '/', len(data))
    return total

if __name__ == '__main__':
  test('p1 s1', 7, main(readFileName('s.txt'), 1))
  test('p1 real', 0, main(readFileName('r.txt'), 1))
  test('p2 s1', 33, main(readFileName('s.txt'), 2))
  test('p2 real', 0, main(readFileName('r.txt'), 2))
