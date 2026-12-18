from itertools import *

alph = sorted('акцент')
ans = []

for res, val in enumerate(product(alph, repeat = 5), start = 1):
    val = ''.join(val)
    if res % 2 == 0 and val[0] not in 'аек' and val.count('ц') >= 2:
        ans.append([res, val])
print(min(ans))
