from itertools import *

graph = 'AG GD DB BC CH HF FA FG HE DE BE'.split()
matrix = '234 157 147 138 268 58 23 456'.split()

print(*range(1,9))
for line in permutations('ABCDEFGH'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
