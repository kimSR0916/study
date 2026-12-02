n = int(input())
meetings = []
count = 0
last_time = 0

for _ in range(n):
    start, end = map(int, input().split())
    meetings.append((end, start))
    
meetings.sort()

for end, start in meetings:
    if start >= last_time:
        count += 1
        last_time = end
        
print(count)