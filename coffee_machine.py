from decimal import Decimal, ROUND_DOWN
import random
from art import logo

MENU = {
    "espresso": {
        "ingredients": {"water": 50, "coffee": 18},
        "cost": Decimal("1.50"),
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": Decimal("2.50"),
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": Decimal("3.00"),
    },
}

resources = {"water": 300, "milk": 200, "coffee": 100}
profit = Decimal("0.00")


def report():
    """Print current resource levels and profit."""
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${profit:.2f}")


def _ask_int(prompt: str) -> int:
    """Ask user for an integer >= 0, keep prompting until valid."""
    while True:
        try:
            value = int(input(prompt).strip())
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Please enter a valid integer.")


def money_management(choice: str) -> (bool, Decimal):
    """
    Handle coin input and return (success, change).
    success == True means enough money was provided.
    change is Decimal amount to return to user (0 if exact).
    """
    cost: Decimal = MENU[choice]["cost"]
    print(f"The {choice} costs ${cost:.2f}. Please insert coins.")

    quarters = _ask_int("How many quarters? ")
    dimes = _ask_int("How many dimes? ")
    nickels = _ask_int("How many nickels? ")
    pennies = _ask_int("How many pennies? ")

    total = (
        Decimal(quarters) * Decimal("0.25")
        + Decimal(dimes) * Decimal("0.10")
        + Decimal(nickels) * Decimal("0.05")
        + Decimal(pennies) * Decimal("0.01")
    )

    # Round total to 2 decimal places for consistency
    total = total.quantize(Decimal("0.01"), rounding=ROUND_DOWN)

    if total < cost:
        print("Sorry that's not enough money. Money refunded.")
        return False, Decimal("0.00")

    change = (total - cost).quantize(Decimal("0.01"))
    # Update global profit with the cost (not the inserted total)
    global profit
    profit += cost
    if change > 0:
        print(f"Here is ${change:.2f} in change.")
    else:
        print("Exact amount received. No change.")
    return True, change


def checking_availability(choice: str) -> bool:
    """Return True if resources are enough for the chosen drink."""
    required = MENU[choice]["ingredients"]
    for name, amount_needed in required.items():
        if resources.get(name, 0) < amount_needed:
            print(f"Sorry, there is not enough {name}.")
            return False
    return True


def making_coffee(choice: str):
    """Deduct ingredients and print a success message."""
    ingredients = MENU[choice]["ingredients"]
    for name, amount in ingredients.items():
        resources[name] -= amount
    print(f"Here is your {choice}. Enjoy!")


def machine():
    """Main loop for the coffee machine."""
    print(logo)
    is_on = True
    while is_on:
        choice = input("What would you like? (espresso/latte/cappuccino): ").strip().lower()

        if choice == "report":
            report()
        elif choice in {"espresso", "latte", "cappuccino"}:
            if not checking_availability(choice):
                continue
            success, _ = money_management(choice)
            if success:
                making_coffee(choice)
        elif choice in {"exit", "off", "quit"}:
            is_on = False
            print("Shutting down. Have a nice day!")
        else:
            print("Please choose a valid option (espresso/latte/cappuccino/report/exit).")


if __name__ == "__main__":
    machine()
