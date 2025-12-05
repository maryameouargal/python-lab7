#ETAPE 1
def saluer():
    print("Bonjour depuis une fonction !")
    print("Ravi de te voir") 

saluer()  
saluer()  

#ETAPE 2 
def bonjour(prenom):
    print(f"Salut {prenom} !")

bonjour("Alice")
bonjour("Mohamed")

# MINI-CHALLENGE CODE
def presentation(nom, age):
    print(f"Je m'appelle {nom} et j'ai {age} ans")

presentation("Alice", 25)
presentation("Mohamed", 30)

#ETAPE 3
def additionner(a, b):
    total = a + b
    return total

resultat = additionner(3, 5)
print("Résultat :", resultat)

# À tester
def additionner_print(a, b):
    total = a + b
    print(total)

print("\nTesting print instead of return:")
additionner_print(3, 5)

print("\nChecking type:")
print(type(additionner(3, 5)))  

#ETAPE 4 
def calcul_ttc(prix_ht, taux=0.2):
    prix_ttc = prix_ht * (1 + taux)
    return prix_ttc

print("Default rate:", calcul_ttc(100))
print("Different rate:", calcul_ttc(100, 0.055))
print("Named arguments:", calcul_ttc(prix_ht=50, taux=0.1))

#Exercice suggestion
def afficher_message(message, prefix="[INFO]"):
    print(f"{prefix} {message}")

print("\n=== Message Examples ===")
afficher_message("Le système démarre")
afficher_message("Erreur", prefix="[ERREUR]")

# ETAPE 5
def somme(*args):
    total = 0
    for valeur in args:
        total += valeur
    return total

print("Somme of 1, 2:", somme(1, 2))
print("Somme of 1, 2, 3, 4:", somme(1, 2, 3, 4))


# Challenge bonus
def produit(*args):
    resultat = 1
    for valeur in args:
        resultat *= valeur
    return resultat

print("Produit of 2, 3:", produit(2, 3))
print("Produit of 2, 3, 4:", produit(2, 3, 4))
print("Produit with no args:", produit())