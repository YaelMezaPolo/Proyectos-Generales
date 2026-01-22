print ("Hola, Mundo con Python!")

#LISTAS
a = []
print(a)
a = ["hola", "mundo", "soy", "una", "lista"]
print(a[1])

#Modificar listas
a[0] = "adiós"
print(a)
a.append("nueva palabra") #agrega un elemento al final de la lista
print(a)
a.insert(2, "palabra insertada") #inserta un elemento en la posición indicada
print(a)

#Borrar elementos de una lista
a.pop() #elimina el último elemento de la lista
print(a)
a.remove("soy") #elimina la primera aparición del elemento indicado
print(a)
a.clear() #elimina todos los elementos de la lista
print(a)

#Funciones
print()
print()
print("Funciones")

a = ["hola", "mundo", "soy", "una", "lista"]
print(a)
#contar un elemento de la lista
print(a.count("mundo"))
#Contar todos los elementos de la lista
print(len(a))
#Contar en que posición está un elemento
print(a.index("soy"))
#Ordenar datos numericos
b = [5, 2, 9, 1, 7]
b.sort()
print(b)
