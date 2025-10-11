class CashierDict:
    def __init__(self, amount_charged, amount_paid):
        #Denominations stored in dictionary (initially 0)
        self._rupees = {5000: 0, 1000: 0, 500: 0, 200: 0, 100: 0,
                        50: 0, 20: 0, 10: 0, 5: 0, 2: 0, 1: 0}
        self.amount_charged = amount_charged
        self.amount_paid = amount_paid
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

        for note in self._rupees.keys():
            count = change // note
            if count > 0:
                self._rupees[note] = int(count)
                change -= count * note
    def display_change(self):
        # Display change breakdown from dictionary
        print("Change Breakdown (Dictionary form):")
        for note, count in self._rupees.items():
            #items returns key-value pairs
            #note is key, count is value note:value
            if count > 0:
                if note >= 10:
                    print(f"{count} note(s) of {note}")
                else:
                    print(f"{count} coin(s) of {note}")
    def new_dict(self):
        return {note: count for note, count in self._rupees.items() if count > 0}

    def __str__(self):
        return f"Amount Charged: {self.amount_charged}, Amount Paid: {self.amount_paid}"
#instead of appending tuples to a list, we update each note’s count directly in the dictionary.

#more structured and efficient for lookups and updates or later access.
