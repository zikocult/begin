nombre = "llem"
apellido = "Barulls"
nombre = "Gui"
nombre += "llem"
print("Mi nombre es", nombre, apellido)
numero = 10
numero += 1
numero *= 3
numero /= 2
print(numero)
bienvenida = "Hola " + nombre + " què tal va?"
print(bienvenida)
# es posa la f davant de l'assignació, es una f string i serveix per fer el mateix que a dalt
bienvenida = f"hola {nombre} como estás?"
print(bienvenida)
# els fstring poden concatenar qualsevol tipus de variable a string
nombre = 5
bienvenida = f"hola {nombre} como estás?"
print(bienvenida)
del nombre  # borrariem la variable, ara no podriem fer el print
# Busca algo dis de la variable
# Es diuen operadores de pertenencia (in / not in)
print("Guillem" in bienvenida)
print("Guillem" not in bienvenida)
