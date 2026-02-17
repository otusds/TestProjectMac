# Mon premier script Python
nom = input("Comment tu t'appelles ? ")
pays = input("De quel pays viens-tu ? ")
print(f"Salut {nom} de {pays} ! Bienvenue dans le monde de Python.")

# Un peu de calcul
annee_naissance = int(input("Quelle est ton année de naissance ? "))
age = 2026 - annee_naissance
print(f"Tu as environ {age} ans.")

# Une petite liste
langages = ["Python", "JavaScript", "VBA", "SQL"]
print("Voici quelques langages de programmation :")
for i, langage in enumerate(langages, 1):
    print(f"  {i}. {langage}")

favori = input("Lequel veux-tu apprendre en premier ? ")
print(f"Excellent choix ! {favori} est un super langage pour commencer.")
'xxx'
