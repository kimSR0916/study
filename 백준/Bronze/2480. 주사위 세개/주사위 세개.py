n1, n2, n3 = map(int, input().split())

numbers=[]
numbers.append(n1)
numbers.append(n2)
numbers.append(n3)

len_n = len(numbers)
same = 0
result = 0

for i in range(len_n - 1):
    for j in range(i + 1 , len_n):
        if numbers[i] == numbers[j]:
            same += 1
            
            
if same == 3:
    result += 10000
    result += numbers[0]*1000
elif same == 1:
    result += 1000
    if numbers[0] == numbers[1] or numbers[0] == numbers[2]:
        result += numbers[0] * 100
    else:
        result += numbers[1] * 100
else:
    result += max(numbers) * 100
    

print(result)
            
    
