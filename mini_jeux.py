import random
from utils import charger_fichier

def _charger_enigme(identifiant):
    for e in charger_fichier("enigmes.json"):
        if e["id"]==identifiant:
            return e
    return {}

def _normaliser(texte):
    rem={"à":"a","â":"a","ä":"a","é":"e","è":"e","ê":"e","ë":"e","î":"i","ï":"i","ô":"o","ö":"o","ù":"u","û":"u","ü":"u","ç":"c"}
    resultat=""
    for c in texte.strip().lower():
        resultat+=rem.get(c,c)
    return resultat

def enigme_logique(detective):
    e=_charger_enigme("E01")
    print("\n--- ÉNIGME LOGIQUE ---")
    print(e["question"])
    for n in range(3):
        saisie=input("Code (3 chiffres) : ").strip()
        if saisie==e["reponse"]:
            detective["score"]+=10
            print("Bien vu ! Le voyant passe au vert.")
            return True
        restantes=2-n
        if restantes>0:
            print("Code refusé ("+str(restantes)+" tentative(s) restante(s)).")
            if e.get("indice"):
                print("Indice :",e["indice"])
    detective["score"]-=10
    print("Trois échecs : vous forcez la porte avec un pied-de-biche (-10 points).")
    print("Le code était :",e["reponse"])
    return False

def mots_cles(detective):
    e=_charger_enigme("E02")
    print("\n--- RECHERCHE DE MOTS-CLÉS ---")
    print("Contenu du registre (clé USB trouvée dans le bureau de la sécurité) :")
    print(" « "+e["texte"]+" »")
    print("Quel mot-clé revient le plus souvent dans ce registre ?")
    for n in range(3):
        if _normaliser(input("Mot-clé : "))==_normaliser(e["reponse"]):
            detective["score"]+=10
            print("Exact. Ce détail confirme plusieurs présences.")
            return True
        detective["score"]-=2
        print("Ce n'est pas ça (-2 points).")
        if n<2 and e.get("indice"):
            print("Indice :",e["indice"])
    print("Réponse :",e["reponse"])
    return False

def incoherence(detective,verite):
    version=None
    for x in _charger_enigme("E03")["versions"]:
        if x["type"]==verite["type_affaire"]:
            version=x
    if version is None:
        return False
    print("\n--- DÉTECTION D'INCOHÉRENCES ---")
    print(version["question"])
    for lettre in version["choix"]:
        print(" "+lettre+". "+version["choix"][lettre])
    tentatives=0
    while tentatives<3:
        r=input("Votre choix (A, B ou C) : ").strip().upper()
        if r not in version["choix"]:
            print("Choix invalide.")
        elif r==version["bonne_reponse"]:
            detective["score"]+=10
            print("Incohérence identifiée : vous savez désormais interpréter ces éléments.")
            return True
        else:
            detective["score"]-=3
            tentatives+=1
            print("Ce n'est pas ça (-3 points).")
    print("Bonne réponse :",version["bonne_reponse"]+". "+version["choix"][version["bonne_reponse"]])
    return False

def _afficher_chronologie(e):
    for x in e["evenements"]:
        print(" "+x["heure"]+" — "+x["evenement"])

def horaires(detective):
    e=_charger_enigme("E04")
    print("\n--- RECONSTRUCTION D'HORAIRES ---")
    items=list(e["evenements"])
    random.shuffle(items)
    print("Six événements ont été extraits des journaux techniques.")
    print("Remettez-les dans l'ordre chronologique en tapant leurs lettres (ex : a b c d e f).")
    for x in items:
        print(" "+x["lettre"]+") "+x["evenement"])
    bonne=" ".join([x["lettre"] for x in e["evenements"]])
    for n in range(3):
        r=input("Ordre chronologique : ").strip().lower().replace(","," ")
        r=" ".join(r.split())
        if r==bonne:
            detective["score"]+=10
            print("Chronologie validée :")
            _afficher_chronologie(e)
            return True
        detective["score"]-=3
        print("Ordre incorrect (-3 points).")
        if n<2 and e.get("indice"):
            print("Indice :",e["indice"])
    print("Chronologie correcte :")
    _afficher_chronologie(e)
    return False
