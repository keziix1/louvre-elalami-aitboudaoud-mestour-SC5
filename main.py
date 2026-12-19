import time
from jeu import debuter_enquete

def titre():
    print("="*50)
    print("LE MYSTÈRE DU LOUVRE")
    print("Enquête dans la Galerie d'Apollon")
    print("Quatre bijoux ont disparu une nuit de mars...")
    print("="*50)

def main():
    nom=input("Nom du détective : ").strip()
    while not nom:
        print("Le nom ne peut pas être vide.")
        nom=input("Nom du détective : ").strip()
    detective={"nom":nom,"chapitre":1,"score":0,"suspects_identifies":[],"indices_trouves":[]}
    titre()
    time.sleep(1)
    print("Bonne chance, Détective "+nom+" !")
    time.sleep(1)
    debuter_enquete(detective)

if __name__=="__main__":
    main()
