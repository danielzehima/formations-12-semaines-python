"""
    💡 Exercice pratique

💬 Crée un programme qui demande à l’utilisateur de saisir 5 nombres,
puis affiche :

le plus grand nombre

le plus petit nombre

la moyenne

(indice : tu peux utiliser une boucle for et des listes)
"""
liste_nombre=[]
for i in range(5):
    nb_saisi=float(input(f"Saisir le  nombre {i+1} : "))
    liste_nombre.append(nb_saisi)

print(f"Liste des nombres = {liste_nombre}")

nbre_max=max(liste_nombre)
nb_min=min(liste_nombre)
moyenne=round(sum(liste_nombre)/len(liste_nombre),2)

print(f"le plus grand nombre : {nbre_max}")

print(f"le plus petit nombre est :{nb_min}")

print(f"la moyenne :{moyenne}")
   