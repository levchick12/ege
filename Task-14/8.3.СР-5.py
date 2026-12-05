from string import printable as alph
ans = []
for p in range(30, 37):
    for s in range(int(max('b0'),36) + 1 - 2, 35):
        r1 = int(f'r4', p-1)
        r2 = int(f'b0', s+2)
        r3 = int(f't3nk4', p)
        r = r1 + r2 + r3
        if r == 23593399:
            print(p*s)



