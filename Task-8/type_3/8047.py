from itertools import *
from string import printable as alph

ans = 0
for val in product(alph[:7], repeat=5):
    val = ''.join(val)
    if val.count('0') == 1 and val.count('1') <= 1: ans += 1
print(ans)
