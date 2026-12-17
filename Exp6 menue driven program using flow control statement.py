#Experiment6 : Menue driven program 
while True:
    print("1.check Even or Odd")
    print("2.Largest of three numbers")
    print("3. Multiplication table")
    print("4.Prinme numbers in the range")
    print("5.Exit")
    
    choice=input("Enter your choice")
    
    if choice=="1":
        n=int(input("Enter a number"))
        print(n,"is even"if n%2==0 else"is odd")
    elif choice==2:
        a=float(input("Enter the first number"))
        b=float(input("enter the second number"))
        c=float(input("Enter the third number"))
        print("Largest number=",max(a,b,c))
        
    elif choice==3:
        n=int(input("Enter a number:"))
        for i in range(1,11):
            print(f"{n} x {i}={n*i}")
            
    elif choice==4:
        start=int(input("Enter start of range:"))
        end=int(input("Enter end of range:"))
        print("prime numbers:",end=" ")
        for i in range(max(2,start),end+1):
            if n%i==0:
                is_prime=False
                break
            if is_prime:
                print(n,end=" ")
        print()
    elif choice=="5":
        print("exiting program..........")
        break
    else:
        print("Invalid choice.Try again")