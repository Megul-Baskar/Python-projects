a=set()
n=int(input("Enter the n numbers: "))
for i in range(n):
    d=int(input("Enter the value: "))
    a.add(d)
print(a)
for i in a:
    if i%2==0:
        print(i,"Even")
    else:
        print(i,"Odd")