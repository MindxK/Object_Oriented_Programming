t_in, t_out = input().split()

In = t_in.split(":")
Out = t_out.split(":")

if len(In) > 2:
    print("Invalid")
elif len(Out) > 2:
    print("Invalid")
else:
    Hour_In = int(In[0])
    Minute_In = int(In[1])
    Hour_Out = int(Out[0])
    Minute_Out = int(Out[1])


    T_In = (Hour_In * 60) + Minute_In
    T_Out = (Hour_Out * 60) + Minute_Out
    T = T_Out - T_In
    H = T // 60
    M = T % 60

    if M > 0:
        Bill_H = H + 1
    else:
        Bill_H = H
        
    Fee = 0

    T_Open = 7 * 60
    T_Close = 23 * 60

    if not (0 <= Hour_In <= 23 and 0 <= Hour_Out <= 23 and 0 <= Minute_In <= 59 and 0 <= Minute_Out <= 59):
        print("Invalid")
    elif not (T_Open <= T_In <= T_Close and T_Open <= T_Out <= T_Close):
        print("Invalid")
    elif not (T_Out >= T_In):
        print("Invalid")
    else:
        if T <= 15:
            Fee = 0
        elif T > 15 and Bill_H <= 3:
            Fee = Bill_H * 10
        elif 4 <= Bill_H <= 6:
            Fee = 30 + ((Bill_H-3) * 20)
        elif Bill_H > 6:
            Fee = 200

        print(f"Duration: {H} hr {M} min")
        print(f"Fee: {Fee} Baht")