class Cashier:
    def __init__(self, amount_charged, amount_paid): 
     self.amount_charged = amount_charged 
     self.amount_paid = amount_paid 
    @property 
    def amount_charged(self): 
        return self._amount_charged 
    @amount_charged.setter 
    def amount_charged(self, value): 
       if value < 0: raise ValueError("Amount charged cannot be negative.") 
       if not isinstance(value, (int, float)): raise TypeError("Amount charged must be a number.") 
       self._amount_charged = value 
    @property 
    def amount_paid(self): 
        return self._amount_paid 
    @amount_paid.setter 
    def amount_paid(self, value): 
       if value < 0: raise ValueError("Amount paid cannot be negative.") 
       if not isinstance(value, (int, float)): 
        raise TypeError("Amount paid must be a number.") 
       self._amount_paid = value 
    def calculate_change(self): 
       if self.amount_paid < self.amount_charged: 
        raise ValueError("Amount paid is less than amount charged.") 
       
       rupee = [5000,1000,500,200,100, 50, 20, 10, 5,2, 1] 
       change = self.amount_paid - self.amount_charged
       if change == 0:
        print("No change to be given.")
       print(f"Total Change: {change:}")
       for note in rupee: 
        notes_count =int(change // note)
        if notes_count > 0: 
            if notes_count >= 10:
               print(f"{(notes_count)} note(s) of {note}")
            else: 
               print(f"{(notes_count)} coin(s) of {note}")
            change -= notes_count * note
    def __str__(self):
         return f"Amount Charged: {self.amount_charged}, Amount Paid: {self.amount_paid}"
    def display_info(self):
         print(f"Amount Charged: {self.amount_charged}")
         print(f"Amount Paid: {self.amount_paid}")
