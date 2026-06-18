import math as m
class Error(Exception):
    pass


def equalize(a):   
    y = m.log(m.log(a))
    return y

user_input = input("Введите число\n")
try:
    if user_input == "":
        raise Error 
    u_input = float(eval(user_input))
except NameError:
    print("Not number")
    raise SystemExit
except Error:
    print("Empty")
    raise SystemExit
if u_input < 0:
    print("Number can't be below 0")
    raise SystemExit
if u_input == 1:
    print("Number can't be equal to 1")
    raise SystemExit
if u_input > 0 and u_input < 1:
    print("First result can't be below 0")
    raise SystemExit
print(f"Результат: {equalize(u_input)}")
# Радиус = 1 ++++, 0 ++++, 0.0001 -+++, -5 --++, abc --++, "" --++, 10**-9 ---+