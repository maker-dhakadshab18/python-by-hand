# 1. a list of dictionaries
expenses = [
    {"item" : "Mobile" , "amount" : 10000 , "category" : "Electronics"},
    {"item" : "Laptop" , "amount" : 20000 , "category" : "Electronics"},
    {"item" : "Car" , "amount" : 3000 , "category" : "Toy"},
    {"item" : "Avenger-IromMan" , "amount" : 150 , "category" : "Toy"}
]
# 2. an empty dict for totals
totals = {}
# 3. loop, then print totals
for expense in expenses :
    total = totals.get(expense["category"],0)
    totals[expense["category"]] = total + expense["amount"]
print(totals)

