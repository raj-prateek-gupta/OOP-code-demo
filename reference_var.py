class Customer:

    def __init__(self,name):

        self.name = name

def greet(customer):
    customer.name = "Laddu"
    print(customer.name)

cust = Customer("Prateek")
print(cust.name)

greet(cust)


  
