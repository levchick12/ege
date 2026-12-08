from itertools import *

ans = []
alph = sorted('цветок')

for res, val in enumerate(product(alph, repeat = 6), start =1):
    val = ''.join(val)
    if res % 2 == 1 and val.count('в') + val.count('е') + val.count('к') == 0 and \
            val.count('т') == 2 and val.count('ц') == 1:
                ans.append([res,val])
print(len(ans))

