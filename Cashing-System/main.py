from cashier import Cashier
from customer import Customer
from person import Person
def main():
    cashier_name = input("Enter cashier's name: ")
    cashier_person = Person(cashier_name)
    bill_amount = int(input("Enter total bill amount: "))
    
    cashier1 = Cashier(bill_amount)
    cashier1._person = cashier_person  # Association
    
    customer_name = input("Enter customer's name: ")
    customer_cash = int(input(f"Enter {customer_name}'s starting balance: "))
    customer1 = Customer(customer_name, customer_cash)
    
    print("\n======== SHOP BILL ========")
    print(f"Cashier  : {cashier1._person.name}")
    print(f"Customer : {customer1.name}")
    print(f"Total Bill: Rs. {cashier1.bill}\n")
    
    print("---- Customer paying bill using Cashier ----")
    customer1.pay_bill(cashier1)

    print("\n---- Demonstrating Cashier alias methods ----")
    paid_amount = 1500
    print(f"Customer pays {paid_amount} using makeChangeBasic:")
    cashier1.makeChangeBasic(paid_amount)

    print(f"\nCustomer pays {paid_amount} using make_change_concat:")
    cashier1.make_change_concat(paid_amount)

    #Association: Cashier is linked to a Person object (cashier1._person = cashier_person).
    #Composition: Cashier has its own denomination list internally.
    #Aggregation: Customer uses Cashier’s make_change via pay_bill.
    #Accepts user input for cashier name, customer name, bill, and payment amount.
    #Demonstrates both alias methods makeChangeBasic and make_change_concat.
if __name__ == "__main__":
    main()
