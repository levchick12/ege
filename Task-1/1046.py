from itertools import *

graph = 'af fe eb bd da bc ce ca'.split()
matrix = '36 456 145 236 23 124'.split()
print(*range(1,10))
for line in permutations('abcdef'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i,j in graph):
        print(*line)


