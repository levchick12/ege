from string import printable as alph

for x in alph[:15]:
    r1 = int(f'97968{x}13',15)
    r2 = int(f'7{x}213',15)
    r = r1 + r2
    if r % 14 == 0:
        print(r// 14)
