from itertools import *

ans = 0
for val in set(permutations('АМФИБРАХИЙ')):
    val = ''.join(val)
    if val[5] == 'Б' and val[6] == 'Р':
        ans += 1
print(ans)