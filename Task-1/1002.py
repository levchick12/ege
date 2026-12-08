from itertools import *

graph = 'АБ БГ ГЕ ЕЗ ДЗ ВД АВ ГД БВ'.split()
matrix = '67 567 456 35 234 123 12'.split()

print(*range(1,9))
for line in permutations('АБВГДЕЗ'):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graph):
        print(*line)