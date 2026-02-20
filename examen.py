class Producto:
    def __init__ (self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        
        
    def mostrar_info(self):
        print ("Nombre: ", self.nombre)
        print ("Precio: ", self.precio)
        print ("Cantidad: ", self.cantidad)
        print ("Valor total: ", self.valor_total())
        print("----------------------------")
    
    def valor_total(self):
        return self.precio * self.cantidad
    
productos = []
    
def agregar_producto():
    nombre = input("ingresar el nombre del producto: ")
    precio = float(input("ingrese el precio: "))
    cantidad = int(input("ingrese la cantidad: "))
    
    
    nuevo_producto =Producto(nombre, precio, cantidad) 
    productos.append(nuevo_producto)
    
    print("Producto agregado correctamente... ")
    
def mostrar_productos():
    if len(productos) == 0:
        print("No hay productos registrados  ")
    else:
        print("===== LISTA DE PRODUCTOS =====")
        for producto in productos:
            producto.mostrar_info()
        
while True:
    print("===== MENÚ =====")
    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Salir")
        
    opcion = input("Seleccionar una opcion")
    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        mostrar_productos()
    elif opcion == "3":
        print("Saliendo....")
        break
    else:
        print("Error")