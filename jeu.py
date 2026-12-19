import random
from utils import charger_fichier,ecrire_json,noter_au_journal,remplacer_rapport
from personnages import VISITEURS,EMPLOYES,CODES
from indices import choisir_indices,afficher_cartes,afficher_scores,analyser
from mini_jeux import enigme_logique,mots_cles,incoherence,horaires
from enquete import interroger
import sauvegarde

def entrer():
    input("\nAppuyez sur Entrée pour continuer...")

def _banniere(texte):
    print("\n"+"="*62)
    print(texte)
    print("="*62)

def _montant(n):
    return f"{n:,}".replace(","," ")

def _generer_partie():
    visiteurs=charger_fichier("visiteurs.json")
    employes=charger_fichier("employes.json")
    objets=charger_fichier("objets_voles.json")
    type_affaire=random.choice(["voleur_unique","voleur_complice","mise_en_scene","faux_vol"])
    coupable=None if type_affaire=="faux_vol" else random.choice(visiteurs)["code"]
    complice=random.choice(employes)["code"] if type_affaire=="voleur_complice" else None
    innocente=None
    if type_affaire=="mise_en_scene":
        candidats=[p["code"] for p in visiteurs if p["code"]!=coupable]
        innocente=random.choice(candidats)
    scores={}
    for p in visiteurs+employes:
        scores[p["code"]]=random.randint(5,30)
    total=0
    for o in objets:
        total+=o["valeur_estimee"]
    v={"coupable_principal":coupable,"complice":complice,"type_affaire":type_affaire,"innocente":innocente,"vol_au_depart":total,"scores_de_base":scores}
    ecrire_json(v,"verite_partie.json")
    return v

def _afficher_etat(d,v):
    noms=[CODES.get(c,c) for c in d["suspects_identifies"]]
    print("--- État de l'enquête — Chapitre "+str(d["chapitre"])+" ---")
    print("Score du détective : "+str(d["score"]))
    print("Suspects identifiés ("+str(len(noms))+"/"+str(len(VISITEURS))+") : "+", ".join(noms))
    print("Indices trouvés ("+str(len(d["indices_trouves"]))+"/"+str(len(choisir_indices(v["type_affaire"])))+") : "+", ".join(d["indices_trouves"]))

def _relever_indice(d,code,v):
    if code in choisir_indices(v["type_affaire"]) and code not in d["indices_trouves"]:
        d["indices_trouves"].append(code)
        print(" [+ Indice "+code+" ajouté à votre dossier]")
        noter_au_journal("Indice découvert : "+code)
        return True
    return False

def _chapitre1(d,c,v):
    _banniere("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print("« Détective "+d["nom"]+", il faut venir immédiatement ! Cette nuit, la Galerie")
    print("d'Apollon a été dérobée. Quatre pièces majeures ont disparu. »")
    print("\nListe des pièces disparues :")
    for o in charger_fichier("objets_voles.json"):
        emplacement=o.get("emplacement","Galerie d'Apollon")
        print(" • "+o["id"]+" — "+o["nom"]+" — vitrine "+o["vitrine"]+", "+emplacement+" — "+_montant(o["valeur_estimee"])+" €")
    print("\nValeur totale estimée : "+_montant(v["vol_au_depart"])+" €")
    print("\nVous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme")
    print("neutralisé, et un personnel sous le choc. L'enquête commence.")
    noter_au_journal("Début de l'enquête : "+d["nom"])
    d["chapitre"]=2
    entrer()

def _chapitre2(d,c,v):
    _banniere("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    vitrines=[o["vitrine"] for o in charger_fichier("objets_voles.json")]
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures "+", ".join(vitrines)+" présentent des micro-rayures récentes,")
    print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
    _relever_indice(d,"I01",v)
    print("Seule une personne connaissant le code de maintenance a pu agir ainsi.")
    print("Le directeur vous confie les accès : « Ouvrez la salle des caméras. »")
    if enigme_logique(d):
        print("La salle des caméras est ouverte. Les images sont copiées ;")
        print("leur analyse sera disponible au chapitre 4.")
        noter_au_journal("Salle des caméras ouverte avec le code.")
    else:
        print("La porte cède. Les images sont copiées ; leur analyse sera disponible au chapitre 4.")
        noter_au_journal("Salle des caméras ouverte au pied-de-biche.")
    d["chapitre"]=3
    entrer()

def _afficher_codes():
    print("Visiteurs :")
    for p in VISITEURS:
        print(" "+p[0]+" — "+p[1]+" ("+p[2]+")")
    print("Employés :")
    for p in EMPLOYES:
        print(" "+p[0]+" — "+p[1]+" ("+p[2]+")")

def _chapitre3(d,c,v):
    _banniere("CHAPITRE 3 — INTERROGATOIRES")
    print(str(len(VISITEURS))+" visiteurs étaient présents au musée durant la nuit,")
    print(str(len(EMPLOYES))+" employés étaient de service.")
    _afficher_codes()
    print("\nTapez un code (V01 à V07, E01 à E05), 'aide' pour rappeler la liste,")
    print("ou 'suite' pour passer à la suite.")
    while True:
        saisie=input("Code : ").strip()
        if saisie.lower()=="suite":
            break
        elif saisie.lower()=="aide":
            _afficher_codes()
        elif saisie.upper() in CODES:
            interroger(d,saisie.upper(),v,c)
        else:
            print("Code inconnu. Tapez 'aide' pour voir la liste.")
    print("\nAvant de quitter le musée, un gardien vous remet le registre de nuit")
    print("retrouvé sur une clé USB dans le bureau de la sécurité.")
    _relever_indice(d,"I03",v)
    if mots_cles(d):
        _relever_indice(d,"I04",v)
        noter_au_journal("Mini-jeu mots-clés réussi.")
    else:
        print("Le registre reste inexploitable.")
        noter_au_journal("Mini-jeu mots-clés échoué : registre inexploitable.")
    if _relever_indice(d,"I05",v):
        print("En recoupant les déclarations, vous repérez une contradiction nette.")
    noter_au_journal("Fin des interrogatoires : "+str(len(c["interroges"]))+" personne(s) interrogée(s).")
    d["chapitre"]=4
    entrer()

def _chapitre4(d,c,v):
    _banniere("CHAPITRE 4 — ANALYSE DES INDICES")
    print("Le laboratoire et le service vidéo rendent leurs conclusions :")
    _relever_indice(d,"I02",v)
    _relever_indice(d,"I06",v)
    if v["type_affaire"]=="mise_en_scene":
        _relever_indice(d,"I08",v)
    afficher_cartes(d,v)
    print("\nUn détail vous chiffonne dans le dossier. Examinez les incohérences.")
    incoherence(d,v)
    scores=analyser(d,v)
    print("\nVous confrontez chaque indice aux emplois du temps : les scores évoluent.")
    afficher_scores(scores)
    noter_au_journal("Analyse des indices effectuée.")
    d["chapitre"]=5
    entrer()

def _chapitre5(d,c,v):
    _banniere("CHAPITRE 5 — RECONSTITUTION CHRONOLOGIQUE")
    print("Les journaux techniques de la nuit sont enfin exploitables.")
    if horaires(d):
        _relever_indice(d,"I07",v)
        if v["type_affaire"]=="faux_vol":
            _relever_indice(d,"I09",v)
        noter_au_journal("Chronologie reconstituée.")
    else:
        noter_au_journal("Chronologie non reconstituée.")
    afficher_cartes(d,v)
    d["chapitre"]=6
    entrer()

def _demander_code(question,codes):
    r=input(question).strip().upper()
    while r!="AUCUN" and r not in codes:
        print("Code invalide.")
        r=input(question).strip().upper()
    return None if r=="AUCUN" else r

def _chapitre6(d,c,v):
    _banniere("CHAPITRE 6 — ACCUSATION FINALE")
    if v["type_affaire"]=="faux_vol":
        _relever_indice(d,"I10",v)
    scores=analyser(d,v)
    afficher_scores(scores)
    print("\nLe procureur attend votre mandat. Qui est le coupable ?")
    a=_demander_code("Coupable (V01 à V07, ou 'aucun') : ",[p[0] for p in VISITEURS])
    b=None
    if a is not None:
        b=_demander_code("Complice (E01 à E05, ou 'aucun') : ",[p[0] for p in EMPLOYES])
    _conclure(d,c,v,a,b)

def _conclure(d,c,v,code_accuse,code_complice):
    vrai,comp=v["coupable_principal"],v["complice"]
    if v["type_affaire"]=="faux_vol":
        resultat="affaire_resolue" if code_accuse is None else "erreur_judiciaire"
    elif code_accuse is None:
        resultat="affaire_non_resolue"
    elif code_accuse!=vrai:
        resultat="erreur_judiciaire"
    elif comp:
        resultat="affaire_resolue" if code_complice==comp else "coupable_trouve_complice_manquant"
    else:
        resultat="affaire_resolue" if code_complice is None else "erreur_judiciaire"
    points={"affaire_resolue":60,"coupable_trouve_complice_manquant":30,"erreur_judiciaire":10,"affaire_non_resolue":5}
    d["score"]+=points[resultat]
    messages={
        "affaire_resolue":"Bravo ! Votre enquête est exemplaire : la justice peut être rendue au Louvre.",
        "coupable_trouve_complice_manquant":"Le coupable est arrêté, mais son complice reste libre au sein du musée.",
        "erreur_judiciaire":"Votre accusation est fausse : une personne innocente est inquiétée et la vérité vous échappe.",
        "affaire_non_resolue":"Faute d'accusation, le parquet classe l'affaire sans suite."
    }
    _banniere("VERDICT")
    print(" "+messages[resultat])
    print(" Type d'affaire réel : "+v["type_affaire"])
    print(" Coupable réel : "+(CODES.get(vrai,vrai) if vrai else "aucun"))
    print(" Complice réel : "+(CODES.get(comp,comp) if comp else "aucun"))
    print(" Score final du détective : "+str(d["score"]))
    rapport="Détective : "+d["nom"]+"\nType d'affaire : "+v["type_affaire"]+"\nCoupable réel : "+str(vrai)+"\nComplice réel : "+str(comp)+"\nAccusation : "+str(code_accuse)+"\nComplice accusé : "+str(code_complice)+"\nDénouement : "+resultat+"\nScore final : "+str(d["score"])+"\n"
    remplacer_rapport(rapport)
    noter_au_journal("Fin : "+resultat+" ; score "+str(d["score"]))
    print("\nRapport final enregistré dans data/rapport_final.txt")
    print("Journal de bord enregistré dans data/journal_enquete.txt")
    print("Merci d'avoir enquêté, Détective "+d["nom"]+".")

def debuter_enquete(d):
    if sauvegarde.verifier() and input("Sauvegarde trouvée. Reprendre ? (o/n) : ").strip().lower()=="o":
        d,c,v=sauvegarde.charger()
        print("Reprise de l'enquête du Détective "+d["nom"]+".")
        _afficher_etat(d,v)
    else:
        c={"interroges":[]}
        v=_generer_partie()
    print("Enquête menée par le Détective "+d["nom"]+".")
    chapitres={1:_chapitre1,2:_chapitre2,3:_chapitre3,4:_chapitre4,5:_chapitre5,6:_chapitre6}
    while d["chapitre"]<=6:
        n=d["chapitre"]
        chapitres[n](d,c,v)
        if n<6:
            sauvegarde.sauvegarder(d,c,v)
        else:
            sauvegarde.effacer()
            d["chapitre"]=7
