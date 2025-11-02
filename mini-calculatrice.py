def addition(a,b):
    return a+b

def soustraction(a,b):
    return a-b

def multiplication(a,b):
    return a * b

def division(a,b):
    if b==0:
        return f"erreur: division pa zero"
    return round(a/b,2)

while True:
    print("===Mini Calculatrice===")
    a=float(input("Entrer le premier nombre : "))
    b=float(input("Entrer le second nombre : "))
    choix=input("Votre choix ('+','*','-', ou '/', 'q(quitter) ) : ")
    
    if choix=='+':
        print(f"Résultat :  {addition(a,b)} ")
        
    elif choix=='-':
        print(f"Résultat: {soustraction(a,b)}")
        
    elif choix=='*':
        print(f"Résultat: {multiplication(a,b)}")
        
    elif choix=='/':
        print(f"Résultat: {division(a,b)}")
        
    elif choix.lower()=='q':
        print("Au revoir ")
        break
    else:
        print()