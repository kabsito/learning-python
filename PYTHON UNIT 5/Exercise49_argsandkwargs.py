def plus(*args):
    x = 0
    for arg in args:
        x +=arg
    return x

print(plus(32,54,7,2))


def suma(*arg):#*arg is used to create a new box with more than one object
    return sum(arg)#arg is used to use the box made by *arg
#Sum is able to add al numbers in a box
print (suma(1,2,3,4,5))

def sumatorio(**kwargs):#**args is used to create a box of a dictionary
    y = 0
    for keys, values in kwargs.items():#We use kwargs to extract the numbers an add them for all the values we create
        print (keys, "=", values)
        y += values
    return (y)
    
print (sumatorio(a = 4, b = 9, c = 2))