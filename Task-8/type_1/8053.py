from itertools import *

alph = sorted('ПЛАНЕР')
ans = []

for res, val in enumerate(product(alph, repeat = 6), start = 1):
    val = ''.join(val)
    if res % 2 == 1  and 'П' not in val and 'Р' not in val and \
        val.count('А') == 2 and val.count('Н') == 1:
        ans.append([res, val])
print(max(ans))
