import os
import time
from utils import charger_fichier,ecrire_json,chemin

def verifier():
    fichier=chemin("sauvegarde.json")
    if not os.path.exists(fichier) or os.path.getsize(fichier)==0:
        return False
    d=charger_fichier("sauvegarde.json")
    for cle in ("detective","contexte","verite"):
        if d.get(cle) is None:
            return False
    return True

def charger():
    d=charger_fichier("sauvegarde.json")
    return d["detective"],d["contexte"],d["verite"]

def sauvegarder(detective,contexte,verite):
    ecrire_json({"detective":detective,"contexte":contexte,"verite":verite,"sauvegarde_le":time.strftime("%d/%m/%Y %H:%M:%S")},"sauvegarde.json")

def effacer():
    ecrire_json({"detective":None,"contexte":None,"verite":None,"sauvegarde_le":None},"sauvegarde.json")
