r = 5**2022 - 2 * 5**1010 + 25**850 + 2500
cnt = 0
while r:
    if r % 5 == 4: cnt += 1
    r //= 5
print(cnt)