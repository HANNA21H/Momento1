tienda = {}

def nuevo_producto():
    articulo = input("Que producto es: ")
    costo = float(input("Cuanto cuesta: "))
    unidades = int(input("Cuantas unidades hay: "))
    tienda[articulo] = {"costo": costo, "unidades": unidades}
    print("Listo, producto anotado")

def listar_inventario():
    if len(tienda) == 0:
        print("La tienda esta vacia")
    else:
        for articulo in tienda:
            ficha = tienda[articulo]
            print(articulo, "| costo:", ficha["costo"], "| unidades:", ficha["unidades"])

def valor_inventario():
    acumulado = 0
    for articulo in tienda:
        ficha = tienda[articulo]
        acumulado = acumulado + ficha["costo"] * ficha["unidades"]
    print("La tienda vale:", acumulado)

def principal():
    while True:
        print("A. Nuevo producto")
        print("B. Listar inventario")
        print("C. Valor del inventario")
        print("D. Terminar")
        eleccion = input("Que quieres hacer: ")

        match eleccion:
            case "A":
                nuevo_producto()
            case "B":
                listar_inventario()
            case "C":
                valor_inventario()
            case "D":
                print("Fin del programa")
                break
            case _:
                print("Esa opcion no existe")

principal()