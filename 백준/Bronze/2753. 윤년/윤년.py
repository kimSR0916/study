leap_year = 0
year = int(input())

if year % 400 == 0:
    leap_year = 1
else:
    if year % 100 != 0:
        if year % 4 == 0:
            leap_year = 1
            
print(leap_year)