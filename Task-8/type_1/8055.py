from itertools import *

alph = sorted('солнце')
ans = []

for res, val in enumerate(product(alph, repeat = 6), start = 1):
    val = ''.join(val)
    if res % 2 == 1 and (val[0] not in 'ц' and val[0] not in 'н') and val.count('ц') == 1 and val.count('н') == 1:
        ans.append([res, val])
print(max(ans))
print(int('100033',6))