num=int(input("Enter a number: "))
s=False
if num>1:
    for i in range(2,num):
        if (num%i)==0:
            s=True
            break
if s:
    print(num,"is not a Prime number")
else:
    print(num,"is a prime number")