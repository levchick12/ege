ans = []
for x in range(1, 2401):
    r = 7*9**210 + 6*9**110 - x
    cnt = 0
    while r:
        if r % 11 == 0: cnt += 1
        r //= 11
    if cnt == 60:
        ans.append(cnt)
    print(max(ans))