from utils import charger_fichier,trier
from personnages import VISITEURS,CODES

def choisir_indices(type_affaire):
    if type_affaire=="faux_vol":
        return ["I01","I07","I09","I10"]
    resultat=["I01","I02","I03","I04","I05","I06","I07"]
    if type_affaire=="mise_en_scene":
        resultat.append("I08")
    return resultat

def _cibles(role,verite):
    implique=[]
    innocente=[]
    coupable=verite["coupable_principal"]
    complice=verite["complice"]
    piege=verite["innocente"]
    if role in ("contournement_alarme","temoignage_contradictoire"):
        cible=complice if complice else coupable
        if cible:
            implique.append(cible)
    elif role in ("empreinte_gants","chronologie_trou"):
        if coupable:
            implique.append(coupable)
    elif role=="extrait_camera":
        cible=piege if verite["type_affaire"]=="mise_en_scene" else coupable
        if cible:
            implique.append(cible)
    elif role=="mise_en_scene":
        if piege:
            implique.append(piege)
    elif role=="alibi_solide":
        for p in VISITEURS:
            if p[0]!=coupable and p[0]!=piege:
                innocente.append(p[0])
    elif role=="faux_vol":
        for p in VISITEURS:
            innocente.append(p[0])
    return implique,innocente

def cartes_trouvees(detective,verite):
    cartes=[]
    for i in charger_fichier("indices.json"):
        if i["id"] in detective["indices_trouves"]:
            implique,innocente=_cibles(i["role"],verite)
            carte=dict(i)
            carte["implique"]=implique
            carte["innocente"]=innocente
            cartes.append(carte)
    return cartes

def analyser(detective,verite):
    scores=dict(verite["scores_de_base"])
    for carte in cartes_trouvees(detective,verite):
        for c in carte["implique"]:
            if c in scores:
                scores[c]=min(100,max(0,scores[c]+15))
        for c in carte["innocente"]:
            if c in scores:
                scores[c]=min(100,max(0,scores[c]-20))
    detective["hypotheses"]=[]
    for c,s in trier(scores):
        nom=CODES.get(c,c)
        if s>=70:
            detective["hypotheses"].append(nom+" : très suspect — concentrez vos recherches.")
        elif s>=45:
            detective["hypotheses"].append(nom+" : suspect — à interroger en priorité.")
        elif s<=10:
            detective["hypotheses"].append(nom+" : quasiment innocenté.")
    return scores

def afficher_cartes(detective,verite):
    for carte in cartes_trouvees(detective,verite):
        print("\n ◈ "+carte["titre"])
        print(" "+carte["texte"])

def afficher_scores(scores):
    print("\n--- Scores de suspicion (sur 100) ---")
    rang=0
    for c,s in trier(scores):
        marque=" ◄" if rang==0 else ""
        print(" "+CODES.get(c,c)+" "+str(s)+marque)
        rang+=1
