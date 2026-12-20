from itertools import *

graph = 'AH HC CB BF FD DA HE AE BE FG GD'.split()
matrix = '567 38 248 367 168 145 14 235'.split()

print(*range(1,9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)