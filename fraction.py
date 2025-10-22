class Fraction:

    def __init__(self,n,d):
         
        self.numerator = n
        self.denominator = d

    def __str__(self):
        return "{}/{}".format(self.numerator,self.denominator)

    def __add__(self,other):

        temp_num = (self.numerator*other.denominator + self.denominator*other.numerator)
        temp_den = (self.denominator*other.denominator)
        return "{}/{}".format(temp_num,temp_den)
    
    def __sub__(self,other):

        temp_num = (self.numerator*other.denominator - self.denominator*other.numerator)
        temp_den = (self.denominator*other.denominator)
        return "{}/{}".format(temp_num,temp_den)

    def __mul__(self,other):
        temp_num = (self.numerator*other.numerator)
        temp_den = (self.denominator*other.denominator)
        return "{}/{}".format(temp_num,temp_den)

    
        

        
f1=Fraction(4,5)
print(f1.denominator)
f2=Fraction(3,2)
print(Fraction.__add__(f1,f2))

