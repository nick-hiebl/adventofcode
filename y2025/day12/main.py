from utils import *
import re

def processInput(data):
  shapes = {}
  currentBlockId = '0'
  currentBlock = []
  regions = []

  for line in data:
    if 'x' in line:
      dmn,seq = line.split(': ')
      w,h = map(int, dmn.split('x'))
      seq = tuple(map(int, seq.split(' ')))

      regions.append(((w,h), seq))
    elif ':' in line:
      currentBlockId = int(line[:-1])
      currentBlock = []
    elif line:
      currentBlock.append(line)
    else:
      shapes[currentBlockId] = currentBlock

  return shapes, regions

def canPlaceShape(grid, shape, r, c):
  for r_, row in enumerate(shape):
    for c_, cell in enumerate(row):
      if cell != '#':
        continue
      if grid[r+r_][c+c_] == True:
        return False
  return True

def placeShape(grid, shape, r, c):
  for r_, row in enumerate(shape):
    for c_, cell in enumerate(row):
      if cell != '#':
        continue
      grid[r+r_][c+c_] = True

def clearShape(grid, shape, r, c):
  for r_, row in enumerate(shape):
    for c_, cell in enumerate(row):
      if cell != '#':
        continue
      grid[r+r_][c+c_] = False

def first_needed(needed):
  for i, v in enumerate(needed):
    if v > 0:
      return i
  return -1

def rotate_shape(shape):
  return [''.join(shape[j][len(shape[0]) - i - 1] for j in range(len(shape))) for i in range(len(shape[0]))]

def showGrid(grid):
  printGrid(grid, lambda v: '#' if v else '.')

def fill_spaces_smaller_than(grid, cutoff):
  fillers = set()
  visited = set()
  graph = grid_to_graph(grid, lambda rc1, rc2: grid[rc2[0]][rc2[1]] == False, allowDiag=False)

  for r,row in enumerate(grid):
    for c, col in enumerate(row):
      if col == False and (r,c) not in visited:
        seen, _ = flood_fill(graph, (r, c))
        if len(seen) < cutoff:
          for v in seen:
            fillers.add(v)
        for v in seen:
          visited.add(v)
  
  return fillers

def getRequiredArea(needed, shape_map):
  reqArea = 0
  for i, times in enumerate(needed):
    shapeArea = ''.join(shape_map[i]).count('#')
    reqArea += shapeArea * times

  return reqArea

def placeAllShapes(grid, needed, shape_map):
  if sum(needed) == 0:
    return True

  fillers = fill_spaces_smaller_than(grid, 5)

  if fillers:
    # print('Got some fillers!')
    # showGrid(grid)
    
    for r,c in fillers:
      grid[r][c] = True

    # print('after')
    # showGrid(grid)

  available = sum(sum(1 if cell == False else 0 for cell in row) for row in grid)
  reqArea = getRequiredArea(needed, shape_map)

  if available < reqArea:
    # print('aborting bc', available)
    # print([sum(1 if cell == False else 0 for cell in row) for row in grid])
    # showGrid(grid)
    if fillers:
      for r,c in fillers:
        grid[r][c] = False

    return False

  shape_id = first_needed(needed)
  shape = shape_map[shape_id]

  after_this = tuple(n if i != shape_id else n - 1 for i,n in enumerate(needed))

  for r in range(0, len(grid) - len(shape) + 1):
    for c in range(0, len(grid[r]) - len(shape[0]) + 1):
      orientation = shape
      for _ in range(4):
        if canPlaceShape(grid, orientation, r, c):
          # print('And placed!')
          placeShape(grid, orientation, r, c)
          # showGrid(grid)
          if placeAllShapes(grid, after_this, shape_map):
            return True
          clearShape(grid, orientation, r, c)
        # else:
          # print('no fit', r, c)
          # print('\n'.join(orientation))
          # input()

        orientation = rotate_shape(orientation)
  # print('Cant do anything')

  if fillers:
    for r,c in fillers:
      grid[r][c] = False

  return False

def main(raw, part):
  total = 0

  shapes, regions = processInput(raw)

  if part == 1:
    iii = 0
    for dmn, needed in regions:
      area = dmn[0] * dmn[1]
      reqArea = 0
      for i, times in enumerate(needed):
        shapeArea = ''.join(shapes[i]).count('#')
        reqArea += shapeArea * times

      horiBlocks = dmn[0] // 3
      vertBlocks = dmn[1] // 3
      
      if reqArea > area:
        print('impossible', reqArea, area)
      elif horiBlocks * vertBlocks >= sum(needed):
        print('it just fits')
        total += 1
      elif reqArea <= min(dmn):
        print('definitely possible')
        total += 1
      else:
        print('uncertain', reqArea, area, sum(needed))
        grid = [[False for i in range(dmn[0])] for j in range(dmn[1])]
        if placeAllShapes(grid, needed, shapes):
          total += 1
        # input()
      print('solved', iii, '/', len(regions))
      iii += 1
    return total
  elif part == 2:
    for cmd in data:
      pass
    return total

if __name__ == '__main__':
  test('p1 s1', 2, main(readFileName('s.txt'), 1))
  test('p1 real', 0, main(readFileName('r.txt'), 1))
  # test('p2 s1', 0, main(readFileName('s.txt'), 2))
  # test('p2 real', 0, main(readFileName('r.txt'), 2))
