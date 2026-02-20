import tkinter as tk#

from tkinter import *
roxo="#ffccff"
verde="#169844"
ciano="#66b3ff"
vermelho="#cc0000"
bronzeado="#994d00"
branco="#ffffff"
def verde():
    root.config(bg="#169844")
def ciano():
    root.config(bg="#66b3ff")
def vermelho():
    root.config(bg="#cc0000")
def branco():
    root.config(bg="#ffffff")
def bronzeado():
    root.config(bg="#994d00")
root=tk.Tk()#criar uma janela
root.title("hello")#nome da janela
root.geometry("500x300+200+200")#tamanho e posição
root.resizable(False, False)#janelamuda de posição ou não

button=tk.Button(root,text="verde",command=verde,fg="#66b3ff",bg="#ffccff",font=("Arial",14,"bold"))
button.place(x=125, y=75)


button=tk.Button(root,text="bronzeado",command=bronzeado,fg="#66b3ff",bg="#ffccff",font=("Arial",14,"bold"))
button.place(x=325, y=75)


button=tk.Button(root,text="vermelho",command=vermelho,fg="#66b3ff",bg="#ffccff",font=("Arial",14,"bold"))
button.place(x=325, y=175)


button=tk.Button(root,text="voltar ao inicio",command=branco,fg="#66b3ff",bg="#ffccff",font=("Arial",14,"bold"))
button.place(x=200, y=120)


button=tk.Button(root,text="ciano",command=ciano ,fg="#66b3ff",bg="#ffccff",font=("Arial",14,"bold"))
button.place(x=125, y=175)



root.mainloop()