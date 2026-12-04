from itertools import *

ans = 0
for val in set(permutations('запись')):
    val = ''.join(val)
    if val[0] not in 'ь':
        for i in 'аи':
            val = val.replace(i, '*')
        if '*ь' not in val:
            ans+=1
print(ans)
