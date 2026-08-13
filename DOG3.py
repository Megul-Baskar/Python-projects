from tkinter import *
from tkinter import messagebox
a = Tk()
a.title('MY APPLICATION')
a.geometry('300x300')
m=[]
def process():
    x=e1.get()
    y=e2.get()
    z=e3.get()
    m=[x,y,z]
    messagebox.showinfo("THE DATA",m)
f1 = Frame(a, padx=5, pady=5,background="blue")
f1.grid(row=0, column=5) 
l1=Label(f1, text='NAME: ', padx=10, pady=10, bg="red").pack()
l1=Label(f1, text='EMAIL: ', padx=10, pady=10, bg="red").pack()
l1=Label(f1, text='PASSWORD: ', padx=10, pady=10, bg="red").pack()
f2=Frame(a, padx=10, pady=10)
f2.grid(row=0, column=7)
e1=Entry(f2)
e1.pack(padx=10, pady=10)
e2=Entry(f2)
e2.pack(padx=10, pady=10)
e3=Entry(f2)
e3.pack(padx=10, pady=10)
b=Button(a, text='SUBMIT' ,command=process, padx=10).grid(row=1, columnspan=10, pady=30)
a.mainloop()