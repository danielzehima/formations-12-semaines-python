import random as rnd
import time


def choisir_difficulte():
    print("\n--Choisir les niveaux de difficulté---")
    print("1. Facile ---> entre 1 et 50 (10 tentatives) ")
    print("2. Moyen ---> entre 1 et 100 (7 tentatives) ")
    print("3. Difficile ---> entre 1 et 500 (5 tentatives) ")
    
    while True:
        choix=input("\n===> Entrez 1,2 ou 3 : ")
        if choix=="1":
            return (1,50,10)
        elif choix=='2':
            return (1,100,7)
        elif choix=="3":
            return (1,500,5)
        else:
            print("choix invalide. Essayez encore ! ")
            


def devin_jeu():
    born_min,born_max,tentatives=choisir_difficulte()
    nb_mystere=rnd.randint(born_min,born_max)

    nb_essais=0
    
    print("\n==Bienvenu au jeu de devin mystère=====\n")
    print(f"Je choisis un nombre entre {born_min} et {born_max} ")
    print(f"A toi de Devine le nombre.\nTu as droit à {tentatives} essais\n")
    
    
    while nb_essais<tentatives:
         choix=input("==>Entrez un nombre ou Tape 'Q' pour quitter : ")
         if choix.upper()=='Q':
             print("😖 Dommage, au revoir et à bientôt ")
             break
         try:
             nbre_choisi=int(choix)
             nb_essais+=1
             if nbre_choisi==nb_mystere:
                 print(f"🦾 Bravo, le nombre mystère était {nb_mystere} ")
                 print(f"Trouvé avec {nb_essais} essais")
                 break
             elif nbre_choisi>nb_mystere:
                 print("👇 le nombre mystère est plus petit. ")
             else:
                 print("👆 le nombre mysère est plus grand. ")
             print(f"il vous reste {tentatives-nb_essais} essais. ")
             
             time.sleep(0.5)
             
         except ValueError:
             print("❌Erreur. La valeur saisi est invalide.")
    else:
        print(f"😖 Dommage, Vous avez atteint vos {tentatives} essais. ")
        print(f"Le nombre mystère était {nb_mystere} ")
    print("🙏Merci d'avoir joué.")  
      
#Boucle principale(Rejouer ou quitter)
while True:
    devin_jeu()
    rejouer_jeu=input("\nVoule-vous rejouer (O/N) ? ")
    if rejouer_jeu.upper()!='O':
        print("🙏Merci et au revoir..")
        break
    else:
        print("\nNouvelle partie en cours...\n")
        time.sleep(1)