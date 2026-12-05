from itertools import *

alph = sorted('апрель')
ans = []
for res, val in enumerate(product(alph, repeat = 6), start =1 ):
    val = ''.join(val)
    if res % 2 == 1 and val[0] not in 'ал' and val.count('п') >= 2:
        ans.append([res, val])
print(min(ans))
