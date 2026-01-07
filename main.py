
def ajout_apprenant() :
    
    apprenant = {}
    
    questions = {
        "nom" : "Veuillez saisir votre nom : ",
        "prenom" : "Veuillez saisir votre prenom : ",
        "promo" : "Veuillez saisir votre promo (exemple P4) : "
    }
    apprenant['presence'] = False
    for cle,question in questions.items() :
        while True :
            reponse = input(question)
            reponse = reponse.strip()
            reponse = reponse.strip(",")
            reponse = reponse.strip(".")

            if cle == "nom" or cle == "prenom" :
                if len(reponse) != 0 :
                    apprenant[cle] = reponse
                    break
                else: 
                    print("Veuillez saisir une valeur correcte")
            else :
                if len(reponse) >= 2 : 
                    if reponse[0].lower() == 'p' and reponse[1].isdigit() :
                        apprenant[cle] = reponse
                        
                        id_apprenant ="A0" + str(len(apprenant_liste)) + apprenant[cle]
                        apprenant["id"] = id_apprenant
                        break
                    else :
                        print("Veuillez respecter le format")
         

    return apprenant

def ajout_presence(liste_apprenant) :
    index = 0
    print("Voici la liste des apprenants qui n'ont pas encore pointer \n")
    for apprenant in liste_apprenant :
        index += 1
        print(f"{index} \n  {apprenant['prenom']} | om : {apprenant['nom']} | Identifiant : {apprenant['id']}")
    while True :
        indice = input("Veuillez saisir le numero de l'apprenant que vous voulez marquer present : ")
        if indice.isdigit() :
            indice = int(indice)
            break
        else :
            print("Veuillez choisir un nombre dans la liste ci-dessus")

    liste_apprenant[indice-1]['presence'] = True
    print("La presence de l'apprenant a ete mis a jour avec succes!")

    return liste_apprenant

def afficher_apprenant_present(liste) :
    for apprenant in liste :
        if apprenant['presence'] == True :
            print('==============================')
            for cle,valeur in apprenant.items() :
                if cle == "presence":
                    valeur = 'present.e'
                print(f"{cle} : {valeur}")
            print('==============================')


def calcul_taux(liste_apprenant) :
    compteur = 0
    for apprenant in liste_apprenant : 
        if apprenant['presence'] == True :
            compteur += 1

    taux = compteur / len(liste_apprenant) * 100

    return taux    





apprenant_liste = []
taux_presence = 0
print("\t~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("\t~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("\t\t GESTION DE PRESENCE")
print("\t~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("\t~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
while True :
    choix = input("Veuillez faire un choix selon ce que vous voulez faire : "
        "\n1 - Ajouter un apprenant" 
        "\n2 - Enregistrer la presence"
        "\n3 - Afficher la liste des apprenants presents"
        "\n4 - Afficher le taux de presence\n5 - Quitter \n"
        "=========================================\n\t")
    if choix.isdigit() :
        choix = int(choix)
        match choix:
            case 1:
                apprenant_liste.append(ajout_apprenant())
                print(apprenant_liste)
                
            case 2:
                liste_presence = ajout_presence(apprenant_liste)
                print(liste_presence)
            
            case 3:
                afficher_apprenant_present(apprenant_liste)
                
            case 4:
                taux_presence = calcul_taux(apprenant_liste)
                print(f"Le taux de presence est de {taux_presence}%")
                
            case 5:
                print("Fin du programme!!!")
                break
            case _:
                print("Choix invalide")

    else :
        print("Erreur! Votre choix doit etre un nombre entier : ")
