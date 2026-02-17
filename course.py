# Gestionnaire de liste de courses

liste = []

def afficher_menu():
    print("\n--- Ma Liste de Courses 2.0 ---")
    print("1. Ajouter un article")
    print("2. Voir ma liste")
    print("3. Supprimer un article")
    print("4. Sauvegarder et quitter")

def ajouter():
    article = input("Quel article veux-tu ajouter ? ")
    liste.append(article)
    print(f"✅ '{article}' ajouté !")

def voir_liste():
    if len(liste) == 0:
        print("Ta liste est vide.")
    else:
        print("\nTa liste :")
        for i, article in enumerate(liste, 1):
            print(f"  {i}. {article}")

def supprimer():
    voir_liste()
    if len(liste) > 0:
        choix = input("Quel numéro veux-tu supprimer ? ")
        try:
            index = int(choix) - 1
            article = liste.pop(index)
            print(f"🗑️ '{article}' supprimé !")
        except (ValueError, IndexError):
            print("⚠️ Numéro invalide.")

def sauvegarder():
    with open("ma_liste.txt", "w") as fichier:
        for article in liste:
            fichier.write(article + "\n")
    print(f"💾 Liste sauvegardée dans 'ma_liste.txt' ({len(liste)} articles)")

# --- Programme principal ---
print("Bienvenue dans ton gestionnaire de courses !")

while True:
    afficher_menu()
    choix = input("\nTon choix (1-4) : ")

    if choix == "1":
        ajouter()
    elif choix == "2":
        voir_liste()
    elif choix == "3":
        supprimer()
    elif choix == "4":
        sauvegarder()
        print("Au revoir ! 👋")
        break
    else:
        print("⚠️ Choix invalide, tape un chiffre entre 1 et 4.")