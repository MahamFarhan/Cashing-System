from cashierlist import Cashierlist
def main():
    try:
        amount_charged = float(input("Enter the amount charged: "))
        amount_paid = float(input("Enter the amount paid: "))
        
        cashier = Cashierlist(amount_charged, amount_paid)
        print("Change Breakdown:")
        cashier.calculate_change()
        cashier.display_change()
        
        print("\nChange Breakdown (List form):")
        print(cashier.change_breakdown)
        #for raw list format
    except (ValueError, TypeError) as e:
        print(f"Error: {e}")
if __name__ == "__main__":

    main()
