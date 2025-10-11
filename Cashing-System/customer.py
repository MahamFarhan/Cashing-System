from typing import List, Tuple
from cashier import Cashier

class Customer:
    def __init__(self, name: str, cash: int):
        self._name = name
        self._cash = cash
    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, name: str):
        self._name = name
    @property
    def cash(self) -> int:
        return self._cash
    @cash.setter
    def cash(self, cash: int):
        self._cash = cash
    
    #Assocition: Customer USES-A Cashier
    def pay_bill(self, cashier: Cashier) -> List[Tuple[int, int]]:
        if self._cash < cashier.bill:
            print(f"{self._name} does not have enough cash.")
            return []
        else:
            change = cashier.make_change(self._cash)
            print(f"{self._name} pays {self._cash} and receives change: {change}")
            return change

    def __str__(self):
        return f"Customer: {self._name}, Cash: {self._cash}"