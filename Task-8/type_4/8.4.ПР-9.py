from itertools import *

ans = 0
for val in set(permutations('ХОЧУ В ВУЗ')):
    val = ''.join(val)
    if val[0] not in 'У' and ' У' not in val:
        if val[0] not in ' ' and val[-1] not in ' ':
            if '  ' not in val:
                ans += 1
print(ans - 1)