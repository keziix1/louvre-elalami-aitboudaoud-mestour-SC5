import json
import os
import time

def chemin(nom):
    return os.path.join("data",nom)

def charger_fichier(nom):
    with open(chemin(nom),encoding="utf-8") as f:
        return json.load(f)

def ecrire_json(donnees,nom):
    with open(chemin(nom),"w",encoding="utf-8") as f:
        json.dump(donnees,f,ensure_ascii=False,indent=4)

def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"),"a",encoding="utf-8") as f:
        f.write("["+time.strftime("%d/%m/%Y %H:%M:%S")+"] "+message+"\n")

def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"),"w",encoding="utf-8") as f:
        f.write(contenu)

def trier(scores):
    resultat=list(scores.items())
    for i in range(len(resultat)):
        for j in range(i+1,len(resultat)):
            if resultat[j][1]>resultat[i][1]:
                resultat[i],resultat[j]=resultat[j],resultat[i]
    return resultat
