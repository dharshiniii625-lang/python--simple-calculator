print("Simple Calculator")
A=int(input("Enter the first number:"))
B=int(input("Enter the second number:"))
print("1.Addition(+)")
print("2.Subtractin(-)")
print("3.Multipication(*)")
print("4.Division(/)")
choice=int(input("Enter a choice:"))
if choice==1:
    print("Addition=",A+B)
elif choice==2:
    print("Subtraction=",A-B)
elif choice==3:
    print("Multiplication=",A*B)
elif choice==4:
    if B!=0:
        print("Division=",A/B)
    else:
        print("cannot divide by zero")
else:
    print("Invalid choice")
    