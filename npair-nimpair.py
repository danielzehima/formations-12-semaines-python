
a=int(input("Entre un nombre : "))

for nb in range(1,a+1):
    if nb % 2==0:
        print(f"{nb} est pair ")
    else:
        print(f"{nb} est impair ")