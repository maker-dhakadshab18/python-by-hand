def add_expense(expenses, item, amount, category):
    expenses.append({"item" : item , "amount" : amount , "category" : category})
def show_all(expenses):
    for expense in expenses:
        print(f"{expense['item']} - {expense['amount']} ({expense['category']})")

def total_by_category(expenses):
    total_price_dict = {}
    for expense in expenses:
        total_calc = total_price_dict.get(expense["category"],0)
        total_price_dict[expense["category"]] = total_calc + expense["amount"]
    return total_price_dict
# try them here
expenses = []
add_expense(expenses , "Pen" , 10 , "Stationery")
show_all(expenses)
print(total_by_category(expenses))
