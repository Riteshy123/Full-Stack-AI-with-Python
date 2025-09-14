
seat_type = input("Enter seat type (sleeper/AC///General/luxury)").lower()

match seat_type:
    case "sleeper":
        print("Sleeper - noAC, beds available")
    case "ac":
        print("AC - Air conditioned with reservation")
    case "general":
        print("General - Cheapest option , no reservation")
    case "luxury":
        print("luxury - premiumseats with meals")
    case _:
        print("Invalid seat type")

    