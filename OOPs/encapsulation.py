class Account:
    def __init__(self, balance):
        self.__balance = balance  # private

    def get_balance(self):
        return self.__balance

acc = Account(1000)
print(acc.get_balance())  # 1000