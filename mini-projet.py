
#1. Moyenne
def moyenne(notes):
    if not notes:
        return 0
    return sum(notes) / len(notes)

#2. Bonus
def appliquer_bonus(notes, bonus=1):
    return [min(note + bonus, 20) for note in notes]

# 3. filtrer 
def filter_notes(notes, seuil):
    return [note for note in notes if note >= seuil]

# 4. Rapport
def rapport(notes, bonus=1, seuil=12, titre="Rapport des notes"):
    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filter_notes(notes, seuil)
    
    lignes = [
        f"=== {titre} ===",
        f"Notes originales : {notes}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne bonus : {moyenne(notes_bonus):.2f}",
        f"Notes ≥ {seuil} : {notes_valides} (total: {len(notes_valides)})"
    ]
    
    return "\n".join(lignes)

# 5. Test 
if __name__ == "__main__":
    
    notes = [12, 9, 15, 8, 17, 13, 19, 10]
    
    print(rapport(notes))
    print(rapport(notes, bonus=2, seuil=14, titre="Rapport avancé"))
    

    print("3. Tests individuels des fonctions :")
    print(f"   Moyenne : {moyenne(notes):.2f}")
    print(f"   Bonus +2 : {appliquer_bonus(notes, 2)}")
    print(f"   Notes ≥ 15 : {filter_notes(notes, 15)}")