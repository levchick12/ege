from itertools import *

ans = 0
for val in set(permutations('росомаха', r = 6)):
    val = ''.join(val)
    for i in 'оа':
        val = val.replace(i, '*')
        for j in 'рсмх':
            val = val.replace(j, '!')
    if '**' not in val and '!!' not in val:
        ans +=1
print(ans)