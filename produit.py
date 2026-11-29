# Programme principal : convertisseur de devises
import api
import donnees
import calculs

devise1 = input("Devise de départ : ")
devise2 = input("Devise d'arrivée : ")
try:
    montant = float(input("Montant à convertir : "))
    if montant <= 0:
        print("Le montant doit être positif.")
    else:
        infos = api.obtenir_taux(devise1, devise2)
        if infos is not None:
            resultat = calculs.convertir(montant, infos)
            elements = donnees.charger()
            elements.append({
                "devise1": devise1.upper(),
                "devise2": devise2.upper(),
                "montant": montant,
                "taux": infos,
                "resultat": resultat
            })
            donnees.sauvegarder(elements)
            print("--------------------------")
            print("Résultat de conversion")
            print("--------------------------")
            print(f"{montant} {devise1.upper()} = {resultat:.2f} {devise2.upper()}")
            print("Conversion enregistrée avec succès.")
except ValueError:
    print("Veuillez saisir un montant valide.")
