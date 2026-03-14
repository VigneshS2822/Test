def addition(a,b):
    print(a+b)
def subtraction(a,b):
    print (a-b)
def multiplication(a,b):
    print (a*b)
def division(a,b):
    print (a/b)
def calculator(a,b,operator):
    return operator(a,b)

calculator(10,2,division) 
calculator(2,3,addition)   

