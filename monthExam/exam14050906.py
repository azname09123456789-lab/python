import random
import tkinter as tk
from tkinter import messagebox as msg

reshte = "0123456789"

def tolid_tasadofi():

    tedad = int(numEntrytedadadad.get())

    if tedad <= 0:
        return []

    list1 = []

# کد زیر برای دریافت  زقم اول که غیر صفر است میباشد    
    list1.append(random.choice("123456789"))

#در فور زیر  زیر رقم اول را حذف کرده و اعداد بعدی را از خود رشته  وارد میکند
    for i in range(tedad - 1):
        list1.append(random.choice(reshte))

    return list1
  
  
def tolid_adad():
    list2 = tolid_tasadofi()
    str1=""
    for num in list2:
        str1+=str(num)
    adadtasadofi.config(text=str1)

    jam = 0
    for j in list2:
        jam += int(j)
    jamadad.config(text=str(jam))
  

def pack_kardn():
  numEntrytedadadad.delete(0,tk.END)
  adadtasadofi.config(text="")
  jamadad.config(text="")

window1= tk.Tk()
window1.title("تولید تصادفی")
window1.geometry("500x400")

tk.Label(window1, text="تعداد رقم ").grid(row=1, column=0)
numEntrytedadadad = tk.Entry(window1)
numEntrytedadadad.grid(row=1, column=1)

tk.Label(window1, text=":عدد تصادفی تولید شده").grid(row=3, column=4)
adadtasadofi = tk.Label(window1, text="")
adadtasadofi.grid(row=3, column=1)

tk.Label(window1, text=":مجموعه ارقام").grid(row=4, column=4)
jamadad = tk.Label(window1, text="")
jamadad.grid(row=4, column=1)

btn = tk.Button(window1, text="تولید عدد ", command=tolid_adad)
btn.grid(row=2, column=1)

btn1 = tk.Button(window1, text="پاک کردن", command=pack_kardn)
btn1.grid(row=2, column=2)

window1.mainloop()