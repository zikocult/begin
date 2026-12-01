cadena1 = "bon dia em dic Guillem"
cadena2 = "i estic fent un extra de python"
cadena2 = cadena2.upper()
print("\nPrimer exemple:", cadena1)
print("Segon exemple:", cadena2, "\n")

# dir - devuelve la lista de atributos válidos ddel objeto pasado
print("Atributos de cadena1:", dir(cadena1))
# upper - convierte a mayusculas
print("Upper:", cadena1.upper())
# lower - convierte a minúsculas
print("Lower:", cadena2.lower())
# capitalize - primera a mayusculas
print("capitalize:", cadena1.capitalize())

# find - método encuentra la primera aparición del valor especificado, si no devuelve -1
print("Busquem em a la 1:", cadena1.find("em"))
print("Busquem ex a la 2:", cadena2.find("ex"))
print("Recordem que es casesensitive, busque EX a la 2:", cadena2.find("EX"))
# index - método encuentra la primera aparición del valor especificado, si no devuelve una excepción

# isnumeric - si es un número devuelve true
# isalpha - si es alfanumérico devuelve true
value1 = "Valores 1234"
value2 = "5"
print(
    "Valor 1 numérico, es alpha?",
    value1.isalpha(),
    "\ny puede ser numero?",
    value1.isnumeric(),
)
print("Lo mismo pero con el valor 2:", value2.isalpha(), "número?", value2.isnumeric())

# count - devuelve el número de ocurrencias dxe una subcadena en la cadena dada
# len - cuenta los caracteres de una cade
print("Vamos a contar i en cadena1 =", cadena1.count("i"))
print("La longitud de cadena1 =", len(cadena1))

# endswith - verifica si una cadena acaba con
# starswith - verifica si una cadena empieza con
#
# replace - remplaza un valor por otro
print("Ahora vamos a reemplazar las i por X en cadena1:", cadena1.replace("i", "X"))
# split - separa por el parametro dado
print("Y ahora vamos a separar cadena1 por los espacios:", cadena1.split(" "))
