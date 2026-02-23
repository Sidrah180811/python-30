class A:
    def __init__(self,a):
        self.a= a
    
    def __le__(self,other):
        if self.a<=other.a:
            return "Object 1 is less than object 2"
        else:
            return "Object 2 is less than object 1"
    
    def __eq__(self,other):
        if self.a==other.a:
            return "Both objects are equal"
        else:
            return "Both objects are different"
        
ob1= A(7)
ob2= A(7)
print(ob1<=ob2)
print(ob1==ob2)