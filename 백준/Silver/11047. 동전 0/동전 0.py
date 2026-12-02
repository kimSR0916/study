n, total = map(int, input().split())
price = []
count = 0

for i in range(n):
    tmp = int(input())
    price.append(tmp)
    
while total > 0:
    for i in range(n - 1, -1, -1):
        if total >= price[i]:
            count += total // price[i]
            total = total % price[i]
            break
    
print(count)
