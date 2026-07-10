#evaluacion final tranversal
#alonso venegas

#diccionarios
recorridos = {"R001":["Santiago","Valparaiso", 120, "normal","dia", True],
              "R002":["Santiago","Concepcion", 500, "cama","noche", True],
              "R003":["La Serena","Coquimbo", 15, "normal","dia", False],
              "R004":["Temuco","Valdivia", 165, "semi-cama","dia", True],
              "R005":["Iquique","Arica", 310, "cama","noche", False],
              "R006":["Santiago","Rancagua", 90, "normal","dia", True]
              }
venta = {"R001":[7990, 20],
         "R002":[25990, 0],
         "R003":[1990, 35],
         "R004":[12990, 8],
         "R005":[18990, 3],
         "R006":[4990, 12]
         }

#funciones
def leer_opcion():
    while True:
        try:
          opcion = int(input("Ingrese opcion: "))
          if opcion >0 and opcion<7:
              return opcion
          else:
              print("Debe Seleccionar una opcion valida.")
        except ValueError:
            print("Debe Seleccionar una opcion valida.")

def asientos_origen(origen):
    codigos_recorridos= []
    suma = 0
    for codigo_rec, ciudad_o in recorridos.items():
        if origen.upper().strip() == ciudad_o[0].upper().strip():
            codigos_recorridos.append(codigo_rec)

    for codigo_venta, cupos in venta.items():
        if codigo_venta in codigos_recorridos:
            suma += cupos[1]
    print(f"el total de asientos disponibles es de: {suma}")
    print(" ")

def busqueda_precio(p_min, p_max):
    codigos_recorridos = []
    recorridos_en_rango = []

    for codigo_venta, precios in venta.items():
        if precios[0]>p_min and precios[0]<p_max:
            codigos_recorridos.append(codigo_venta)

    for codigo_rec, datos in recorridos.items():
        if codigo_rec in codigos_recorridos:
            recorridos_en_rango.append(f"{datos[0]}--{datos[1]}--{codigo_rec}")
    
    recorridos_en_rango.sort()
    if len(recorridos_en_rango)!= 0:
        print(f"los recorridos encontrados son: {recorridos_en_rango}")
    else:
        print("No hay recorridos en ese rango de precio")
    
def buscar_codigo(codigo):
    for cod_venta in venta.keys():
       if cod_venta.upper() == codigo.upper():
           return True 
    return False

def actualizar_precio(codigo,n_precio):
    existe = buscar_codigo(codigo)
    codigo = codigo.upper()
    if  existe == True:
        venta[codigo][0]=n_precio
        return True
    else:
        return False

def eliminar_recorrido(codigo):
    existe = buscar_codigo(codigo)
    codigo= codigo.upper()
    if existe == True:
        venta.pop(codigo)
        recorridos.pop(codigo)
        return True
    else:
        return False
    
def validacion_codigo(codigo):
    codigo.strip()
    if codigo in recorridos.keys():
        return False
    elif len(codigo)== 0:
        return False
    else:
        return True
    
def validacion_origen(origen):
    origen.strip()
    if len(origen)!= 0:
        return True
    
    return False
def validacion_destino(destino):
    destino.strip()
    if len(destino)!= 0:
        return True
    return False

def validacion_distancia(distancia):
    try:
     distancia.int()
     cond1 = distancia.isdigit()
     if cond1 == True and distancia >0:
         return True
     return False
        
    except ValueError:
        return False
    
def validacion_tipo(tipo_bus):
    if tipo_bus == "cama" or tipo_bus == "semi-cama" or tipo_bus =="normal":
        return True
    return False

def validacion_servicio(servicio):
    if servicio == "dia" or servicio == "noche":
        return True
    return False

def validacion_wifi(wifi):
    if wifi == "s" or wifi == "no":
        return True
    return False

def validacion_precio(precio):
    try:
     precio.int()
     cond1 = precio.isdigit()
     if cond1 == True and precio >0:
         return True
     return False
        
    except ValueError:
        return False

def validacion_asientos(asientos):
    try:
     asientos.int()
     cond1 = asientos.isdigit()
     if cond1 == True and asientos >0:
         return True
     return False
        
    except ValueError:
        return False

def agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, tiene_wifi,precio, asientos):
    if codigo in venta.keys():
        return False
    else:
        venta[codigo]=[precio, asientos]
        recorridos[codigo]=[origen, destino, distancia, tipo_bus, servicio, tiene_wifi]
        return True

#swtiches
switch1= 1
switch2= 1

#menu principal
while switch1!= 0:
    print("=======MENU PRINCIPAL=======")
    print("1.Asientos por ciudad de origen.")
    print("2.Busqueda de recorridos por rango de precio.")
    print("3.Actualizar precio de recorrido.")
    print("4.Agregar recorrido.")
    print("5.Eliminar recorrido.")
    print("6.Salir.")
    print("============================")
    
    seleccion = leer_opcion()
    if seleccion== 1:
        ciudad_origen = input("ingrese ciudad de origen a consultar: ")
        asientos_origen(ciudad_origen)
    elif seleccion== 2:
        while True:
            try:
                p_min = int(input("ingrese precio minimo: "))
                p_max = int(input("ingrese precio maximo: "))
                if p_min <=0 or p_max<=0:
                    print("Debe ingresar valores enteros.")
                else:
                    break
            except ValueError:
                print("Debe ingresar valores enteros.")
        busqueda_precio(p_min, p_max)
    elif seleccion== 3:
        while switch2 != 0:
            try:
              codigo = input("ingrese codigo de recorrido: ")
              n_precio = int(input("ingrese nuevo precio: "))
              cambio =actualizar_precio(codigo, n_precio)
              if cambio == True:
                  print("precio actualizado.")
              else:
                  print("el codigo no existe.")
            except ValueError:
                print("debe ingresar un valor entero.")
            while True:
                continuar = input("¿Desea actualizar otro precio (s/n)?: ")
                if continuar =="n":
                  switch2 = 0
                  break
                elif continuar == "s":
                  break
                else:
                  print("debe ingresar s/n.")  
    elif seleccion== 4:
        codigo_ingreso = input("ingrese codigo del recorrido: ")
        v1 = validacion_codigo(codigo_ingreso)
        origen = input("ingrese origen: ")
        v2 = validacion_origen(origen)
        destino = input("ingrese destino: ")
        v3 = validacion_destino(destino)
        distancia = input("ingrese distancia (km): ")
        v4 = validacion_distancia(distancia)
        tipo_bus = input("ingrese tipo de bus (normal/semi-cama/cama): ")
        v5 = validacion_tipo(tipo_bus)
        servicio = input("ingrese servicio(dia/noche):")
        v6 = validacion_servicio(servicio)
        wifi = input("¿tiene Wifi (s/n)?: ")
        v7 = validacion_wifi(wifi)
        precio = input("ingrese precio: ")
        v8 = validacion_precio(precio)
        asientos= input("ingrese asientos: ")
        v9 = validacion_asientos(asientos)

        if v1 == False:
            print("error en el codigo")
        elif v2 == False:
            print("error en el origen.")
        elif v3 == False:
            print("error en el destino.")
        elif v4 == False:
            print("error en la distancia.")
        elif v5 == False:
            print("error en el tipo de bus.")
        elif v6 == False:
            print("error en el servicio.")
        elif v7 == False:
            print("error en la validacion wifi.")
        elif v8 == False:
            print("error en el precio.")
        elif v9 == False:
            print("error en los asientos.")
        elif v1 and v2 and v3 and v4 and v5 and v6 and v7 and v8 and v9:
            n_recorrido =agregar_recorrido(codigo_ingreso)
        
        if n_recorrido== True:
            print("Recorrido agregado.")
        if n_recorrido == False:
            print("el codigo ya existe.")

    elif seleccion== 5:
        codigo_rec= input("ingrese codigo de recorrido: ")
        elim =eliminar_recorrido(codigo_rec)
        if elim == True:
            print("Recorrido eliminado.")
        else:
            print("el codigo no existe.")
    elif seleccion== 6:
        switch1=0
        print("Programa finalizado")