# list - crea una lista
#
# len - cuenta la cantidad de eleme ntos de una lista
#
# append - agrega un elemento a la lista
# insert - agrega un elemento a la lista en el indice especifdicado
# extend - agrega varios elementos a la lista
#
# sort - ordena una lista de forma ascendente o descendente
# reverse - invierte los elementos de una lista
#
# pop - elimina un elemento de una lista, pide indice y devuelve un valor
# remove - remueve un elemento de una lista, pide valor
# clear - elimina todos los elementos de una lista

lista1 = ["Guillem", "Barulls", "Casadesús"]
lista2 = ["Hola", "Mundo"]
lista3 = ["Lista", "de", "backup"]

print("listamos todos los métodos y funciones disponibles: ", dir(set(lista1)), "\n")

print("1:", lista1, "\n2:", lista2, "\n3:", lista3)
print("\nJugaremos principalmente en la lista1, pero usaremos las otras\n")

print("Longitud lista1:", len(lista1))

lista1.append("The best")
print("Agregamos: The Best", lista1)

lista1.insert(1, "Guindills")
print("Fem un insert a la posició 1:", lista1)

lista1.extend(lista2)
lista1.extend(["Adios", "a todos"])
print("Sumem ambes llstes amb extend:", lista1)

lista1.pop(1)
for _ in range(5):
    lista1.pop(3)
print("Eliminat ho anterior mitjançant pop:", lista1)

lista1.pop(-1)
print("Elimina l'últim element de la llista: ", lista1)

lista1.remove("Barulls")
print("Amb remove borrem un valor: ", lista1)

lista1.extend(["Adios", "a todos"])
indexLista = False

indexLista = lista1.index("Adios")
print("Index = ", indexLista)

print("Sort, reverse y clear\n")
lista1.sort()
print(lista1)
lista1.reverse()
print(lista1)
lista1.clear()
print(lista1)

print(
    "En el caso de las tuplas, sólo podemos contar y hacer index, no podemos modificarlas"
)
