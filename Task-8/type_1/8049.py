from itertools import *

alph = sorted('символ')
ans = []

for res, val in enumerate(product(alph, repeat =5), start =1 ):
    val = ''.join(val)
    if res % 2 == 1 and val[0] not in 'ос' and val.count('в') == 1 and val.count('с') <= 1:
        ans.append([res,val])
print(max(ans))
