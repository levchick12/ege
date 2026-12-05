from itertools import *

alph = sorted('январь')
ans = []

for res, val in enumerate(product(alph, repeat = 5), start = 1):
    val =''.join(val)
    if val[0] != 'я' and val.count('ь') <= 1 and val[2] != 'я' and val[4] != 'я':
        ans.append([res, val])
print(max(ans))