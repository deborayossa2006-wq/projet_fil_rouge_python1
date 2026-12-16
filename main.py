etudiants = []
filieres = ("GELO","SRT","DevWeb")

def ajouter_etudiant(matricule):

    print("\n==== INSCRIPTION D'UN ETUDIANT ====")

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
            "filiere": filiere,
            "notes": None, #initialisation des notes à None
            "moyenne": None #initialisation de la moyenne à None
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

def rechercher_etudiant_par_matricule(matricule):

    print("\n==== RECHERCHE D'UN ETUDIANT ====")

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
        
        print("\n--------------------------")
        print("Matricule :", etudiant["matricule"])
        print("Nom :", etudiant["nom"])
        print("Prenom :", etudiant["prenom"])
        print("Age :", etudiant["age"])
        print("Filiere :", etudiant["filiere"])
    else:
        print("Indice invalide")

def verifier_etudiant(matricule):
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

def enregistrer_notes(matricule):
    print("\n==== ENREGISTREMENT DES NOTES ====")

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            
                notes = []
                
                for i in range(3):
                    while True:
                        note = float(input(f"Entrez la note {i + 1} : "))
                        if note < 0 or note > 20:
                            print("Erreur : la note doit etre comprise entre 0 et 20")
                        else:
                            notes.append(note)
                            break
                note = {
                    "python": notes[0],
                    "mathematiques": notes[1],
                    "anglais": notes[2]
                }
                
                etudiant["notes"] = note
                
                moyenne = sum(notes) / len(notes)
                etudiant["moyenne"] = moyenne
                
                print("Notes enregistrees avec succes !")
                print("Moyenne de l'etudiant :", moyenne)
                
                return
            
    print("Aucun etudiant trouve avec ce matricule")
    
def afficher_bulletin(matricule):
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            
            print("\n==== BULLETIN DE NOTES ====")
             
            print("\nMatricule :", etudiant["matricule"])
            print("Nom :", etudiant["nom"])
            print("Prenom :", etudiant["prenom"])

            print("\nMatieres            Notes")
            
            print("--------------------------")
            
            for matiere, note in etudiant["notes"].items():
                print(f"{matiere}       {note}")
                
            print("--------------------------")
            print("Moyenne Generale :  ", etudiant["moyenne"])
            
            if etudiant["moyenne"] >= 10:
                print("Decision : ADMIS")
            else:
                print("Decision : AJOURNE")
            print("================================")
                
        else:
            print("Aucun etudiant trouve avec ce matricule")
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
            matricule = input("Entrez le matricule de l'etudiant : ")
            ajouter_etudiant(matricule)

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
            print("\n1. Rechercher par matricule")
            print("2. Rechercher par indice")
            
            sous_choix = input("\nChoisissez une option (1-2) : ")
            
            if sous_choix == "1":
                matricule = input("\nEntrez le matricule de l'etudiant a rechercher : ")
                rechercher_etudiant_par_matricule(matricule)
                
            elif sous_choix == "2":
                indice = int(input("Entrez l'indice de l'etudiant : "))
                afficher_par_indice(indice)
                
            else:
                print("Option invalide")

        case "4":
            matricule = input("\nEntrez le matricule : ")
            enregistrer_notes(matricule)

        case "5":
            matricule = input("Entrez le matricule : ")
            afficher_bulletin(matricule)

        case "6":
            afficher_statistiques()

        case "7":
            print("\nFermeture du programme !")
            break

        case _:
            print("\nOption invalide. Choisissez entre 1 et 7")