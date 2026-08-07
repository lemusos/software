import tkinter as tk
from tkinter import ttk

#------------------
# setting teh windows
#------------------
window=tk.Tk()
window.title("working with widgets")
window.geometry("350x200")
window.resizable(False,False)


#----------------------
#title label
#----------------------

tk.Label(window,text="Adding widgets").grid(row=0,column=0, padx=2, pady=2, sticky="w")

cmbColor=ttk.Combobox(
    window,
     values=["verde","amarillo","azul","violeta","rojo"] 
)


cmbColor.grid(row=1, column=0, padx=2, pady=2, sticky="w")










tk.Label(window,text="Adding widgets").grid(row=0,column=0, padx=2, pady=2, sticky="w")


cmbColor=ttk.Combobox(
    window,
     values=["sesori","estanzuela",
             "granada","el triunfo","san miguel",
             "la libertad","ahachapan","sonsonate",
             "la paz","santa ana","chalatenango",
             "morazan","la union"]
)


cmbColor.grid(row=2, column=0, padx=2, pady=2, sticky="w")

#----------------------
#adding a checkbox
#----------------------
acepto=0
chkAcepto=tk.Checkbutton(
 window,
 text="ACEPTO LAS CONDICIONES",
 variable=acepto
)
chkAcepto.grid(row=3, column=0, padx=2, pady=2, sticky="w")



#----------------------
#radiobutton
#----------------------
genero=""
rdbMasculino=tk.Radiobutton(
  
   window,
  text="Masculino",
  variable=genero,
  value="M"
  
)
  

rdbMasculino.grid(row=4, column=0, padx=2, pady=2, sticky="w")



#----------------------
#radiobutton
#----------------------
genero=""
rdbMasculino=tk.Radiobutton(
  
   window,
  text="Femenino",
  variable=genero,
  value="F"
  
)
  

rdbMasculino.grid(row=5, column=0, padx=2, pady=2, sticky="w")









window.mainloop()
