from tkinter import *
a=Tk()
a.title("MY WINDOWS APPLICATION")
a.geometry("700x300")
l1=Label(a,text="WELCOME TO SYSTECH").pack()
def texting():
    l2=Label(a,text="Login Successfully").pack()
img= PhotoImage(file='login.png')
b= Button(a, image=img,command= texting, borderwidth=0,width=200,height=100)
b.pack()
a.mainloop()