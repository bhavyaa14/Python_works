# Bank(bank_name,person_name,account_number,balance)
# (deposit(amount),withdraw(amount),bal_enq())

class Bank:

    bank_name : str

    person_name : str

    account_number : int

    balance : int

    def customer_details(self,person_name,account_number,balance):

        self.bank_name ="SBI"

        self.person_name = person_name

        self.account_number = account_number

        self.balance = balance

    def bal_enq(self):

        print(f"")

