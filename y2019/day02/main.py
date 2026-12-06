from utils import *
import re

def processInput(data):
  out = []

  for line in data:
    for n in line.split(','):
      out.append(int(n))

  return out

def executeProgram(data):
  d = data[:]
  ptr = 0
  while True:
    op = d[ptr]

    if op == 1:
      a, b, out = d[ptr+1:ptr+4]
      d[out] = d[a] + d[b]
      ptr += 4
    elif op == 2:
      a, b, out = d[ptr+1:ptr+4]
      d[out] = d[a] * d[b]
      ptr += 4
    elif op == 99:
      break
    else:
      print('Unknown op!')
      break
  return d

def main(raw, part, r = False, target = 0):
  data = processInput(raw)

  if part == 1:
    if r:
      data[1] = 12
      data[2] = 2
    for i in range(len(data) // 4):
      op, a, b, out = data[4*i:4*i+4]
      print(op, a, b, out)
      if op == 1:
        res = data[a] + data[b]
        data[out] = res
      elif op == 2:
        res = data[a] * data[b]
        data[out] = res
      elif op == 99:
        break
      else:
        print('Something went wrong, unknown opcode:', op)
        break

    print(data)
    return data[0]
  elif part == 2:
    for noun in range(0, 100):
      for verb in range(0, 100):
        data[1] = noun
        data[2] = verb

        try:
          res = executeProgram(data)[0]

          # if noun == 12 and verb == 2:
          #   print(res, '!!!')

          if res == target:
            return 100 * noun + verb
        except:
          print('Threw', noun, verb)
          continue
    return 9999999

if __name__ == '__main__':
  test('p1 s1', 3500, main(readFileName('s.txt'), 1))
  test('p1 real', 3790689, main(readFileName('r.txt'), 1, True))
  # test('p2 s1', 1202, main(readFileName('s.txt'), 2, False, 1202))
  test('p2 real', 0, main(readFileName('r.txt'), 2, True, 19690720))
