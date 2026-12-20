try:
    parts = input().split()
    if len(parts) != 2:
        if not (parts[0].isascii() and parts[0].isdigit() and parts[1].isascii() and parts[1].isdigit()):
            raise ValueError
    a = int(parts[0])
    b = int(parts[1])
    if not (1 <= a <= 100000 and 1 <= b <= 100000):
        raise ValueError
    
except (ValueError):
    print("Invalid")
    print("Total: 0")

else:
    a, b = min(a, b), max(a, b)

    result = []
    for i in range(a, b + 1):
        if (i % 7 == 0 or "7" in str(i)) and i % 5 != 0:
            result.append(str(i))

    if result:
        print(",".join(result))
    else:
        print("None")

    print(f"Total: {len(result)}")