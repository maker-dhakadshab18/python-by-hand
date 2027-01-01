import json

def load_data():
    try:
        with open('expenses.json','r') as file:
            expenses = json.load(file)
            return expenses
    except (FileNotFoundError,json.JSONDecodeError):
        return []

def save_data(expenses):
    with open('expenses.json','w') as file:
        json.dump(expenses,file)
        
def add_expense(expenses):
    item = input("Enter item name: ")
    while True:
        try:
            amount = float(input("Enter item amount: "))
            if amount <= 0:
                print("Enter valid amount!")
                continue
            break
        except ValueError:
            print("Enter valid amount!")
    category = input("Enter item's category : ")
    expenses.append({'item': item , 'amount' : amount, 'category' : category})
    save_data(expenses)
    
def total_expenses(expenses):
    total_expense = sum(e["amount"] for e in expenses)
    return total_expense

if __name__ == "__main__":
    expenses = load_data()
    add_expense(expenses)
    print("total expenses : " ,total_expenses(expenses))      