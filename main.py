#1-misol
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        """Polimorfizm uchun asosiy metod — subclasslarda qayta aniqlanadi."""
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Yetarli mablag‘ mavjud emas!")

    def get_balance(self):
        return self.__balance



class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        interest = amount * 0.02
        total = amount + interest
        print(f"[*] SavingsAccount: {amount} chiqim + {interest} foiz = {total}")


        super().withdraw(total)



class CheckingAccount(BankAccount):
    def withdraw(self, amount):
        overdraft_limit = 100
        balance = self.get_balance()

        if amount <= balance + overdraft_limit:
            print(f"[*] CheckingAccount: {amount} chiqim (overdraft ruxsat etiladi)")

            new_balance = balance - amount

            self._BankAccount__balance = new_balance
        else:
            print("Limit oshib ketdi!")

accounts = [
    SavingsAccount(500),
    CheckingAccount(200),
    SavingsAccount(1000),
]

for acc in accounts:
    print("\nHisob turi:", type(acc).__name__)
    acc.withdraw(150)
    print("Yangi balans:", acc.get_balance())
