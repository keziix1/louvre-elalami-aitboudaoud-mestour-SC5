from utils import charger_fichier

def _lire_personnages(nom_fichier):
    resultat=[]
    for p in charger_fichier(nom_fichier):
        resultat.append((p["code"],p["nom"],p["role"]))
    return tuple(resultat)

VISITEURS=_lire_personnages("visiteurs.json")
EMPLOYES=_lire_personnages("employes.json")
CODES={}
for p in VISITEURS+EMPLOYES:
    CODES[p[0]]=p[1]
