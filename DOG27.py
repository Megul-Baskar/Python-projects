from tkinter import *
from tkinter import messagebox
def func(input):
    if input.isdigit():
        print(input)
        return True
    elif input == "":
        print(input)
        return True
    else:
        print(input)
        return False
a = Tk()
Label(a,text="Enter Any Text or Number: ").place(x=20,y=50)
e = Entry(a)
e.place(x = 200, y = 50)
reg = a.register(func)
e.config(validate ="key",
         validatecommand =(reg, '%P'))
a.mainloop()