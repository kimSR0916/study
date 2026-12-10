n = int(input())
has_num = set(map(int, input().split()))
c = int(input())
compare = map(int, input().split())

for i in compare:
    if i in has_num:
        print(1, end = " ")
    else:
        print(0, end = " ")