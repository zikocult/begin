# keys() -> devuelve las clave
# get() -> devuelve el valor de una clave
# clear() -> elimina todos los elementos
# pop() -> elemina un elemento
# items() -> para iterar el diccionario

diccionario = {"nom": "Guillem", "cognom": "Barulls", "aura": 10000}

print(
    "listamos todos los métodos y funciones disponibles: ",
    dir(set(diccionario)),
    "\n",
)

claves = diccionario.keys()
print("Mostrem les claus : ", claves)

print(
    "Usarem get per treure el valor dins de la clau cognom: ", diccionario.get("cognom")
)
