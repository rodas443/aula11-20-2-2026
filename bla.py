import tkinter as tk#
from random import randint
def teste():
    x=randint(1,20)
    print(x)
root=tk.Tk()
root.title("hello")#
root.geometry("500x300+200+200")#
root.resizable(False, False)

button=tk.Button(root,text="Clique aqui",command=teste)
button.place(x=250, y=100)

lb=tk.Label(root,text="Carrega no botão para veres o que acontece")
lb.place(x=160, y=60)
root.mainloop()