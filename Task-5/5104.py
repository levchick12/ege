for n in range(1,10000):
    r = f'{n:b}'
    if n % 3 == 0:
        r = r + r[-3:]
    else:
        r = (r%3 )