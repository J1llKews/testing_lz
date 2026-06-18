import math as m
class Error(Exception):
    pass

    
def equalize(a): 
    if isinstance(a, str) is True:
        raise TypeError
    elif a < 0:
        y = "Number can't be below 0"
    elif a == 1:
        y = "Number can't be equal to 1"
    elif a > 0 and a < 1:
        y = "First result can't be below 0"
    else: 
        y = m.log(m.log(a))
    return y