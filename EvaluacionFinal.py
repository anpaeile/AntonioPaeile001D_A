def unidades_categoria(herramientas, bodega, categoria):
    total = 0
    for llave, valor in herramientas.items():
        if valor[1].lower() == categoria.lower():
            total += bodega[llave][1] 
    print(f'Unidades disponibles: {total}')
    print()

def busqueda_precio(herramientas, bodega, p_min, p_max):
    resultados = []
    for llave, valor in herramientas.items():
        precio = bodega[llave][0]
        if precio >= p_min and precio <= p_max:
            resultados.append([herramientas[llave][0], bodega[llave][0]])
    if resultados:
        print('Resultados:')
        print()
        for resultado in resultados:
            print(f'Nombre: {resultado[0]}')
            print(f'Precio: {resultado[1]}')
            print()
    else:
        print('No hay resultados.')
        print()

def buscar_codigo(bodega, codigo):
    for llave, valor in bodega.items():
        if llave == codigo:
            return True
    else:
        return False

def actualizar_precio(bodega, codigo, nuevo_precio):
    resultado = buscar_codigo(bodega, codigo)
    if resultado:
        bodega[codigo][0] = nuevo_precio
        return True
    else:
        return False

def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    resultado = buscar_codigo(herramientas, codigo)
    if resultado:
        print('El codigo ya existe.')
        print()
    else:
        herramientas[codigo] = [nombre, categoria, subcategoria, marca, pais_origen, es_electrica]
        bodega[codigo] = [precio, unidades]
        print('Herramienta agregada.')
        print()

def eliminar_herramienta(herramientas, bodega, codigo):
    resultado = buscar_codigo(herramientas, codigo)
    if resultado:
        del herramientas[codigo]
        del bodega[codigo]
        return True
    else:
        return False

def validar_codigo(codigo):
    codigo = codigo.strip()
    if len(codigo) > 0:
        return True
    else:
        return False

def validar_nombre(nombre):
    nombre = nombre.strip()
    if len(nombre) > 0:
        return True
    else:
        return False

def validar_categoria(categoria):
    categoria = categoria.strip()
    if len(categoria) > 0:
        return True
    else:
        return False

def validar_subcategoria(subcategoria):
    subcategoria = subcategoria.strip()
    if len(subcategoria) > 0:
        return True
    else:
        return False

def validar_marca(marca):
    marca = marca.strip()
    if len(marca) > 0:
        return True
    else:
        return False

def validar_pais_origen(pais_origen):
    pais_origen = pais_origen.strip()
    if len(pais_origen) > 0:
        return True
    else:
        return False

def validar_es_electrica(es_electrica):
    if es_electrica == 's':
        return True
    elif es_electrica == 'n':
        return False

def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False

def validar_unidades(unidades):
    if unidades >= 0:
        return True
    else:
        return False

def mostrar_menu():
    print('MENU PRINCIPAL')
    print('1. Unidades por categoria.')
    print('2. Busqueda de herramientas por rango de precio.')
    print('3. Actualizar precio de herramienta.')
    print('4. Agregar herramienta.')
    print('5. Eliminar herramienta.')
    print('6. Salir.')

def leer_opcion():
    try:
        opcion = int(input('Opcion: '))
        if opcion >= 1 and opcion <= 6:
            return opcion
        else:
            print('La opcion ingresada esta fuera de rango.')
            print()
    except ValueError:
        print('Ingrese una opcion valida.')
        print()

def main():
    herramientas = {}
    herramientas['H001'] = ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True]
    herramientas['H002'] = ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False]
    herramientas['H003'] = ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True]
    herramientas['H004'] = ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True]
    herramientas['H005'] = ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False]
    herramientas['H006'] = ['Lijadora OrbitaL', 'electrica', 'lijadora', 'Makita', 'Japon', True]
    bodega = {}
    bodega['H001'] = [89990, 8]
    bodega['H002'] = [12990, 15]
    bodega['H003'] = [149990, 3]
    bodega['H004'] = [199990, 0]
    bodega['H005'] = [34990, 6]
    bodega['H006'] = [79990, 4]
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        print()
        match opcion:
            case 1:
                categoria = input('Categoria: ')
                print()
                unidades_categoria(herramientas, bodega, categoria)
            case 2:
                while True:
                    try:
                        p_min = int(input('Precio minimo: '))
                        p_max = int(input('Precio maximo: '))
                        print()
                        if p_min < 0 or p_max < 0 or p_min > p_max:
                            print('El precio minimo debe ser mayor o igual a cero y menor o igual al precio maximo.')
                            print()
                            continue
                        else:
                            print()
                            break
                    except ValueError:
                        print('Debe ingresar valores enteros.')
                        print()
                busqueda_precio(herramientas, bodega, p_min, p_max)
            case 3:
                while True:
                    codigo = input('Codigo de la herramienta: ')
                    try:
                        nuevo_precio = int(input('Nuevo precio: '))
                    except ValueError:
                        print()
                        print('Ingrese un valor valido.')
                    print()
                    resultado = actualizar_precio(bodega, codigo, nuevo_precio)
                    if resultado:
                        print('Precio actualizado.')
                    else:
                        print('El codigo no existe.')
                    print()
                    opcion = input('¿Desea actualizar otro precio (S/n)?')
                    print()
                    if opcion.lower() == 's':
                        continue
                    else:
                        break
            case 4:
                codigo = input('Codigo: ')
                if not validar_codigo(codigo):
                    print()
                    print('Valor invalido.')
                    print()
                    continue
                nombre = input('Nombre: ')
                if not validar_nombre(nombre):
                    print()
                    print('Valor invalido.')
                    print()
                    continue
                categoria = input('Categoria: ')
                if not validar_categoria(categoria):
                    print()
                    print('Valor invalido.')
                    print()
                    continue
                subcategoria = input('Subcategoria: ')
                if not validar_subcategoria(subcategoria):
                    print()
                    print('Valor invalido.')
                    print()
                    continue
                marca = input('Marca: ')
                if not validar_marca(marca):
                    print()
                    print('Valor invalido.')
                    print()
                    continue
                pais_origen = input('Pais origen: ')
                if not validar_pais_origen(pais_origen):
                    print()
                    print('Valor invalido.')
                    print()
                    continue
                es_electrica = input('Es electrica: ')
                if not validar_es_electrica(precio):
                    print()
                    print('Valor invalido.')
                    print()
                    continue
                try:
                    precio = int(input('Precio: '))
                    if not validar_precio(precio):
                        print()
                        print('Valor invalido.')
                        print()
                        continue
                    unidades = int(input('Unidades: '))
                    if not validar_unidades(unidades):
                        print()
                        print('Valor invalido.')
                        print()
                        continue
                except ValueError:
                    print('Ingrese un valor valido.')
                    print()
                    continue
                agregar_herramienta(herramientas, bodega, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades)
            case 5:
                codigo = input('Codigo: ')
                resultado = eliminar_herramienta(herramientas, bodega, codigo)
                if resultado:
                    print('Herramienta eliminada.')
                    print()
                else:
                    print('El codigo no existe.')
                    print()
            case 6:
                print('Programa finalizado.')
                print()
                break

main()