import tkinter as tk
root = tk.Tk()
root.geometry('300x500')
root.title ("simple GUI application on python")


def close():
    root.destroy()

greetingLabel = tk.Label(root, text="Hi, Welcome to GUI in Python")

def hi():
    greetingLabel.config( font=('Times', 10), background="green")
    greetingLabel.place(x = 70, y = 20)

def numRange():
    for x in range(1, 11):
        tk.Label(root, text=str(x)).place(x = 70, y = 120 + x * 30 )

tk.Button(root, text="Click Me", command=hi).place(x= 70, y= 50)
tk.Button(root, text = "Close", command= close).place(x=200, y=50)
tk.Button(root, text="DisplayNum", command=numRange).place(x= 70, y=100)

root.mainloop()