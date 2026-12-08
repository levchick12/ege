from string import printable as alph
from itertools import *

ans = 0
for val in product(alph[:7], repeat = 7):
    val = ''.join(val)
    if val[0] != '0':
        for i in alph[0:7:2]:
            val =val.replace(i, '*')
        if val.count('*') == 2:
            ans += 1
print(ans)