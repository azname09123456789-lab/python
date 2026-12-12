import tkinter
from tkinter import messagebox as msg
import turtle
import random
reshte='0123456789'
def tolid_tasadofi():
 


 pass 




def tolid_adad():

 pass

def pakkardn():
  screen1=turtle.Screen()
  screen1.clearscreen()


window=tkinter.Tk()
window.title('تولید تصادفی')
tkinter.Label(window,text='تعداد رقم ').grid (row=1,column=0)
numEntrytedadzel=tkinter.Entry(window)
numEntrytedadzel.grid(row=1,column=1)
tkinter.Label(window,text=':عدد تصادفی تولید شده').grid (row=3,column=4)
adadtasadofi=tkinter.Label(window,text='')
adadtasadofi.grid (row=3,column=1)
tkinter.Label(window,text=':مجموعه ارقام').grid (row=4,column=4)
jamadad=tkinter.Label(window,text='')
jamadad.grid (row=3,column=1)

btn=tkinter.Button(window,text='تولید عدد ',command=tolid_adad)
btn.grid(row=2,column=1)
btn1=tkinter.Button(window,text='پاک کردن',command=pakkardn)
btn1.grid(row=2,column=2)

window. mainloop()