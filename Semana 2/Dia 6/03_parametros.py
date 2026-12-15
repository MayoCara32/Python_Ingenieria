def mostrar_datos(nombre, cantidad):
    print(nombre, cantidad)


mostrar_datos("Lote A", 20)
mostrar_datos(cantidad=35, nombre="Lote B")
a = int(input("Ingrese cantidad: "))
b = input("Ingrese nombre: ")
mostrar_datos(b, a)