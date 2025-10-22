class Atm:

    # static/class variable
    __counter = 0

    def __init__(self):
        
        self.__pin=""
        self.__balance=0
        self.sno = Atm.__counter
        Atm.__counter = Atm.__counter + 1

        

        self.__menu()
        
    @staticmethod
    def get_counter():
        return Atm.__counter

    @staticmethod
    def set_counter(new):
        if type(new) == int:
            Atm__counter = new
        else:
            print("Not allowed")

    def __menu(self):

        user_input=input(""" hello, How would you like to proceed !
               1. Enter 1 for create pin.
               2. Enter 2 for deposite money.
               3. Enter 3 for withdraw money.
               4. Enter 4 for check balance.
               5. Enter 5 for exit .
""")

        if user_input == "1":
            self.create_pin()
        elif user_input == "2":
            self.deposit()
        elif user_input == "3":
            self.withdraw()
        elif user_input == "4":
            print("check balance")
        else:
            print("Thanks for visiting")


    def create_pin(self):
        self.__pin = input("Enter the pin")
        print("Pin created successfully")
        
    def deposit(self):
        temp = input("Enter your pin")
        if temp == self.__pin:
            amount = int(input("Enter the amounts you wants to deposit"))
            self.__balance +=amount
            print("Amount deposited succefully")
        else:
            print("Incorrect pin")

    def withdraw(self):
        temp = input("Enter your pin")
        if temp == self.__pin:
            amount = int(input("Enter the amounts you wants to withdraw"))
            if amount <= self.__balance:
                self.__balance -= amount
                print("Amount withdraw successfully")
            else:
                print("Insufficiant balance")

        else:
             print("Incorrect pin")

             
    def check_balance(self):
         temp = input("Enter your pin")
         if temp == self.__pin:
             print(self.__balance)
         else:
             print("Incorrect pin")
             
         

        
