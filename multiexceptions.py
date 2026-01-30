try:
    
    two2,one1 = eval(input("give two conditions of the car: "))
    res = two2 / one1


except ZeroDivisionError as zde:
    print("cant be divided in zero  and the car is done for ", zde)
except SyntaxError as se:
    print("syntax error occured but what if the car was in actually bad condition thankfullly i found out", se)
else:
    print("the car is good,no condition")
finally:
    print("who cares about the cars condition, it still a car after all lets go, i dont want to waste money and time on car repairs")