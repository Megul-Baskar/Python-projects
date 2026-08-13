from tkinter import *
a=Tk()
a.title("MY WINDOWS APPLICATION")
b=Label(a,text="WELCOME TO SYSTECH").pack()
c=Button(a,text="CLOSE",activebackground='black',activeforeground='red',background='red',
bd="4",command=a.destroy)
c.pack()
a.mainloop()