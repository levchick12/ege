from itertools import *

ans = ans1 = 0
for val in set(permutations('ворота')):
    val = ''.join(val)
    if 'ао' not in val and 'оа' not in val and 'оо' not in val:
        ans += 1
    for i in 'оа':
        val =val.replace(i, '*')
    if '**' not in val:
        ans1 += 1
print(ans,ans1)