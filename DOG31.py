from tkinter import *
a = Tk()
B1 = Button(a, text = "FLAT",font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="black",fg="red",relief = FLAT )
B2 = Button(a, text = "RAISED",font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="black",fg="red",relief = RAISED )
B3 = Button(a, text = "SUNKEN",font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="black",fg="red",relief = SUNKEN )
B4 = Button(a, text = "GROOVE",font=("Agency FB",16),activebackground="red",activeforeground="black",
       bg="black",fg="red",relief = GROOVE )
B5 = Button(a, text = "RIDGE",font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="black",fg="red",relief = RIDGE )
B1.pack()
B2.pack()
B3.pack()
B4.pack()
B5.pack()
a.mainloop()