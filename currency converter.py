# Simple currency converter app

# Exchange rates (example rates — can be updated anytime)
exchange_rates = {
    "USD": {
        "EUR": 0.91,
        "GBP": 0.78,
        "INR": 83.10,
        "ZAR": 17.80
    },
    "EUR": {
        "USD": 1.10
    },
    "GBP": {
        "USD": 1.28
    },
    "INR": {
        "USD": 0.012
    },
    "ZAR": {
        "USD": 0.056
    }
}


def convert_currency(amount, from_currency, to_currency):
    if from_currency in exchange_rates and to_currency in exchange_rates[from_currency]:
        return amount * exchange_rates[from_currency][to_currency]
    else:
        return None


def show_menu():
    print("\n--- CURRENCY CONVERTER ---")
    print("Available conversions:")
    print("1. USD to EUR")
    print("2. USD to GBP")
    print("3. USD to INR")
    print("4. USD to ZAR")
    print("5. EUR to USD")
    print("6. GBP to USD")
    print("7. INR to USD")
    print("8. ZAR to USD")
    print("9. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-9): ")

        if choice == "9":
            print("Thank you for using the converter! 👋")
            break

        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("❌ Invalid amount.")
            continue

        conversions = {
            "1": ("USD", "EUR"),
            "2": ("USD", "GBP"),
            "3": ("USD", "INR"),
            "4": ("USD", "ZAR"),
            "5": ("EUR", "USD"),
            "6": ("GBP", "USD"),
            "7": ("INR", "USD"),
            "8": ("ZAR", "USD"),
        }

        if choice in conversions:
            from_currency, to_currency = conversions[choice]
            result = convert_currency(amount, from_currency, to_currency)

            if result is not None:
                print(f"{amount} {from_currency} = {result:.2f} {to_currency}")
            else:
                print("❌ Conversion not available.")
        else:
            print("❌ Invalid choice.")


# Run the app
main()
