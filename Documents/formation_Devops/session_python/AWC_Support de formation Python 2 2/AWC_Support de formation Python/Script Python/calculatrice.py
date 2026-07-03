# -*- coding: utf-8 -*-
"""
Created on Fri Jul 26 11:35:39 2024

@author: sanas
"""

from tkinter import *
def button_click(item):
   
    global expression
    expression =str(item)
    y=x.get()
    x.set (y+expression )
def clear():
    y=x.get()[:-1]
    x.set(y)
   
   
def evaluate():
    global expression
    y=x.get()
  
    for i in range (len (y)) :
        if "+" in y:
            
            p=y.find("+")
            result = int(y[:p])+int(y[len(y)-p:])
        elif "*" in y :
          p=y.find("*")
          result = int(y[:p])*int(y[len(y)-p:])
        elif "-" in y:
            p=y.find("-")
            result = int(y[:p])-int(y[len(y)-p:])
        else:
           p=y.find("/")
           result = int(y[:p])/int(y[len(y)-p:])
      

        
    x.set(result)
  
fen = Tk()
fen.title("calculatrice")
fen.geometry("600x600")
fen.resizable(width=False,height=False)
x=StringVar()
E1 = Entry( fen , textvariable=x ,font=('Arial',40)).place(x=10,y=100)
B1= Button(fen , text ="1",font=('Arial',30),bg="orange",command=lambda:button_click("1")).place (x=100, y=390)
B2 = Button(fen , text ="2",font=('Arial',30),bg="orange",command=lambda:button_click("2")).place (x=160, y=390)
vr=StringVar()
B3 = Button(fen , text ="3",font=('Arial',30),bg="orange",command=lambda:button_click("3")).place (x=220, y=390)
vr=StringVar()
B4= Button(fen , text ="4",font=('Arial',30),bg="orange",command=lambda:button_click("4")).place (x=100, y=300)
vr=StringVar()
B5 = Button(fen , text ="5",font=('Arial',30),bg="orange",command=lambda:button_click("5")).place (x=160, y=300)
vr=StringVar()
B6= Button(fen , text ="6",font=('Arial',30),bg="orange",command=lambda:button_click("6")).place (x=220, y=300)
vr=StringVar()
B7 = Button(fen , text ="7",font=('Arial',30),bg="orange",command=lambda:button_click("7")).place (x=100, y=210)
vr=StringVar()
B8 = Button(fen , text ="8",font=('Arial',30),bg="orange",command=lambda:button_click("8")).place (x=160, y=210)
vr=StringVar()
B9 = Button(fen , text ="9",font=('Arial',30),bg="orange",command=lambda:button_click("9")).place (x=220, y=210)
vr=StringVar()
B0 = Button(fen , text ="0",font=('Arial',30),bg="orange",command=lambda:button_click("0")).place (x=160, y=480)
vr=StringVar()
B = Button(fen , text ="=",font=('Arial',30),bg="orange",command=lambda:evaluate()).place (x=100, y=480)
vr=StringVar()
B = Button(fen , text =".",font=('Arial',30),bg="orange",command=lambda:button_click(".")).place (x=220, y=480)
vr=StringVar()
B = Button(fen , text ="+",font=('Arial',30),bg="orange",command=lambda:button_click("+")).place (x=280, y=210)
vr=StringVar()
B = Button(fen , text ="-",font=('Arial',30),bg="orange",command=lambda:button_click("-")).place (x=280, y=300)
vr=StringVar()
B = Button(fen , text ="/",font=('Arial',30),bg="orange",command=lambda:button_click("/")).place (x=280, y=390)
vr=StringVar()
B = Button(fen , text ="*",font=('Arial',30),bg="orange",command=lambda:button_click("*")).place (x=280, y=480)
vr=StringVar()
B = Button(fen , text ="c",font=('Arial',30),bg="orange",command=lambda:clear()).place (x=340, y=210)
vr=StringVar()


fen.mainloop()
