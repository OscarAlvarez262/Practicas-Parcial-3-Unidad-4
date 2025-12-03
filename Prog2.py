from tkinter import *
from tkinter import messagebox
import sqlite3 
from tkinter import ttk
import tkinter as tk

# Crear la base de datos y tabla si no existen / Create database and table if they don't exist
def CrearBaseDatos():
    con =sqlite3.connect("Usuarios.db")  # Conexión a SQLite / SQLite connection
    cursor = con.cursor()
    # Crear tabla / Create table
    cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(id INTEGER PRIMARY KEY AUTOINCREMENT,usuario TEXT NOT NULL,password TEXT NOT NULL)""")
    
    # Verificar si existe el usuario admin / Check if admin user exists
    cursor.execute("SELECT * FROM usuarios WHERE usuario= 'admin'")
    if not cursor.fetchone():  # Si no existe / If not exists
        cursor.execute("INSERT INTO usuarios (usuario,password)VALUES (?,?)",("admin","12345"))
    con.commit()
    con.close()

class principal():
    def __init__(self, master):
        self.ven= master
        self.ven.title('Practica 2')  # Título ventana / Window title
        
        # Dimensiones ventana / Window dimensions
        ancho = 300
        alto = 200
        
        # Obtener resolución pantalla / Get screen resolution
        pantalla_ancho = self.ven.winfo_screenwidth()
        pantalla_alto = self.ven.winfo_screenheight()
        # Posicionar en el centro / Center on screen
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")
        
        
    def inicio(self):
        # Entradas usuario y contraseña / Username & password inputs
        self.usuario = Entry(self.ven)
        self.clave = Entry(self.ven,show="*")
        self.usuario.place(x=90,y=40)
        self.clave.place(x=90,y=110)
        # Etiquetas / Labels
        Label(self.ven,text="Usuario").place(x=125,y=15)
        Label(self.ven,text="Contraseña").place(x=120,y=80)
        # Botones / Buttons
        Button(self.ven,text="Validar",width=15,command=self.enviar).place(x=20,y=160)
        Button(self.ven,text="Cerrar",width=15,command=self.cerrar,fg="red").place(x=150,y=160)
        
    def enviar(self):
        # Obtener entradas / Get entries
        usuario= self.usuario.get()
        clave= self.clave.get()
        # Validar usuario en la base de datos / Validate user in database
        con =sqlite3.connect("Usuarios.db")
        cursor = con.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE usuario=? and password=?",(usuario,clave))
        resultado = cursor.fetchone()
        con.close()
        if resultado:
            # Ocultar ventana e ir a la siguiente / Hide window and open next
            self.ven.withdraw()
            otra =Toplevel(self.ven)
            ventanados(otra,self.ven,usuario)
            self.usuario.delete(0,END)
            self.clave.delete(0,END)
        else:
            # Credenciales incorrectas / Incorrect credentials
            messagebox.showerror("Error","Usuario o contraseña incorrectos")
            self.usuario.delete(0,END)
            self.clave.delete(0,END)
    def cerrar(self):
        self.ven.destroy()  # Cerrar programa / Close program

class ventanados():
    def __init__(self, master, ven,u):
        # Datos de usuario actual / Current user data
        self.usuario = u
        self.ven = ven
        self.dos= master
        self.dos.title('Practica 2')
        # Dimensiones ventana / Window size
        ancho = 500
        alto = 300
        pantalla_ancho = self.dos.winfo_screenwidth()
        pantalla_alto = self.dos.winfo_screenheight()
        # Posicionar al centro / Center window
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.dos.geometry(f"{ancho}x{alto}+{x}+{y-100}")
        # Mostrar usuario / Display logged user
        self.user =Label(self.dos,text="usuario")
        self.user.place(x=400,y=5)
        self.mostrar()          # Mostrar formulario / Show form
        self.mostrarTabla()     # Mostrar tabla usuarios / Show users table
        # Crear barra de menús / Create menu bar
        self.menus= tk.Menu(self.dos)
        self.dos.config(menu=self.menus)
        # Menu Archivo / File menu
        self.archivo = tk.Menu(self.menus,tearoff=0)
        self.archivo.add_command(label="Agregar",command=self.creausuario)
        self.indexAgregar= self.archivo.index("end")
        self.archivo.add_command(label="Modificar",command=self.modificarusuario)
        self.indexModificar= self.archivo.index("end")
        self.archivo.add_command(label="Eliminar",command=self.eliminarusuario)
        self.indexEliminar= self.archivo.index("end")
        self.archivo.add_command(label="Salir",command=self.salir)
        self.menus.add_cascade(label="Archivo",menu=self.archivo)
        self.index=-1
        self.roles()   # Aplicar permisos por rol / Apply permissions by role
        
    def roles(self):
        # Configurar permisos según usuario / Permission settings by role
        if self.usuario=="admin":
            self.archivo.entryconfig(self.indexAgregar,state="normal")
            self.archivo.entryconfig(self.indexEliminar,state="normal")
            self.archivo.entryconfig(self.indexModificar,state="normal")
        elif self.usuario=="supervisor"or self.usuario=="Supervisor":
            self.archivo.entryconfig(self.indexAgregar,state="normal")
            self.archivo.entryconfig(self.indexEliminar,state="disable")
            self.archivo.entryconfig(self.indexModificar,state="disable")
        elif self.usuario=="encargado"or self.usuario=="Encargado":
            self.archivo.entryconfig(self.indexAgregar,state="disable")
            self.archivo.entryconfig(self.indexEliminar,state="normal")
            self.archivo.entryconfig(self.indexModificar,state="disable")

    def creausuario(self):
        # Validación campos / Field validation
        if len(self.nuser.get()) !=0 and len(self.npass.get())!=0:
            con =sqlite3.connect("Usuarios.db")
            cursor = con.cursor()
            cursor.execute("INSERT INTO usuarios (usuario,password)VALUES (?,?)",(self.nuser.get(),self.npass.get()))
            con.commit()
            con.close()
            self.actualizartabla()  # Refrescar tabla / Refresh table
            self.borrardatos("usuario creado correctamente")
        else:
            messagebox.showerror("Error","Faltan datos")
    def actualizartabla(self):
        # Limpiar tabla y volver a cargar / Clear and reload table
        for i in self.tabla.get_children():
            self.tabla.delete(i)
        self.mostrarTabla()

    def Seleccionfila(self,event):
        # Seleccionar fila de tabla / Select table row
        try:
            self.index=self.tabla.selection()[0]
        except:
            return
        valores=self.tabla.item(self.index,"values")
        self.nuser.delete(0,END)
        self.npass.delete(0,END)
        self.borrardatos()
        self.nuser.insert(0,valores[1])
        self.npass.insert(0,valores[2])

    def modificarusuario(self):
        # Modificar usuario seleccionado / Modify selected user
        try:
            self.index=self.tabla.selection()[0]
        except:
            messagebox.showerror("Error","Elige una fila")
            return
        valores=self.tabla.item(self.index,"values")
        id= valores[0]
        if len(self.nuser.get())!=0 and len(self.npass.get())!=0:
            u= self.nuser.get()
            p = self.npass.get()
            con =sqlite3.connect("Usuarios.db")
            cursor = con.cursor()
            cursor.execute("UPDATE  usuarios SET usuario=?,password=? WHERE id =?",(u,p,id))
            con.commit()
            con.close()
            self.actualizartabla()
            self.borrardatos("Datos actualizados correctamente")
            self.index=-1
    def borrardatos(self,mensaje):
        # Limpiar campos y mostrar mensaje / Clear fields and show message
        self.nuser.delete(0,END)
        self.npass.delete(0,END)
        messagebox.showinfo("Correcto",mensaje)

    def eliminarusuario(self):
        # Eliminar usuario / Delete user
        try:
            self.index=self.tabla.selection()[0]
            valores=self.tabla.item(self.index,"values")
            id= valores[0]
            usuario= valores[1]
            # Evitar auto-eliminación / Avoid self-deletion
            if usuario ==self.usuario:
                messagebox.showerror("Error","No te puedes eliminar a ti mismo")
            else:
                con =sqlite3.connect("Usuarios.db")
                cursor = con.cursor()
                cursor.execute("DELETE FROM usuarios WHERE id =?",(id,))
                con.commit()
                con.close()

                self.actualizartabla()
                self.borrardatos("usuario eliminado correctamente")
                self.index=-1
        except:
            messagebox.showerror("Error","Elige una fila")

    def salir(self):
        # Cerrar ventanas / Close windows
        self.dos.destroy()
        self.ven.destroy()
    def mostrarTabla(self):
        # Cargar datos en la tabla / Load data into table
        con =sqlite3.connect("Usuarios.db")
        cursor = con.cursor()
        cursor.execute("SELECT * FROM usuarios")
        for i in cursor.fetchall():
            self.tabla.insert("",END,values=i)
        con.close()

    def mostrar(self):
        # Entradas de usuario y contraseña / Input fields
        Label(self.dos,text="Escribe el usuario").place(x=10,y=10)
        self.nuser=Entry(self.dos)
        self.nuser.place(x=10,y=30)
        Label(self.dos,text="Escribe el password").place(x=150,y=10)
        self.npass=Entry(self.dos)
        self.npass.place(x=150,y=30)
        # Mostrar usuario actual / Show logged user
        self.user.config(text=f'"BIENVENIDO \n {str(self.usuario).upper()}"')
        # Configurar tabla usuarios / Configure users table
        columnas = ("ID", "USUARIO", "PASSWORD")
        self.tabla = ttk.Treeview(self.dos, columns=columnas, show="headings")
        self.tabla.place(x=10, y=90, width=350, height=190)
        # Encabezados / Headers
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=80)
        # Scrollbars
        scrolly = ttk.Scrollbar(self.dos, orient="vertical", command=self.tabla.yview)
        scrollx = ttk.Scrollbar(self.dos, orient="horizontal", command=self.tabla.xview)
        self.tabla.configure(yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrolly.place(x=360, y=90, height=190)
        scrollx.place(x=10, y=280, width=350)
        # Evento al seleccionar una fila / Row selection event
        self.tabla.bind("<<TreeviewSelect>>",self.Seleccionfila)

if  __name__=='__main__':
    CrearBaseDatos()  # Crear base de datos al iniciar / Create database at start
    master = Tk()
    app = principal(master)
    app.inicio()
    master.mainloop()
