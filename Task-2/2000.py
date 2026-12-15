print('x y z w')
for x in 0,1:
    for y in 0,1:
        for z in 0,1:
            for w in 0,1:
                f =  (x or y) and not(y == z) and not w
                if f == 1:
                    print(x,y,z,w)

#############################################

from itertools import product, permutations

def f(x, y, z, w):
    return (x or y ) and not (y == z) and not w

for x1, x2, x3, x4 in product([0, 1], repeat = 4):
    table = [(1, x1, 1, x3),
             (0, 1, x2, 0),
             (x4, 1, 1, 0)]
    if len(set(table)) == len(table):
        for p in permutations('xyzw'):
            if [f(**dict(zip(p, t))) for t in table] == [1, 1, 1]:
                print(*p, sep = '')


