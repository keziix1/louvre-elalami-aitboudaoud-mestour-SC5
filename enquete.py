import random
from utils import charger_fichier,noter_au_journal
from personnages import VISITEURS,EMPLOYES

def trouver_personne(code):
    for p in VISITEURS:
        if p[0]==code:
            return "visiteur",p[1],p[2]
    for p in EMPLOYES:
        if p[0]==code:
            return "employe",p[1],p[2]
    return None,None,None

def interroger(detective,code,verite,contexte):
    categorie,nom,role=trouver_personne(code)
    if categorie is None:
        print("Code inconnu.")
        return
    fiche={}
    for p in charger_fichier("temoignages.json"):
        if p["code"]==code:
            fiche=p
    implique=code==verite["coupable_principal"] or code==verite["complice"]
    branche="coupable" if implique else "innocent"
    print("\nVous interrogez "+nom+", "+role+".")
    print(" "+nom+" déclare : « "+random.choice(fiche[branche])+" »")
    attitude="nerveux" if implique else "calme"
    if random.randint(1,10)<=3:
        attitude="calme" if attitude=="nerveux" else "nerveux"
    if attitude=="calme":
        print(" (Micro-attitude : le témoin est calme et répond avec précision.)")
    else:
        print(" (Micro-attitude : le témoin est nerveux et évite votre regard.)")
    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"]+=5
    if categorie=="visiteur" and code not in detective["suspects_identifies"]:
        detective["suspects_identifies"].append(code)
    noter_au_journal("Interrogatoire de "+nom+" ("+code+").")
