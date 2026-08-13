from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
a = Tk()
progress = Progressbar(a, orient = HORIZONTAL,
        length = 1000, mode = 'determinate')
def prog():
    import time
    progress['value'] = 10
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 20
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 30
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 40
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 50
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 60
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 70
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 80
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 90
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 10
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 20
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 30
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 40
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 50
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 60
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 70
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 80
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 90
    a.update_idletasks()
    time.sleep(1)
    progress['value'] = 100
    messagebox.showinfo("Result","THE PROCESS COMPLETED SUCCESSFULY '') ")
progress.pack(pady = 10)
Button(a, text = 'Start', command = prog).pack(pady = 10)
a.mainloop()