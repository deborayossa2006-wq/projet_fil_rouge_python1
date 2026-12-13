etudiants = []
filieres = ("GELO","SRT","DevWeb")

def ajouter_etudiant():

    print("\n==== INSCRIPTION D'UN ETUDIANT ====")

    matricule = input("Entrez le matricule : ")

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("Erreur : ce matricule existe deja")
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

        print("\n==== RESUME DE L'ETUDIANT ====")
        print("Matricule :", matricule)
        print("Nom :", nom)
        print("Prenom :", prenom)
        print("Age :", age)
        print("Filiere :", filiere)

    else:
        print("Erreur : l'etudiant doit avoir au moins 16 ans")

def afficher_etudiants():

    print("\n==== LISTE DES ETUDIANTS ====")

    if len(etudiants) == 0:
        print("Aucun etudiant enregistre")

    else:
        for etudiant in etudiants:
            print("--------------------------")
            print("Matricule :", etudiant["matricule"])
            print("Nom :", etudiant["nom"])
            print("Prenom :", etudiant["prenom"])
            print("Age :", etudiant["age"])
            print("Filiere :", etudiant["filiere"])
            
def nombre_etudiant():
    print("Le nombre d'etudiants enregistre est :", len(etudiants))

def rechercher_etudiant_par_matricule():

    print("\n==== RECHERCHE D'UN ETUDIANT ====")

    matricule = input("Entrez le matricule de l'etudiant a rechercher : ")

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("\nEtudiant trouve !")
            print("--------------------------")
            print("Matricule :", etudiant["matricule"])
            print("Nom :", etudiant["nom"])
            print("Prenom :", etudiant["prenom"])
            print("Age :", etudiant["age"])
            print("Filiere :", etudiant["filiere"])
            return

    print("Aucun etudiant trouve avec ce matricule")
    
def afficher_par_indice(indice):
    if 0 <= indice < len(etudiants):
        etudiant = etudiants[indice]
        print("\nEtudiant trouve !")
        print("--------------------------")
        print("Matricule :", etudiant["matricule"])
        print("Nom :", etudiant["nom"])
        print("Prenom :", etudiant["prenom"])
        print("Age :", etudiant["age"])
        print("Filiere :", etudiant["filiere"])
    else:
        print("Indice invalide")

def verifier_etudiant():
    matricule = input("Entrez le matricule de l'etudiant : ")

    trouver = False
    
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            trouver = True
            break
    if trouver:
        print("Etudiant trouve !")
    else:
        print("Aucun etudiant trouve avec ce matricule")
        
def trier_etudiants():
    print("\n==== TRI DES ETUDIANTS ====")
    print("1. Trier par nom")
    print("2. Trier par filiere")
    
    choix = input("Choisissez une option (1-2) : ") 
    
    match choix:
        case "1":
            etudiants.sort(key=lambda e: e["nom"])
        case "2":
            etudiants.sort(key=lambda e: e["filiere"])
        case _:
            print("Option invalide")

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
            print("\n==== AFFICHAGE DES ETUDIANTS ====")
            print("1. Afficher tous les etudiants")
            print("2. Afficher un etudiant par indice")
            nombre_etudiant()

            sous_choix = input("Choisissez une option (1-2) : ")
            if sous_choix == "1":
                afficher_etudiants()
            elif sous_choix == "2":
                indice = int(input("Entrez l'indice de l'etudiant : "))
                afficher_par_indice(indice)
            else:
                print("Option invalide.")

        case "3":
            print("\n==== RECHERCHE D'UN ETUDIANT ====")
            print("1. Rechercher par matricule")
            print("2. Rechercher par indice")
            
            sous_choix = input("Choisissez une option (1-2) : ")
            if sous_choix == "1":
                rechercher_etudiant_par_matricule()
            elif sous_choix == "2":
                indice = int(input("Entrez l'indice de l'etudiant : "))
                afficher_par_indice(indice)
            else:
                print("Option invalide")

        case "4":
            enregistrer_notes()

        case "5":
            afficher_bulletin()

        case "6":
            afficher_statistiques()

        case "7":
            print("Fermeture du programme !")
            break

        case _:
            print("Option invalide. Choisissez entre 1 et 7")