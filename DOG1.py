from tkinter import *
import tkinter.font as f
a = Tk()
d = f.Font(family='Times New Roman' ,size=24, weight='bold')
e = f.Font(family='Times New Roman' ,size=18, weight='bold')
l1=Label(a,text="WELCOME TO SYSTECH",fg="red")
l1.pack()
l1['font']=d
l2=Label(a,text="STUDENT FORM",fg="blue")
l2.pack()
l2['font']=e
t = Text(a,height=12,
    width=40)
def texting():
    global selection
    name=e1.get()
    age=int(e2.get())
    phone=int(e3.get())
    city=e4.get()
    global check
    check=""
    x=Checkvar1.get()
    y=CheckVar2.get()
    if x==1 and y==0:
        f="KNOWN LANGUAGE IS TAMIL"
        L3.pack()
    elif x==0 and y==1:
        f="KNOWN LANGUAGE IS ENGLISH"
    elif x==1 and y==1:
        f="KNOWN LANGUAGES ARE TAMIL AND ENGLISH"
    elif x==0 and y==0:
        f="NO KNOWN LANGUAGES"
    check=f
    l5=Label(a,text="THE RESULT" ,fg="red").place(x=600,y=500)
    t.insert(INSERT,name)
    t.insert(INSERT,"\n")
    t.insert(INSERT,age)
    t.insert(INSERT,"\n")
    t.insert(INSERT, phone)
    t.insert(INSERT,"\n")
    t.insert(INSERT, city)
    t.insert(INSERT,"\n")
    t.insert(INSERT, selection)
    t.insert(INSERT,"\n")
    t.insert(INSERT, f)
    t.pack(side=Bottom)
def select():
    global selection
    if v.get()==1:
        s="UG"
    if v.get()==2:
        s="PG"
    seletion = "YOUR QUALIFICATION IS " + s
def remove():
    t.configure("")
img= PhotoImage(file='submit.png')
l3 = Label(a, text="ENTER YOUR NAME: ")
l3.place(x=430,y=140)
l4 = Label(a, text="ENTER YOUR AGE: ")
l4.place(x=430,y=180)
l5 = Label(a, text="ENTER YOUR PHONE NUMBER: ")
l5.place(x=430,y=200)
l6 = Label(a, text="ENTER YOUR CITY: ")
l6.place(x=430,y=220)
l7 = Label(a, text="ENTER YOUR QUALIFICATION: ")
l7.place(x=430,y=240)
l8 = Label(a, text="ENTER YOUR LANGUAGE: ")
l8.place(x=430,y=310)
e1 = Entry(a, bd =2)
e1.place(x=620,y=140)
e2 = Entry(a, bd =2)
e2.place(x=620,y=180)
e3 = Entry(a, bd =2)
e3.place(x=620,y=200)
e4 = Entry(a, bd =2)
e4.place(x=620,y=220)
v = IntVar()
x1 = Radiobutton(a, text="UG", variable=v, value=1,command=select)
x2 = Radiobutton(a, text="PG", variable=v, value=2,command=select)
x1.place(x=620,y=260)
x2.place( x=700,y=260)
l2=Label(a,text="CHOOSE YOUR LANGUAGE",fg="blue")
l2.pack()
l2['font']=e
l3=Label(a)
CheckVar1 = IntVar()
CheckVar2 = IntVar()
C1 = Checkbutton(a, text = "TAMIL", variable = CheckVar1,
                 onvalue = 1, offvalue = 0, height=5,
                 width = 20)
C2 = Checkbutton(a, text = "ENGLISH", variable = CheckVar2,
                 onvalue = 1, offvalue = 0, height=5,
                 width = 20)
C1.place(x=570,y=280)
C2.place(x=700,y=280)
b1= Button(a, image=img,command= texting,
borderwidth=0,width=300,height=50)
b1.place(x=650,y=400)
a.mainloop()
##############################################################################################################