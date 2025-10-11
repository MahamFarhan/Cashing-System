class Cashierlist:
    def __init__(self, amount_charged, amount_paid):
        #Denominations stored as a list (ordered)
        self._rupees = [5000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
        self.amount_charged = amount_charged
        self.amount_paid = amount_paid
        self.change_breakdown = []
        #will hold tuples of (note, count)
    @property
    def amount_charged(self):
        return self._amount_charged
    @amount_charged.setter
    def amount_charged(self, value):
        if value < 0:
            raise ValueError("Amount charged cannot be negative.")
        if not isinstance(value, (int, float)):
            raise TypeError("Amount charged must be a number.")
        self._amount_charged = value
    @property
    def amount_paid(self):
        return self._amount_paid
    @amount_paid.setter
    def amount_paid(self, value):
        if value < 0:
            raise ValueError("Amount paid cannot be negative.")
        if not isinstance(value, (int, float)):
            raise TypeError("Amount paid must be a number.")
        self._amount_paid = value
    def calculate_change(self):
        if self.amount_paid < self.amount_charged:
            raise ValueError("Amount paid is less than amount charged.")
        change = self.amount_paid - self.amount_charged
        if change == 0:
            print("No change to be given.")
        print(f"\nTotal Change: {change}\n")

        # Use list to store tuples (note, count)
        for note in self._rupees:
            count = int(change // note)
            if count > 0:
                self.change_breakdown.append((note, count))
                change -= count * note

    def display_change(self):
        print("Change Breakdown Formatted (List form):")
        for note, count in self.change_breakdown:
         if count > 0:
            if note >= 10:
                print(f"{count} note(s) of {note}")
            else:
                print(f"{count} coin(s) of {note}")
            

   
