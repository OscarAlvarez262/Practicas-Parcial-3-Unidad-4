# ---------------------------------------------
# Importaciones necesarias / Required imports
# ---------------------------------------------
from tkinter import *
from tkinter import messagebox
import sqlite3
from tkinter import ttk 
from tkinter import Tk
import random
# ---------------------------------------------------------
# Crear base de datos y tablas si no existen
# Create database and tables if they do not exist
# ---------------------------------------------------------
def crearbasedatos():
    con= sqlite3.connect("tienda.db")
    cursor=con.cursor()
    # Tabla de productos / Products table
    cursor.execute("""CREATE TABLE IF NOT EXISTS Productos(
                Id INTEGER PRIMARY KEY AUTOINCREMENT,
                Codigo TEXT NOT  NULL,
                Producto TEXT NOT NULL,
                Precio REAL NOT NULL)""")
    # Tabla del almacén / Warehouse table
    cursor.execute("""CREATE TABLE IF NOT EXISTS Almacen(
                Id INTEGER PRIMARY KEY AUTOINCREMENT,
                CodigoProducto TEXT NOT  NULL,
                Stock INTEGER NOT NULL,
                Descripcion TEXT NOT NULL)""")
    con.commit()
    con.close()
# ---------------------------------------------------------
# Clase principal del programa / Main program window class
# ---------------------------------------------------------
class Principal():
    def __init__(self, master):
        
        # Configuración de ventana / Window setup
        self.ven= master
        self.ven.title('Programa 3')
        # Dimensiones y centrado / Size and centering
        ancho = 600
        alto = 350
        pantalla_ancho = self.ven.winfo_screenwidth()
        pantalla_alto = self.ven.winfo_screenheight()
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")
        # Índice seleccionado / Selected index
        self.index=-1
    def inicio(self):
        # Etiqueta principal / Main label
        self.us=Label(self.ven,text=f'CRUD DE PRODUCTOS')
        self.us.place(x=230,y=10)
        # Campos de entrada / Input fields
        Label(self.ven,text="Producto").place(x=10,y=30)
        self.Producto=Entry(self.ven)
        self.Producto.place(x=10,y=50)
        Label(self.ven,text="Descripcion").place(x=140,y=30)
        self.Descripcion=Entry(self.ven)
        self.Descripcion.place(x=140,y=50)
        Label(self.ven,text="Precio").place(x=270,y=30)
        self.Precio=Entry(self.ven)
        self.Precio.place(x=270,y=50)
        Label(self.ven,text="Cantidad").place(x=400,y=30)
        self.stock=Entry(self.ven)
        self.stock.place(x=400,y=50)
        # Configurar tabla Treeview / Setup Treeview table
        columnas = ("ID", "CODIGO", "PRODUCTO","DESCRIPCION","PRECIO","STOCK")
        self.tabla = ttk.Treeview(self.ven, columns=columnas, show="headings")
        self.tabla.place(x=10, y=90, width=550, height=190)
        # Encabezados / Column headers
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center", width=90)
        # Scrollbars
        scrolly = ttk.Scrollbar(self.ven, orient="vertical", command=self.tabla.yview)
        scrollx = ttk.Scrollbar(self.ven, orient="horizontal", command=self.tabla.xview)
        self.tabla.configure(yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrolly.place(x=550, y=90, height=190)
        scrollx.place(x=10, y=280, width=350)
        # Evento al seleccionar una fila / Event on selecting row
        self.tabla.bind("<<TreeviewSelect>>",self.Seleccionfila)
        # Botones CRUD / CRUD buttons
        self.agregar=Button(self.ven,text="Agregar",state="normal",command=self.agregarProducto)
        self.agregar.place(x=10,y=305,width=100,height=30)
        self.modificar=Button(self.ven,text="Modificar",state="disabled",command=self.ModificarProducto)
        self.modificar.place(x=120,y=305,width=100,height=30)
        self.eliminar=Button(self.ven,text="Eliminar",state="disabled",fg="red",command=self.EliminarProducto)
        self.eliminar.place(x=240,y=305,width=100,height=30)
        # Mostrar datos en tabla / Show data in table
        self.mostrardatos()
    # -----------------------------------------------------
    # Modificar registro seleccionado / Modify selected row
    # -----------------------------------------------------
    def ModificarProducto(self):
        try:
            self.index=self.tabla.selection()[0]
        except:
            return
        p =self.Producto.get()
        pr=self.Precio.get()
        d=self.Descripcion.get()
        s=self.stock.get()
        valores=self.tabla.item(self.index,"values")
        id = valores[0]
        # Validar campos / Validate fields
        if len(p)!=0 and len(pr)!=0 and len(d)!=0 and len(s)!=0:
            codigo = p[:2].upper()+ str(random.randint(0,100))+d[0].upper() 
            con= sqlite3.connect("tienda.db")
            cursor=con.cursor()
            # Actualizar tablas / Update tables
            cursor.execute("UPDATE  Productos SET Codigo=?,Producto=?,Precio=? WHERE id =?",(codigo,p,pr,id))
            cursor.execute("UPDATE  Almacen SET CodigoProducto=?,Stock=?,Descripcion=? WHERE id =?",(codigo,s,d,id))
            con.commit()
            con.close()
            self.LimpiarCajas()
            self.actualizartabla()
            # Ajustar botones / Adjust buttons state
            self.agregar.config(state="normal")
            self.modificar.config(state="disabled")
            self.eliminar.config(state="disabled")
        else:
            messagebox.showerror("Error","Faltan datos")
    # ---------------------------------------------------
    # Cargar datos en cajas al seleccionar fila
    # Load row data when clicking row
    # ---------------------------------------------------
    def Seleccionfila(self,event):
        self.LimpiarCajas()
        try:
            self.index=self.tabla.selection()[0]
        except:
            return
        valores=self.tabla.item(self.index,"values")
        # Insertar datos en campos / Fill input fields
        self.Producto.insert(0,valores[2])
        self.Precio.insert(0,valores[4])
        self.Descripcion.insert(0,valores[3])
        self.stock.insert(0,valores[5])
        # Cambiar botones / Change button states
        self.agregar.config(state="disabled")
        self.modificar.config(state="normal")
        self.eliminar.config(state="normal")
    # ---------------------------------------------------
    # Eliminar registro / Delete record
    # ---------------------------------------------------
    def EliminarProducto(self):
        try:
            self.index=self.tabla.selection()[0]
        except:
            return
        valores=self.tabla.item(self.index,"values")
        id = valores[0]
        con= sqlite3.connect("tienda.db")
        cursor=con.cursor()
        # Eliminar en ambas tablas / Delete from both tables
        cursor.execute("DELETE FROM Productos WHERE Id =?",(id))
        cursor.execute("DELETE FROM Almacen WHERE Id =?",(id))
        con.commit()
        con.close()
        self.actualizartabla()
        self.LimpiarCajas()
        self.agregar.config(state="normal")
        self.modificar.config(state="disabled")
        self.eliminar.config(state="disabled")
    # ---------------------------------------------------
    # Mostrar datos de BD en la tabla / Load DB into table
    # ---------------------------------------------------
    def mostrardatos(self):
        con= sqlite3.connect("tienda.db")
        cursor=con.cursor()
        cursor.execute("""
                SELECT Productos.Id,
                    Productos.Codigo,
                    Productos.Producto,
                    Almacen.Descripcion,
                    Productos.Precio,
                    Almacen.Stock
                    FROM Productos
                    INNER JOIN Almacen 
                    ON Productos.Codigo = Almacen.CodigoProducto
                """
                )
        # Insertar datos en tabla / Insert into Treeview
        for i in cursor.fetchall():
            self.tabla.insert("",END,values=i)
        con.commit()
        con.close()
    # ---------------------------------------------------
    # Limpiar cajas de texto / Clear input boxes
    # ---------------------------------------------------
    def LimpiarCajas(self):
        self.Producto.delete(0,END)
        self.Precio.delete(0,END)
        self.Descripcion.delete(0,END)
        self.stock.delete(0,END)
    # ---------------------------------------------------
    # Actualizar tabla / Refresh table
    # ---------------------------------------------------
    def actualizartabla(self):
        for i in self.tabla.get_children():
            self.tabla.delete(i)
        self.mostrardatos()
    # ---------------------------------------------------
    # Verificar si el producto ya existe / Check duplicate
    # ---------------------------------------------------
    def verificar(self):
        s = self.stock.get()
        p =self.Producto.get()
        d = self.Descripcion.get()
        pr= self.Precio.get()
        if len(p)!=0 and len(s)!=0 and len(d)!=0  and len(pr)!=0 :
            con= sqlite3.connect("tienda.db")
            cursor=con.cursor()
            cursor.execute("SELECT Producto FROM Productos WHERE Producto = ?",(p,))
            resultado = cursor.fetchone()
            con.commit()
            cursor.close()
            # True si NO existe / True if NOT exists
            if not resultado:
                return True
            else:
                return False
    # ---------------------------------------------------
    # Agregar producto nuevo o actualizar si existe
    # Add new product or update if it already exists
    # ---------------------------------------------------
    def agregarProducto(self):
        if self.verificar():
            # Producto no existe / Product does NOT exist
            id = self.verificar()
            p =self.Producto.get()
            pr=self.Precio.get()
            d=self.Descripcion.get()
            s=self.stock.get()
            valores=self.tabla.item(self.index,"values")
            id = valores[0]
            if len(p)!=0 and len(pr)!=0 and len(d)!=0 and len(s)!=0:
                con= sqlite3.connect("tienda.db")
                cursor=con.cursor()
                # Actualizar si existe / Update if exists
                cursor.execute("UPDATE  Productos SET Precio=? WHERE Producto=?",(pr,p))
                cursor.execute("UPDATE  Almacen SET Stock=?,Descripcion=? WHERE Descripcion =?",(s,d))
                con.commit()
                con.close()
                self.LimpiarCajas()
                self.actualizartabla()
                self.agregar.config(state="normal")
                self.modificar.config(state="disabled")
                self.eliminar.config(state="disabled")
        else:
            # Producto NO existe → Insertar nuevo / Product does NOT exist → Insert
            prf=0.0
            st=0
            codigo= ""
            s = self.stock.get()
            p = self.Producto.get()
            d = self.Descripcion.get()
            pr= self.Precio.get()
            st= int(s)
            prf= float(pr)
            if len(p)!=0 and len(s)!=0 and len(d)!=0  and len(pr)!=0 :
                
                # Generar código / Generate code
                codigo = p[:2].upper()+ str(random.randint(0,100))+d[0].upper()
                con= sqlite3.connect("tienda.db")
                cursor=con.cursor()
                # Insertar en tablas / Insert into tables
                cursor.execute("INSERT INTO Productos (Codigo,Producto,Precio)VALUES (?,?,?)",(codigo,p,prf))
                cursor.execute("INSERT INTO Almacen (CodigoProducto,Stock,Descripcion)VALUES (?,?,?)",(codigo,st,d))
                con.commit()
                con.close()
                self.LimpiarCajas()
                self.actualizartabla()
            else:
                messagebox.showerror("Error","Faltan datos")


# ---------------------------------------------------
# Ejecutar programa / Run program
# ---------------------------------------------------
if __name__=="__main__":
    crearbasedatos()
    master = Tk()
    app = Principal(master)
    app.inicio()
    master.mainloop()
