MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}

def get_valid_coin_input(coin_name):
    while True:
        try:
            return int(input(f"How many {coin_name}? "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def get_coin_total():
    print("Please insert coins.")
    quarters = 0.25 * get_valid_coin_input("quarters")
    dimes = 0.10 * get_valid_coin_input("dimes")
    nickels = 0.05 * get_valid_coin_input("nickels")
    pennies = 0.01 * get_valid_coin_input("pennies")
    return round(quarters + dimes + nickels + pennies, 2)

def resources_sufficient(request):
    ingredients = MENU[request]['ingredients']
    for item in ingredients:
        if ingredients[item] > resources[item]:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True

def make_coffee(request):
    ingredients = MENU[request]['ingredients']
    for item in ingredients:
        resources[item] -= ingredients[item]
    resources["money"] += MENU[request]['cost']
    print(f"Here is your {request} ☕️. Enjoy!")

def print_report():
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${resources['money']}")



coffee_machine = True

while coffee_machine:
    user_request = input("What would you like? (espresso/latte/cappuccino): ").lower()
    
    if user_request == "off":
        coffee_machine = False
    
    elif user_request == "report":
        print_report()
    
    elif user_request in MENU:
        if resources_sufficient(user_request):
            inserted_money = get_coin_total()
            cost = MENU[user_request]['cost']
            
            if inserted_money >= cost:
                change = round(inserted_money - cost, 2)
                if change > 0:
                    print(f"Here is ${change} in change.")
                make_coffee(user_request)
            else:
                print("Sorry, that's not enough money. Money refunded.")
    
    else:
        print("Invalid input. Please try again.")