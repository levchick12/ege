from re import finditer

with open(r'../files/24_17685.txt') as file:
    data = file.readline()
num = r'([1-9]\d*|0)'
pattern = rf'({num}[+*])+{num}'

matches = [match.group() for match in finditer(pattern, data)]
