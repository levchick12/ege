from string import printable as alph
from itertools import *

ans = 0
for val in product(alph[:7], repeat = 6):
    val = ''.join(val)
    if val.count('6') == 1 and val[0:6:2] in alph[0:7:2] and val[1:6:2] in alph[1:7:2]:
        ans += 1
print(ans)