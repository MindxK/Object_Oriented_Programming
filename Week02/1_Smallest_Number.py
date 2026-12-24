def min_number(text):
    try:
        nums = text.split()
        if not 1 <= len(nums) <= 10:
            raise ValueError
        for num in nums:
            if not (len(num) == 1 and "0" <= num <= "9"):
                raise ValueError
    except (ValueError, AttributeError):
        return "Invalid"
    else:
        nums.sort()
        for i in range(len(nums)):
            if nums[i] != "0":
                nums[0], nums[i] = nums[i], nums[0]
                break
        return int("".join(nums))
