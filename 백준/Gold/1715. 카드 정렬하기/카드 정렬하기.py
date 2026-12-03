import heapq

num = int(input())
cards = []
result = 0
total = 0

for _ in range(num):
    value = int(input())
    heapq.heappush(cards, value)

for i in range(len(cards)):
    if i == 0:
        total = 0
    else:
        n1 = heapq.heappop(cards)
        n2 = heapq.heappop(cards)
        result = n1 + n2
        total += result
        heapq.heappush(cards, result)
    
print(total)