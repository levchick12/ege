from string import printable as alph
from itertools import *

ans = 0
for val in product(alph[:14], repeat = 5):
    val = ''.join(val)
    if val.count('9') == 1 and val[0] != '0':
        for i in alph[11:14]:
            val = val.replace(i, '*')
        if val.count('*') <= 3:
            ans += 1
print(ans)