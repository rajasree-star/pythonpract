def addition(x,y,z):
    sum_res = x + y + z
    return sum_res

def multiplication(x,y,z):
    prod_res = x * y * z
    return prod_res

def selectedOperation(func,x,y,z):
    return func(x,y,z)

total = selectedOperation(addition,10,20,30)
print("The Sum is = ",total)

product = selectedOperation(multiplication,3,5,7)
print("The Product = ",product)
