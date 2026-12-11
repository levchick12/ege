from itertools import *

graph = 'AD DH HB BC CA CG AG GE FE HF'.split()
matrix = '368 34 126 27 67 135 458 17'.split()

print(*range(1,10))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)