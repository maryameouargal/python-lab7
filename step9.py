

# 1. minimum et maximum
def min_max(notes):
    if not notes:
        return (0, 0)
    return (min(notes), max(notes))

# 2.  Normaliser
def normaliser(notes, sur=20):
    
    if not notes:
        return []
    
    current_max = max(notes)
    if current_max == 0:
        return [0] * len(notes)
    
    return [note * sur / current_max for note in notes]

# 3. lab 6
def moyenne(notes):
    if not notes:
        return 0
    return sum(notes) / len(notes)

def appliquer_bonus(notes, bonus=1):
    return [min(note + bonus, 20) for note in notes]

def filter_notes(notes, seuil):
    return [note for note in notes if note >= seuil]

def rapport_complet(notes, bonus=1, seuil=12, titre="Rapport complet des notes", normaliser_sur=None):

    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filter_notes(notes, seuil)
    note_min, note_max = min_max(notes)
    
    notes_normalisees = []
    if normaliser_sur is not None:
        notes_normalisees = normaliser(notes, sur=normaliser_sur)
    
    lignes = [
        f"=== {titre} ===",
        f"Nombre d'étudiants : {len(notes)}",
        f"Notes originales : {notes}",
        f"Note minimale : {note_min}",
        f"Note maximale : {note_max}",
        f"Étendue (max-min) : {note_max - note_min:.1f}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne bonus : {moyenne(notes_bonus):.2f}",
        f"Notes ≥ {seuil} : {notes_valides} (total: {len(notes_valides)})"
    ]
    
    if notes_normalisees:
        lignes.append(f"Notes normalisées sur {normaliser_sur} : {notes_normalisees}")
        lignes.append(f"Moyenne normalisée : {moyenne(notes_normalisees):.2f}")
    
    lignes.append("\nDétails par étudiant :")
    for index, note in enumerate(notes, start=1):
        bonus_note = notes_bonus[index - 1]
        ligne = f"  Étudiant {index:02d} -- note {note:>5.1f} -> bonus {bonus_note:>5.1f}"
        
        if note >= 12:
            ligne += " (Validé)"
        elif note >= 10:
            ligne += " (Rattrapage)"
        else:
            ligne += " (non validé)"
        
        lignes.append(ligne)
    
    return "\n".join(lignes)

if __name__ == "__main__":

    notes = [12, 9, 15, 8, 17, 13, 19, 10]
    
    print("=== SYSTÈME AMÉLIORÉ DE GESTION DES NOTES ===\n")
    
    print("1. Test des nouvelles fonctions :")
    print(f"   min_max(notes) = {min_max(notes)}")
    print(f"   normaliser([80, 90, 70], sur=20) = {normaliser([80, 90, 70], sur=20)}")
    print(f"   normaliser(notes, sur=10) = {normaliser(notes, sur=10)}")
    
    print("\n" + "="*50 + "\n")
    
    # Rapport
    print("2. Rapport complet par défaut :")
    rapport1 = rapport_complet(notes)
    print(rapport1)
    
    print("\n" + "="*50 + "\n")
    

    print("3. Rapport avec normalisation sur 10 :")
    rapport2 = rapport_complet(notes, bonus=2, seuil=14, titre="Rapport avec normalisation",normaliser_sur=10)
    print(rapport2)
    
    print("\n" + "="*50 + "\n")
    
    # Sauvegarde
    print("4. Sauvegarde dans un fichier...")
    try:
        with open("rapport_notes_complet.txt", "w", encoding="utf-8") as f:
            f.write(rapport1)
        print("   → Rapport sauvegardé dans 'rapport_notes_complet.txt'")
    except Exception as e:
        print(f"   Erreur lors de la sauvegarde : {e}")
    
