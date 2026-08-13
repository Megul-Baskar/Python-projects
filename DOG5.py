from tkinter import *
from tkinter import messagebox
a = Tk()
a.geometry('180x200')
l = Listbox(a, width=40, height=10, selectmode=MULTIPLE)
l.insert(1, "B.SC CS")
l.insert(2, "BCA")
l.insert(3, "M.SC CS")
l.insert(4, "MCA")
l.insert(5, "B.SC IT")
l.insert(6, "M.SC IT")
l.insert(7, "MSC BI")
def process():
    for i in l.curselection():
        messagebox.showinfo("SELECTED ITEM",l.get(i))
l.pack()
b = Button(a, text='CLICK', command=process)
b.pack(padx=40,pady=5)
a.mainloop()