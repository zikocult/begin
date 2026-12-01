# Les llistes son modificables
# es crean entre []
lista = ["Guillem Barulls", "Master", True, 1.75]
print(lista)
print(lista[0])

lista[0] = "Chanchito"
print(lista[0])

# les truples no son modificables
# es defineixen igual pero entre ()
tupla = ("Guillem Barulls", "Master", True, 1.75)
print(tupla)
print(tupla[1])
# tupla[0] = "Chanchito" --> això donaria error


# Conjuntos es defineixen per {}
# No tenen una posició fixe
# No poden tenir duplicats
# No es poden modificar
conjunto = {"Guillem Barulls", "Master", True, 1.75}
print(conjunto)
# print(conjunto[0]) --> això estaría malament

# diccionario, es defineix també per {}
# s'accedeix per el nom de la clau
# es modificables
# Key : Value
diccionario = {
    "nombre": "Guillem Barulls",
    "nivell": "Master",
    "guapo": True,
    "altura": 1.75,
    "datoDuplicat": "Master",
}
print(diccionario)
print(diccionario["altura"], diccionario["nombre"])
diccionario["nombre"] = "Chanchito"
print(diccionario["nombre"])
