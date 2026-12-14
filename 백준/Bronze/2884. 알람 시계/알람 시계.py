h, m = map(int, input().split())
tmp = m - 45

if tmp < 0:
    if h == 0:
        h = 23
    else:
        h -= 1
    m = 60 + tmp
else:
    m = tmp

print(h ,m)