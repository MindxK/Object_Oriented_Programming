def delete_minus(x):
    try:
        list1 = [[num for num in sub if num >= 0] for sub in x]
        list2 = [sub for sub in list1 if sub != []]
        return list2
    except TypeError:
        return "Invalid"