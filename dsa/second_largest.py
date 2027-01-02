def second_largest(nums):
    largest= None
    second_largest = None
    for num in nums:
        if largest is None or num > largest:
            second_largest = largest
            largest = num
    for num in nums:
        if num != largest and (second_largest is None or second_largest < num):
            second_largest = num
    return second_largest      

print(second_largest([10, 40, 20]))
print(second_largest([5, 5]))
