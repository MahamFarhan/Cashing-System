from cashierdict import CashierDict
def main():
    try:
        amount_charged = float(input("Enter the amount charged: "))
        amount_paid = float(input("Enter the amount paid: "))
        
        cashier = CashierDict(amount_charged, amount_paid)
        print("Change Breakdown:")
        cashier.calculate_change()
        cashier.display_change()
        
        print("\nChange Breakdown (Dictionary form):")
        print(cashier.new_dict())

    except (ValueError, TypeError) as e:
        print(f"Error: {e}")
if __name__ == "__main__":

    main()
