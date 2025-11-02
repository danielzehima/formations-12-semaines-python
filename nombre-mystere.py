import random as rd 

#nombre hasard choisi par l'ordinateur
nombre_mystere=rd.randint(1,100)
#nombre de tentatives
tentatives=5

essais=0
print("\n===Bienvenu dans le Jeu de nombre mystère===\n")
print("Je pense à  un nombre entre 1 et 100, à toi de le déviner.\n")
print("Tapez 'q' pour quitter à tout moment\n")

while True:
    choix=input("==> Entre ton nombre:  ")
    
    
    if choix.upper()=='Q':
        print("Au revoir...")
        break
    essais+=1
    try:
        nbre_choisi=int(choix)
        if nbre_choisi==nombre_mystere:
            print("🦾 Bravo, le nombre mystère était :",nombre_mystere)
            print("Trouvé en ",essais," essais")
            break
        elif nbre_choisi>nombre_mystere:
            print("le nombre est plus petit ")
            
        else:
            print("le nombre est plus grand ")
            
        print("il vous reste ",tentatives-essais," essais")
        
        if essais==tentatives:
            print("😖 Dommage, vous avez atteint vos",tentatives," essais")
            print("le nombre mystère était",nombre_mystere)
            break
    except ValueError:
        essais-=1 #On ne compte pas les erreurs
        print("❌Erreur: La valeur saisie est invalide")
        
print("🙏 Merci d'avoir joué.")
