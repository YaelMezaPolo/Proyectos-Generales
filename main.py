#DICCIONARIO
#Crear y mostrar un diccionario
a ={}
print(a)
#Clave -- valor
a = {
    'nombre':'Yael', 
    'edad':19, 
    'Domicilio':'SJR',
    'Telefono': ['1234567890', '0987654321']
}
{
    'nombre':'Izael',
    'edad':50,
    'Domicilio':'CDMX',
    'Telefono':'5555555555'
}
print(a)
print(a['nombre'])

#Modificar un valor del diccionario
a['edad'] = 20
print(a)

#Borrar un elemento del diccionario
del a['Domicilio']
print(a)
a.pop('edad') #Elimina el elemento con la clave especificada
a.popitem() #Elimina el ultimo elemento agregado
print(a)

#Agregar un nuevo elemento al diccionario
a['Carrera'] = 'Ingenieria en Sistemas'
print(a)

a.keys() #Muestra las claves del diccionario
a.values() #Muestra los valores del diccionario
a.items() #Muestra los elementos del diccionario (clave, valor)

#Print(a.keys())
for clave in a.keys():
    print(clave)

for valor in a.values():
    print(valor)

for clave, valor in a.items():
    print(clave, valor)

print("\n")
print("-----Ejercicio-----")

# Diccionario principal con varias personas
personas = {
    'Izael': {
        'nombre': 'Izael',
        'edad': 50,
        'Domicilio': 'CDMX',
        'Telefono': ['5555555555', '7777777777']
    },
    'Ana': {
        'nombre': 'Ana',
        'edad': 30,
        'Domicilio': 'GDL',
        'Telefono': '4444444444'
    },
    'Luis': {
        'nombre': 'Luis',
        'edad': 25,
        'Domicilio': 'MTY',
        'Telefono': '3333333333'
    }
}

# Agregar un elemento a Ana
personas['Ana']['Carrera'] = 'Medicina'
print("Ana con carrera agregada:")
print(personas['Ana'])

# Borrar el último elemento agregado a Ana
personas['Ana'].popitem()
print("\nAna despues de borrar el ultimo elemento:")
print(personas['Ana'])

# Modificar la edad de Izael
personas['Izael']['edad'] = 56
print("\nIzael con edad modificada:")
print(personas['Izael'])

# Mostrar el segundo telefono de Izael
print("\nSegundo telefono de Izael:")
print(personas['Izael']['Telefono'][1])
