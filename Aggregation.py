"""class Customer:

    def __init__(self,name,age,address):

        self.name = name
        self.age = age
        self.address = address


class Address:

    def __init__(self,city,pincode,state):

        self.city = city
        self.pincode = pincode
        self.state = state

add = Address("Ballia",12345,"UP")
cust = Customer("Prateek",22,add)

print(cust.address.city) """



class ClaculateArea:

    def __init__(self,base,height):

        self.base = base
        self.height = height

        self.area()

    def area(self):

        temp_area = 0.5*self.base*self.height
        return temp_area

