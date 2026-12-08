from itertools import *

graph = 'АБ БВ ВЖ ГЖ ГД ДЕ БЕ БЖ ЕЖ ДЖ'.split()
matrix = '47 46 6 12567 467 2345 145'.split()

print(*range(1,10))
for line in permutations('АБВГДЕЖ'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)
