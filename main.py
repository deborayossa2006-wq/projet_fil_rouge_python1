etudiants = []
filieres = ("GELO","SRT","DevWeb")

def ajouter_etudiant():

    print("\n===== INSCRIPTION D'UN ETUDIANT =====")

    matricule = input("Entrez le matricule : ")

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("Erreur : ce matricule existe deja.")
            return

    nom = input("Entrez le nom : ")

    prenom = input("Entrez le prenom : ")

    age = int(input("Entrez l'age : "))
    
    print("Filiere disponibles :", filieres)
    print("Le nombre de filieres disponibles est :", len(filieres))

    filiere = input("Entrez la filiere : ")
    
    while True:
        if filiere not in filieres:
            print("Erreur : filiere invalide. Veuillez choisir parmi les filieres disponibles.")
            filiere = input("Entrez la filiere : ")
        else:
            break

    if age >= 16:

        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }

        etudiants.append(etudiant)

        print("\nEtudiant enregistre avec succes !")

        print("\n===== RESUME DE L'ETUDIANT =====")
        print("Matricule :", matricule)
        print("Nom :", nom)
        print("Prenom :", prenom)
        print("Age :", age)
        print("Filiere :", filiere)

    else:
        print("Erreur : l'etudiant doit avoir au moins 16 ans.")

def afficher_etudiants():

    print("\n===== LISTE DES ETUDIANTS =====")

    if len(etudiants) == 0:
        print("Aucun etudiant enregistre.")

    else:
        for etudiant in etudiants:
            print("--------------------------")
            print("Matricule :", etudiant["matricule"])
            print("Nom :", etudiant["nom"])
            print("Prenom :", etudiant["prenom"])
            print("Age :", etudiant["age"])
            print("Filiere :", etudiant["filiere"])

while True:

    print("\n================================")
    print("       GESTION DES ETUDIANTS")
    print("================================")

    print("1. Ajouter un etudiant")
    print("2. Afficher les etudiants")
    print("3. Rechercher un etudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un etudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")

    print("================================")

    choix = input("Veuillez choisir une option (1-7) : ")

    match choix:

        case "1":
            ajouter_etudiant()

        case "2":
            afficher_etudiants()

        case "3":
            rechercher_etudiant()

        case "4":
            enregistrer_notes()

        case "5":
            afficher_bulletin()

        case "6":
            afficher_statistiques()

        case "7":
            print("Fermeture du programme.")
            break

        case _:
            print("Option invalide. Choisissez entre 1 et 7.")