#TUPLAS
#Crear y mostrar una tupla
a = ()
print(a)
a = ("Hello", "hola", "hallo", "ciao")
print(a)
#Mostrar un elemento de la tupla
print(a[1])
#Modificar un elemento de la tupla (no se puede, las tuplas son inmutables)
# a[1] = "Bonjour"  # Esto generará un error

#FUNCIONES
print(a.count("hola"))  # Cuenta cuántas veces aparece "hola" en la tupla
print(len(a))  # Muestra la longitud de la tupla
print(a.index("hallo"))  # Muestra el índice de "hallo" en la tupla