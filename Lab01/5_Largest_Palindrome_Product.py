def is_palindrome(n):
    n = str(n)
    if n == n[::-1]:
        return True
    else:
        return False
    
try:
    lo, hi = map(int, input().split())
    if not 1 <= lo <= hi <= 999:
        raise ValueError
    
except:
    print("Invalid")

else:
    best = -1
    best_x = -1
    best_y = -1
    for x in range(lo, hi+1):
        for y in range(x, hi+1):
            result = x * y
            if is_palindrome(result) and result > best:
                best = result
                best_x = x
                best_y = y
    if best != -1:
        print(f"{best} = {best_x} x {best_y}")
    else:
        print("None")