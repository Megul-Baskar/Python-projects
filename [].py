print("Welcome to the Investor Database")
print("Press 1 for Investor Database")
print("Press 2 to Exit")
choice=int(input("Enter your choice: "))
if choice==1:
    rec=[]
    n=int(input("Enter the number of Investors: "))
    for i in range(n):
        stud=[]
        rno=int(input("Enter the investor number: "))
        name=input("Enter the name: ")
        age=int(input("Enter your fund code: "))
        city=input("Enter the city: ")
        fa=int(input("Enter the fund amount: "))
        stud=[rno,name,age,city,fa]
        rec.append(stud)
    print("The Investor Database is: ")
    stud=tuple(rec)
    print(stud)
elif choice==2:
    print("Thank you for viewing the program")
else:
    print("wrong option")