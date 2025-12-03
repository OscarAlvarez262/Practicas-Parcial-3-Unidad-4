from tkinter import *
from tkinter import messagebox

# Clase principal de la ventana
# Main window class
class principal():
    def __init__(self, master):
        self.ven= master
        self.ven.title('Practica 1, parcial 3')  # Título de la ventana / Window title
        # Tamaño de la ventana / Window size
        ancho = 160
        alto = 200
        # Obtener dimensiones de la pantalla / Get screen size
        pantalla_ancho = self.ven.winfo_screenwidth()
        pantalla_alto = self.ven.winfo_screenheight()
        # Calcular posición centrada / Calculate centered position
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        # Posicionar ventana / Set window position
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")
        
    def inicio(self):
        # Entradas de texto / Input fields
        self.n1 = Entry(self.ven)
        self.n2 = Entry(self.ven)
        self.n1.place(x=20,y=30)
        self.n2.place(x=20,y=100)
        # Etiquetas / Labels
        Label(self.ven,text="Escribe un numero").place(x=20,y=5)
        Label(self.ven,text="Escribe un numero").place(x=20,y=70)
        # Botón enviar / Submit button
        Button(self.ven,text="Enviar",width=15,command=self.enviar).place(x=20,y=130)
        # Botón cerrar / Close button
        Button(self.ven,text="Cerrar",width=15,command=self.cerrar).place(x=20,y=160)
        
    def enviar(self):
        # Intentar convertir datos a entero / Try converting inputs to integers
        try:
            n1 = int(self.n1.get())
            n2 = int(self.n2.get())
            # Ocultar ventana principal / Hide main window
            self.ven.withdraw()
            # Crear ventana secundaria / Create second window
            otra =Toplevel(self.ven)
            ventanados(otra,self.ven,n1,n2)
            # Limpiar entradas / Clear inputs
            self.n1.delete(0,END)
            self.n2.delete(0,END)
        except ValueError:
            # Error si no son números / Error if inputs are not numbers
            messagebox.showerror("Error","Ingrese solo numeros enteros")
            self.n1.delete(0,END)
            self.n2.delete(0,END)

    def cerrar(self):
        # Cerrar programa / Close program
        self.ven.destroy()

# Clase de la segunda ventana / Second window class
class ventanados():
    def __init__(self, master, ven,n1,n2):
        self.dos= master
        self.dos.title('ventana 2')  # Título / Title
        # Tamaño ventana / Window size
        ancho = 160
        alto = 200
        # Medidas de pantalla / Screen size
        pantalla_ancho = self.dos.winfo_screenwidth()
        pantalla_alto = self.dos.winfo_screenheight()
        # Posición centrada / Center position
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.dos.geometry(f"{ancho}x{alto}+{x}+{y-100}")
        # Texto inicial / Initial text
        self.resultado=Label(self.dos,text="Hola mundo").place(x=50,y=10)
        # Botón regresar / Return button
        Button(self.dos,text="Regresar",width=15,command=self.regresar).place(x=25,y=100)
        # Referencia a ventana principal / Reference to main window
        self.ven = ven
        # Botón sumar / Sum button
        Button(self.dos,text="Sumar",width=15,command=self.sumar).place(x=25,y=50)
        # Guardar números / Save numbers
        self.a = n1
        self.b = n2
    def sumar(self):
        # Mostrar suma en mensaje / Show sum in messagebox
        messagebox.showinfo("Suma",f'La suma es {self.a+self.b}')
    def regresar(self):
        # Cerrar esta ventana y mostrar la principal / Close this window and show main
        self.dos.destroy()
        self.ven.deiconify()

# Punto de entrada del programa / Program entry point
if  __name__=='__main__':
    master = Tk()
    app = principal(master)
    app.inicio()
    master.mainloop()
