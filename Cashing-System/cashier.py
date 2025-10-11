from typing import List, Tuple
class Cashier:
    def __init__(self, bill: int, person=None):
        self._bill = bill
        self._denomination = [5000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
        self._person = person
        #Composition: Cashier HAS-A Denomination List
    @property
    def bill(self) -> int:
        return self._bill
    @bill.setter
    def bill(self, bill: int):
        self._bill = bill

    def calculate_balance(self, paid_amount: int) -> int:
        return paid_amount - self._bill
    
    #Aggregation: Cashier USES-A Denomination List and returns change(denomination, count)
    def make_change(self, paid_amount: int) -> List[Tuple[int, int]]:
        balance = self.calculate_balance(paid_amount)
        change = []
        if balance < 0:
            raise ValueError("Paid amount is less than the bill.")
        for note in self._denomination:
            if balance == 0:
                break
            count = int(balance // note)
            if count > 0:
                change.append((note, count))
                balance -= note * count
                if note >= 10:
                    print(f"{count} note(s) of {note}")
                else:
                    print(f"{count} coin(s) of {note}")
        return change
                
    def makeChangeBasic(self, paid_amount: int) -> List[Tuple[int, int]]:
        return self.make_change(paid_amount)
    
    def make_change_concat(self, paid_amount: int) -> List[Tuple[int, int]]:
        return self.make_change(paid_amount)
