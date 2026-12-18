from itertools import *

alph = sorted('гранит')
ans = []
for res, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if res % 2 == 1 and val[0] not in 'аиг' and val.count('а') == 1:
        ans.append([res, val])
print(min(ans))
