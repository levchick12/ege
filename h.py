for i in range(1,40):
    r = f'{i:b}'
    r1 = r[-4:]
    if r1 == "1011":
        print(r, i)
