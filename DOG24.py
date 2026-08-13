from tkinter import *
a = Tk()
l1=Label(a,text="Select the Quantity: ")
l1.pack()
v = DoubleVar()
b = Spinbox(a, from_=0, to=100)
b.pack()
a.mainloop()