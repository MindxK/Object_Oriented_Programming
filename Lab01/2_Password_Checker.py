pw = input()

# ข้อความของกฎแต่ละข้อ เรียงตามลำดับที่ต้องตรวจ
MESSAGES = [
    'too short',
    'missing uppercase',
    'missing lowercase',
    'missing digit',
    'missing special character',
    'contains space',
    '',
    'has 3 repeated characters',
]

Count_Upper = 0
Count_Lower = 0
Count_Digit = 0
Count_Special = 0
Count_Space = 0
Pass_Count = 7
msg = []

for ch in pw:
    if ch.isupper():
        Count_Upper += 1
    elif ch.islower():
        Count_Lower += 1
    elif ch.isdigit():
        Count_Digit += 1
    elif ch.isspace():
        Count_Space += 1
    else:
        Count_Special += 1

if len(pw) < 8:
    Pass_Count -= 1
    msg.append(0)
    
if Count_Upper == 0:
    Pass_Count -= 1
    msg.append(1)
    
if Count_Lower == 0:
    Pass_Count -= 1
    msg.append(2)
    
if Count_Digit == 0:
    Pass_Count -= 1
    msg.append(3)
    
if Count_Special == 0:
    Pass_Count -= 1
    msg.append(4)
    
if Count_Space != 0:
    Pass_Count -= 1
    msg.append(5)
    
for i in range(len(pw) - 2):
    if pw[i] == pw[i+1] == pw[i+2]:
        Pass_Count -= 1
        msg.append(6)
        break
    

print(f"Upper: {Count_Upper}, Lower: {Count_Lower}, Digit: {Count_Digit}, Special: {Count_Special}")

print("Strength: ", end="")
if Pass_Count == 7:
    print("Strong")
elif Pass_Count >= 5:
    print("Medium")
elif Pass_Count <= 4:
    print("Weak")

for i in msg:
    print(f"- {MESSAGES[i]}")