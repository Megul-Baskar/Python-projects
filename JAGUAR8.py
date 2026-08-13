try:
    from Tkinter import *
except ImportError:
    from tkinter import *
from tkinter import messagebox
a=[]
def process():
    try:
        idno=int(Entry.get(t1))
        name=Entry.get(t2)
        age=int(Entry.get(t3))
        city=Entry.get(t4)
        qual=Entry.get(t5)
        a=[idno,name,age,city,qual]
        print(a)
        
        messagebox.showinfo("Value",a)
    except ValueError:
        messagebox.showinfo("Warning","Please enter the value :(")
a = Tk()
l1 = Label(a,text="STUDENT DATABASE STORAGE",).grid(row=0,column=25)
l2 = Label(a,text="IDNO:",).grid(row=1,column=0)
l3 = Label(a,text="NAME:",).grid(row=2,column=0)
l4 = Label(a,text="AGE:",).grid(row=3,column=0)
l5 = Label(a,text="CITY:",).grid(row=4,column=0)
l6 = Label(a,text="QUALIFICATION:",).grid(row=5,column=0)
t1 = Entry(a,bd  =2)
t1.grid(row=1,column=1)
t2 = Entry(a,bd  =2)
t2.grid(row=2,column=1)
t3 = Entry(a,bd  =2)
t3.grid(row=3,column=1)
t4 = Entry(a,bd  =2)
t4.grid(row=4,column=1)
t5 = Entry(a,bd  =2)
t5.grid(row=5,column=1)
b=Button(a, text ="Submit",font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="black",fg="red", command = process).grid(row=10,column=10)
a.mainloop()