from tkinter import *
from tkinter import messagebox
q = Tk()
q.title('QUESTIONS')
q.geometry('900x700')
def process():
    count=0
    ans_1 =Entry.get(an_1)
    ans_2 =Entry.get(an_2)
    ans_3 =Entry.get(an_3)
    ans_4 =Entry.get(an_4)
    ans_5 =Entry.get(an_5)
    ans_6 =Entry.get(an_6)
    if ans_1 == 'c':
        count=count+1
    if ans_2 == 'b':
        count=count+1
    if ans_3 == 'a':
        count=count+1
    if ans_4 == 'b':
        count=count+1
    if ans_5 == 'c':
        count=count+1
    if ans_6 == 'a':
        count=count+1
    messagebox.showinfo('total Correct',count)
Label(q,text = 'Questions',font=('arial',16,'bold'),width=16).place(x=300,y=2)
Label(q,text = '1. Who Developed Python Programming Language?',font=('arial',16)).place(x=3,y=30)
Label(q,text = 'Enter Your Choice(a/b/c)',font=('arial',16)).place(x=700,y=30)
Label(q,text = 'a) Wick Van Rossum',font=('arial',16)).place(x=20,y=70)
Label(q,text = 'b) Megul Baskar',font=('arial',16)).place(x=260,y=70)
Label(q,text = 'c) Guido Van Rossum',font=('arial',16)).place(x=500,y=70)
an_1 = Entry(q,font=("times",16),width=3)
an_1.place(x=800,y=72)
Label(q,text = '2. Is Python Case Sensitive When Dealing With Identifiers?',font=('arial',16)).place(x=3,y=120)
Label(q,text = 'a) None Above',font=('arial',16)).place(x=20,y=160)
Label(q,text = 'b) Yes',font=('arial',16)).place(x=170,y=160)
Label(q,text = 'c) No',font=('arial',16)).place(x=270,y=160)
an_2 = Entry(q,font=("times",16),width=3)
an_2.place(x=800,y=162)
Label(q,text = '2. Which Of The Following Is The Correct Extension Of the Python File?',font=('arial',16)).place(x=3,y=210)
Label(q,text = 'a) .py',font=('arial',16)).place(x=20,y=250)
Label(q,text = 'b) .python',font=('arial',16)).place(x=150,y=250)
Label(q,text = 'c) .pi',font=('arial',16)).place(x=250,y=250)
an_3 = Entry(q,font=("times",16),width=3)
an_3.place(x=800,y=250)
Label(q,text = '4. a=11,b=22,print(a+b)?',font=('arial',16)).place(x=3,y=290)
Label(q,text = 'a) 1122',font=('arial',16)).place(x=20,y=340)
Label(q,text = 'b) 33',font=('arial',16)).place(x=150,y=340)
Label(q,text = 'c) None Above',font=('arial',16)).place(x=250,y=340)
an_4 = Entry(q,font=("times",16),width=3)
an_4.place(x=800,y=342)
Label(q,text = '5. Which Keyword Is Used For Function In Python?',font=('arial',16)).place(x=3,y=400)
Label(q,text = 'a) Function',font=('arial',16)).place(x=20,y=450)
Label(q,text = 'b) fun',font=('arial',16)).place(x=150,y=450)
Label(q,text = 'c) def',font=('arial',16)).place(x=250,y=450)
an_5 = Entry(q,font=("times",16),width=3)
an_5.place(x=800,y=452)
Label(q,text = '6. Which Of The Following Funtions Is A Built-In Functions In Python?',font=('arial',16)).place(x=3,y=500)
Label(q,text = 'a) print()',font=('arial',16)).place(x=20,y=550)
Label(q,text = 'b) fact()',font=('arial',16)).place(x=150,y=550)
Label(q,text = 'c) sqrt()',font=('arial',16)).place(x=250,y=550)
an_6 = Entry(q,font=("times",16),width=3)
an_6.place(x=800,y=552)
img=PhotoImage(file="submit.png")
st_btn = Button(q,text='Submit',image=img,command=process)
st_btn.place(x=500,y=600)
q.mainloop()