from string import printable as alph

for x in alph[:23]:
    r1 = int(f'761{x}035', 23)
    r2 = int(f'338{x}932', 23)
    r= r1+r2
    if r % 22 == 0:
        print(r//22)