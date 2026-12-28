from itertools import combinations

def f(x):
    b = 22 <= x <= 40
    c = 32 <= x <= 50
    a = a1 <= x <= a2
    return (not a) <= (b == c)

line_a = [22, 32, 40, 50]
line_x = [22.1, 32.1, 40.1]

ans = []
for a1, a2 in combinations(line_a, 2):
    if all(f(x) for x in line_x):
        ans.append(a2-a1)
print(min(ans))