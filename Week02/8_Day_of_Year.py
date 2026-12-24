def is_leap(year):
    if year % 4 == 0:
        if year % 100 == 0 and year % 400 != 0:
            return False
        else:
            return True
    else:
        return False
    
def day_of_year(day, month, year):
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    if is_leap(year):
        days[1] = 29
    
    total_day = 0
    for i in range(month-1):
        total_day = total_day + days[i]
        
    total_day += day
    return total_day