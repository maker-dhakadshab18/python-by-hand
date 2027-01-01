import json

def load_data():
    try:
        with open('expenses.json', 'r') as file:
            data = json.load(file)
            return data
    except (FileNotFoundError,json.JSONDecodeError):
        return []
    
def save_data_helper(expenses):
    with open('expenses.json', 'w') as file:
        json.dump(expenses,file)

def add_expense(expenses):
    item = input("Enter an item name : ")
    while True:
        try:
            amount = float(input("Enter item amount : "))
            if amount <= 0:
                print("Enter a valid amount!")
                continue
            break
        except ValueError: 
            print("Enter a valid amount!")
    category = input("Enter your item's category : ")
    expenses.append({"item" : item , "amount" : amount , "category" : category})
    save_data_helper(expenses)

def show_expenses(expenses):
    print("\n")
    print("*" * 30)
    for index , expense in enumerate(expenses, start=1):
        print(f'{index}. item : {expense["item"]} | amount : {expense["amount"]} | category : {expense["category"]}')
    print("\n")
    print("*" * 30)

def show_total_expenses(expenses):
    print("\n")
    print("*" * 30)
    total_price = {}
    for expense in expenses:
        total = total_price.get(expense["category"],0)
        total_price[expense["category"]] = total + expense["amount"]
    print(f'Total price per category : ')
    for key , value in total_price.items():
        print(f'{key} : {value}')
    print("\n")
    print("*" * 30)

def delete_expense(expenses):
    show_expenses(expenses)
    try:
        index_no_to_delete = int(input("Enter item index no to delete : "))
    except ValueError:
        print("Enter a valid no!")
        return
    if 1 <= index_no_to_delete <= len(expenses) :
        print(expenses[index_no_to_delete-1])
        expenses.pop(index_no_to_delete-1)
        print("This item is removed successfully.")
    else:
        print("You entered a wrong index value!")
    save_data_helper(expenses)


def main():
    expenses = load_data()
    while True:
        print(f"""| MENU | -> 
        Choose b/w 1 - 5 : 
        1. Add an expense
        2. Show all data
        3. Show total by category
        4. Delete an expense 
        5. Quit
        """)
        choice = input("Enter Your choice : ")

        match choice:
            case '1':
                add_expense(expenses)
            case '2':
                show_expenses(expenses)
            case '3':
                show_total_expenses(expenses)
            case '4':
                delete_expense(expenses)
            case '5':
                break
            case _:
                print("Invalid choice")

if __name__ == "__main__":
    main()
