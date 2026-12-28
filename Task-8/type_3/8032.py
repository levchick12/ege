from itertools import *
from string import printable as alph

ans = 0
for val in product(alph[:12], repeat=5):
    val = ''.join(val)
    if  val[0] not in '0' and val.count('7') == 1:
        for i in alph[9:12]:
            val = val.replace(i,'*')
        if val.count('*') <= 3:
            ans += 1
print(ans)