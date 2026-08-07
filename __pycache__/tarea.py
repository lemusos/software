import tkinter as tk
from tkinter import ttk
#--window desing objet-----
window = tk.Tk()
window.geometry("350x200")
window.title("Mi formulario de estudiante")

#---creating label nombre
label_nombre = tk.Label(window, text="Nombre:").grid(row=0, column=0)

#----creating entry objeto
txt_nombre=tk.Entry(window)
txt_nombre.grid(row=0, column=1)


tk.Label(window,text="CARRERAS").grid(row=1,column=0, padx=2, pady=2, sticky="w")

cmbColor=ttk.Combobox(
    window,
     values=["general","software","contador","agropecuario","no hago nada"] 
)


cmbColor.grid(row=2, column=0, padx=2, pady=2, sticky="w")


#----------------------
#adding a checkbox
#----------------------
acepto=0
chkAcepto=tk.Checkbutton(
 window,
 text="POSEE LA BECA",
 variable=acepto
)
chkAcepto.grid(row=3, column=0, padx=2, pady=2, sticky="w")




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

#boton
tk.Button(window, text="MOSTRAR DATOS").grid(row=6, column=0, padx=2, pady=2, sticky="w")

window.mainloop()



