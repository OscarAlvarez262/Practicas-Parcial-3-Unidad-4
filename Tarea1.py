# ---------------------------
# Clase Principal de la ventana inicial
# Main window class
# ---------------------------
from tkinter import *
from tkinter import messagebox
class Principal():
    def __init__(self,master):
        # Guardar ventana principal / store main window
        self.ven= master
        self.ven.title('Tarea 1')
        # Configurar tamaño de la ventana centrada / Center the window on screen
        ancho = 160
        alto = 200
        pantalla_ancho = self.ven.winfo_screenwidth()   # ancho pantalla / screen width
        pantalla_alto = self.ven.winfo_screenheight()   # alto pantalla / screen height
        x = (pantalla_ancho // 2) - (ancho // 2)         # coord X centrada / centered X
        y = (pantalla_alto // 2) - (alto // 2)           # coord Y centrada / centered Y
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}") # aplicar tamaño y posición / apply geometry
    def inicio(self):
        # Campo de entrada para número / Entry field for number
        self.numero= Entry(self.ven)
        self.numero.place(x=20,y=50)
        # Etiqueta instructiva / Instruction label
        Label(self.ven,text="Ingresa un numero").place(x=25,y=20)
        # Botón para enviar el número / Button to send number
        Button(self.ven,text="Enviar",width=15,command=self.enviar).place(x=20,y=110)
        # Botón de cerrar / Close button
        Button(self.ven,text="Cerrar",width=15,fg='red',command=self.cerrar).place(x=20,y=160)   
    def cerrar(self):
        # Cerrar ventana / Close application
        master.destroy()
    def enviar(self):
        # Validar que el campo no esté vacío / Check that field is not empty
        if self.numero.get()=="":
            messagebox.showerror("Error","Ingresa un numero")
        else:
            try:
                # Convertir a entero / Convert to integer
                numero =int(self.numero.get())
                # Crear nueva ventana / Create new window
                otra =Toplevel(self.ven)
                # Ocultar la ventana principal / Hide main window
                self.ven.withdraw()
                # Abrir ventana 2 enviando el número / Open second window sending number
                ventanados(otra,self.ven,numero)
                # Limpiar entrada / Clear input
                self.numero.delete(0,END)
            except ValueError:
                # Error si no es número / Error if not a number
                messagebox.showerror("Error","No es un numero")
                self.numero.delete(0,END)
# -------------------------------------------------------
# Ventana 2: muestra una lista repetida según el número
# Window 2: shows a list repeated based on the entered number
# -------------------------------------------------------
class ventanados():
    def __init__(self, master, ven,numero):
        self.ven = ven       # referencia a ventana principal / reference to main window
        self.dos= master     # ventana secundaria / secondary window
        self.dos.title('Tarea 1:Lista')
        # Centrar ventana / Center window
        ancho = 250
        alto = 300
        pantalla_ancho = self.dos.winfo_screenwidth()
        pantalla_alto = self.dos.winfo_screenheight()
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.dos.geometry(f"{ancho}x{alto}+{x}+{y-100}")
        # Guardar número recibido / Save received number
        num=numero
        # Crear Listbox gris / Create gray Listbox
        self.lista = Listbox(self.dos, height=17, width=15, bg='grey',
                                activestyle="dotbox", fg="Black")
        self.lista.place(x=25, y=20)
        # Insertar número repetido "num" veces / Insert the number repeated "num" times
        for i in range(0,num):
            self.lista.insert(self.lista.size()+1,str(num))
        # Botón para volver / Button to return
        Button(self.dos,text="Cerrar",width=10,fg='red',command=self.volver).place(x=150,y=150)
    def volver(self):
        # Cerrar ventana actual y mostrar principal / Close current and show main
        self.dos.destroy()
        self.ven.deiconify()
# ---------------------------
# Llamar método principal
# Start program execution
# ---------------------------
if __name__=='__main__':
    master = Tk()                # Crear ventana principal / Create main window
    app = Principal(master)      # Crear objeto de la clase / Build class object
    app.inicio()                 # Ejecutar interfaz / Start UI
    master.mainloop()            # Iniciar ciclo / Main loop
