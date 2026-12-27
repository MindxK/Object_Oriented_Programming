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

def day_in_year(year):
    if is_leap(year):
        return 366
    else:
        return 365
    
def date_diff(date1, date2):
    First_Date = list(map(int, date1.split("-")))
    Second_Date = list(map(int, date2.split("-")))
    
    Total_First = day_of_year(First_Date[0], First_Date[1], First_Date[2])
    Total_Second = day_of_year(Second_Date[0], Second_Date[1], Second_Date[2])
    
    for i in range(First_Date[2], Second_Date[2]):
        Total_Second += day_in_year(i)
    
    return Total_Second - Total_First + 1

    