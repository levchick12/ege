from itertools import *

graph = 'аб бд дк ке ев ва бв дг ге гк'.split()
matrix = '457 346 24 123 167 257 156'.split()

print(*range(1,10))
for line in permutations('авбгдек'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i,j in graph):
        print(*line)

