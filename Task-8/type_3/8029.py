from string import printable as alph
from itertools import *
ans = 0
for val in product(alph[:15], repeat = 5):
    val = ''.join(val)

print(ans)