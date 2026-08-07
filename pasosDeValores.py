import tkinter as tk
from tkinter import messagebox

#------------------------------
#creating the window object
#------------------------------

w=tk.Tk()

w.title("GETTING DATA FROM GUI CONTROLS")
w.geometry("400x260")
w.resizable(False, False)

#------------------------------
#window title object
#------------------------------

lbl_title=tk.Label(
   w,
   text="GETTING DATA FROM GUI CONTROLS",
   anchor="w",
    width=25
  )

lbl_title.grid(row=0, column=0, padx=10, pady=2, sticky="w")

#------------------------------
#function get data
#------------------------------

def showData():
    name=txt_name.get()
    age=txt_age.get()

    messagebox.showinfo("warning","data:"+name+" "+age)













#------------------------------
#name widget and property
#------------------------------

lbl_name=tk.Label(
   w,
   text="TYPE YOUR NAME:",
   anchor="w",
  
  )

lbl_name.grid(row=1, column=0, padx=10, pady=5, sticky="w")

txt_name=tk.Entry(w, width=25)
txt_name.grid(row=1, column=1, padx=10, pady=5, sticky="w")


#------------------------------
#age widget and property
#------------------------------
lbl_age=tk.Label(
    w,
    text="TYPE YOUR AGE:",
    anchor="w",
 
).grid(row=2, column=0, padx=10, pady=5, sticky="w")

txt_age=tk.Entry(w, width=25)
txt_age.grid(row=2, column=1, padx=10, pady=5, sticky="w")



#------------------------------
#botones de comandos
#------------------------------

btn=getdata=tk.Button(
    w,
    text="SHOW DATA",
   width=25,
   command=showData

   
).grid(row=3, column=0, padx=10, pady=5, sticky="w")


#------------------------------
#botones de comandos
#------------------------------

btn=close=tk.Button(
    w,
    text="CLOSE WINDOW",
   width=23,
   command=w.destroy
).grid(row=3, column=1, padx=10, pady=5, sticky="w")






w.mainloop()

