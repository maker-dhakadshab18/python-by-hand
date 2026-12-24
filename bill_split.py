# 1. ask: bill, then friends
bill_price = float(input("Enter Total Price of bill :"))
no_of_friends = int(input("Enter number of Friends : "))
# 2. over 1000? add 10% tip
if bill_price > 1000:
    tip = (10/100) * bill_price
    bill_price += tip
# 3. print each share
share = bill_price / no_of_friends
print("Each person has to pay : " , share)
