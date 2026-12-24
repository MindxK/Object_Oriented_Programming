try:
    n = int(input())
    if not (0 <= n <= 9999):
        raise ValueError
    if n % 1111 == 0:
        raise ValueError
    
except(ValueError):
    print("Invalid")

else:
    Count_Steps = 0
    while True:
        n = str(n).zfill(4)
        big = "".join(sorted(n, reverse=True))
        small = "".join(sorted(n))
        n = int(big) - int(small)
        print(f"{big} - {small} = {str(n).zfill(4)}")
        Count_Steps += 1
        if n == 6174:
            break
    print(f"Steps: {Count_Steps}")