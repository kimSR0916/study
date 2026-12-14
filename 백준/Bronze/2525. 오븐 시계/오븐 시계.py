h, m = map(int, input().split())
end = int(input())

m += end

if m >= 60:
    end = m // 60
    m = m % 60
    h += end
    if h >= 24:
        h -= 24

print(h ,m)
    
