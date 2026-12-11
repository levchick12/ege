from itertools import *

graph = 'DF FH HB BA AE EC CD EG CG FG HA'.split()
matrix = '567 348 278 27 168 15 134 235'.split()

print(*range(1,10))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)