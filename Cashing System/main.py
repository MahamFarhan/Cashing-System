from cashier import Cashier
def main():
    try:
        amount_charged = float(input("Enter the amount charged: "))
        amount_paid = float(input("Enter the amount paid: "))
        
        cashier = Cashier(amount_charged, amount_paid)
        print("Change Breakdown:")
        cashier.display_info()
        cashier.calculate_change()
    except (ValueError, TypeError) as e:
        print(f"Error: {e}")
if __name__ == "__main__":
    main()
