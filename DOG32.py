from tkinter import *
a = Tk()
B1 = Button(a, text = "error",font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="black",fg="red",bitmap="error",relief = RAISED )
B2 = Button(a, text = "hourglass",font=("Agency FB",16),activebackground="red",
            activeforeground="black",bg="black",fg="red",bitmap="hourglass",relief = RAISED )
B3 = Button(a, text = "info",font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="black",fg="red",bitmap="info",relief = RAISED )
B4 = Button(a, text = "question",font=("Agency FB",16),bitmap="question",
            activebackground="red",activeforeground="black",bg="black",fg="red",relief = RAISED )
B5 = Button(a, text = "warning",font=("Agency FB",16),activebackground="red",
            activeforeground="black",bg="black",fg="red",bitmap="warning",relief = RAISED )
B6 = Button(a,font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="red",bitmap="questhead",relief = RAISED )
B7 = Button(a,font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="red",bitmap="gray12",relief = RAISED )
B8 = Button(a,font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="red",bitmap="gray25",relief = RAISED )
B9 = Button(a,font=("Agency FB",16),activebackground="red",activeforeground="black",
       bg="red",bitmap="gray50",relief = RAISED )
B10 = Button(a,font=("Agency FB",16),activebackground="red",activeforeground="black",
         bg="red",bitmap="gray75",relief = RAISED )
B1.pack()
B2.pack()
B3.pack()
B4.pack()
B5.pack()
B6.pack()
B7.pack()
B8.pack()
B9.pack()
B10.pack()
a.mainloop()