ans = ans1 = []
cnt = 0
for x in range(35):
    r1 = int(f'6{x}qr{x}', 35)
    r2 = int(f'{x}59sh', 35)
    r3 = int(f'ph{x}69yw', 35)
    r = r1 + r2 + r3
    for i in str(r):
        ans.append([str(r).count(i), i])
        n = int(max(ans))
        if r % n**2 == 0:
            print(r // n**2)

