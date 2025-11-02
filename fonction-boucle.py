#fonction
def saluer(nom):
    return f"Bonjour {nom}"

print(saluer("Daniel"))

#afficher une table de multiplication
#La boucle for
print("\nutilisation de la boucle for--")
for i in range(1,11):
    print(f"\n----Multiplication par {i}----\n")
    for j in range(1,11):
        print(f"{i}x{j}={i*j}")


def table_multiplication(nbre:int):
    print(f"table de multiplication par {nbre}")
    for i in range(1,nbre+1):
        print(f"{nbre} x {i} = {i*nbre}")

table_multiplication(8)
