from string import printable as alph
from itertools import *

ans = 0
for val in product(alph[:9], repeat = 5):
    val = ''.join(val)
    if val[0] != '0' and val.count('5') == 1:
        if all(i + i not in val for i in alph[:9]):
            ans += 1
print(ans)