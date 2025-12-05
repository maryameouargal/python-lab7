

# 1. LOCAL VARIABLE (
def test_locale():
    message = "Je suis locale"
    print( message)

test_locale()


# 2. GLOBAL VARIABLE 

compteur = 0

def incrementer():
    global compteur  
    compteur += 1

incrementer()
incrementer()
print(compteur) 

# 3 .Bonne pratique

compteur2 = 0

def incrementer_pure(valeur):
    return valeur + 1  

compteur2 = incrementer_pure(compteur2)
compteur2 = incrementer_pure(compteur2)
print( compteur2)  