import tkinter
from tkinter import ttk

f = tkinter.Tk()
#? ضبط حجم وموفع الفورم
a = 700
b = 500
x_screen = f.winfo_screenwidth()
y_screen = f.winfo_screenheight()
x = (x_screen - a) / 2
y = (y_screen - b) / 2

f.geometry("%dx%d+%d+%d" % (a, b, x, y))
f.update()

#? انشاء عنوان النافذه
f.title("Welcome  !")
f.config(background="#FFF8EE")

lblh = ttk.Label(f, text="Grain & Feed Store ")
lblh.config(
    background="#FFF8EE", foreground="#2E7D32", font=("impact", 20)
)  # لو غيرت الون هعمل padding
lblh.pack()
#! --------------------------------------------

f.mainloop()
