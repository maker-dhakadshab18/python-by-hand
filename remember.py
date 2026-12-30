import json
import os
from json import JSONDecodeError

# 1. load expenses.json
def load_data():
    try:
        with open('expenses.json','r') as file:
            test = json.load(file)
            return test
    except FileNotFoundError:
        return []
    except JSONDecodeError:
        return []
    

# 2. ask for one expense
def add_expenses(expenses):
    item = input("Enter item name : ")
    while True:
        try:
            amount = round(float(input("Enter an number in amount : ")), 2)
            if amount <= 0:
                print("Enter a valid amount !")
                continue
            break
        except ValueError:
            print("Enter a valid amount!")
    category = input("Enter item's category : ")
    expenses.append({'item': item , 'amount': amount,'category': category})
    save_data_helper(expenses)


# 3. save, print how many
def save_data_helper(expenses):
    with open('expenses.json','w') as file:
        json.dump(expenses, file)

def show_data(expenses):
    print("\n")
    print("*" * 20)
    for index ,expense in enumerate(expenses,start = 1):
        print(f"{index} . item : {expense['item']} | amount : {expense['amount']} | category : {expense['category']} ")
    print(f"Total expenses : {len(expenses)}")
    print("\n")
    print("*" * 20)
    
expenses = load_data()
add_expenses(expenses)
show_data(expenses)
