class CashierStatic:
    # A simple Cashier system that calculates change using a static array.
    # Static arrays are fixed-size lists that do not change in size.
    # it has two parallel static arrays: one for denominations and another for counts.
    def __init__(self, amount_charged, amount_paid):
        # static array (fixed-size list of denominations)
        self._notes = [5000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
        self.amount_charged = amount_charged
        self.amount_paid = amount_paid
        # parallel static array for counts (initialized with zeros)
        self._counts = [0] * len(self._notes)
        # will hold counts of each denomination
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
         print(f"\nTotal Change: {change}")
         remaining = change
         for i in range(len(self._notes)):
            #loops over the indices of the static arrays
            #Using indices lets us update a parallel _counts list at the same index.
            note = self._notes[i]
            #note is the denomination value at index i
            count = remaining // note
            if count > 0:
                self._counts[i] = int(count)
                remaining -= count * note
    def display_change(self):
         print("\nChange Breakdown (Static Array Version):")
         for i in range(len(self._notes)):
            #Loop over indices again to read parallel arrays _notes and _counts.
            if self._counts[i] > 0:
                note = self._notes[i]
                count = self._counts[i]
                # retrieve note and count using the same index
                if note >= 10:
                    print(f"{count} note(s) of {note}")
                else:
                    print(f"{count} coin of(s) {note}")

