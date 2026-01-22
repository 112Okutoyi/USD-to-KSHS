def convert_usd_to_ksh():
    try:
        exchange_rate=160
        dollars=float(input("Enter amount in USD:"))
        kshs=dollars*exchange_rate
        print(f"{dollars:2f}USD is equal to{kshs:,.2f}KES")
    except ValueError:
        print("Invalid input! Please enter a numeric value")
convert_usd_to_ksh()