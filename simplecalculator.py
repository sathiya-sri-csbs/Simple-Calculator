#Simple calculator
def add():
    print("Add:",n1+n2)
    
def sub():
    print("sub:",n1-n2)
    
def multi():
     print("multi:",n1*n2)
    
def div():
    if n2 != 0:
        print("div:",n1//n2)
    else:
        print("Divided by zero is not accepted")
    
while True:
    print("1.Add 2.Sub 3.Multi 4.div 5.Exit")
    Choice = int(input("Enter your choice:"))
    
    if Choice == 5:
        print("Exit")
        break

    n1 = int(input("Enter n1 = "))
    n2 = int(input("Enter n2 = "))

    if Choice == 1:
        add()
    elif Choice == 2:
        sub()
    elif Choice == 3:
        multi()
    elif Choice == 4:
        div()
    else:
        print("Invalid Choice")
    
