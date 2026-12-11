from string import printable as alph

for x in alph[:29]:
    r1 = int(f'463{x}7921', 29)
    r2 = int(f'8241{x}153', 29)
    r = r1+r2
    if r % 28 == 0:
        print(r//28)