class bank:
    def __init__(self, holder, balance):
        self.holder = holder
        self.__balance = balance
    def gett(self):
        print(self.__balance)
    def sett(self): #for amount
        depos = int(input("Enter the amount you want to deposit:"))
        if depos > 0:
            self.__balance += depos
            print('The amount deposited', depos)
        else:
            print("Error, the number can be 0 or less than 0")
    def withd (self):
        wit = int(input("Enter a number you will like to withdraw: "))
        if wit > 0 and wit <= self.__balance:
            self.__balance -=wit
        else:
            print("Incorrect digit, select another")
        
        
         
            
        
        
        