# 1. set your totals to 0
total = 0 
count = 0 
biggest_one = 0
# 2. ask again until done
while True:
    amount = input("Enter amount if you done type done : ")
    if amount == "done":
        break
    
# 3. total, count, biggest
    amount = int(amount)
    count += 1
    total += amount
    if amount > biggest_one : 
        biggest_one = amount
    
print("The total amount is : " , total , " , count is : " , count , " , biggest one is : " , biggest_one )