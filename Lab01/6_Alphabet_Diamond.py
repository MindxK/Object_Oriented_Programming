try:
    In = input().strip()
    if len(In) != 1:
        raise ValueError
    if not ('a' <= In <= 'z' or 'A' <= In <= 'Z'):
        raise ValueError

except:
    print("Invalid")
    
else:
    In = In.upper()
    n = ord(In) - ord('A') + 1
    for i in range(0, (2*n)-1):
        outsite = abs(n - 1 - i)
        level = abs((n-1) - outsite)
        char = chr(ord('A') + level)
        if level == 0:
            print(" " * outsite + char)
        else:
            insite = (2 * level) - 1
            print(" " * outsite + char + " " * insite + char)