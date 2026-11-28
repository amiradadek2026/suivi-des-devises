
import requests

# Module API
# Recuperer les taux de change


def obtenir_taux(devise1, devise2):

    url = "https://api.frankfurter.dev/v2/rate/" + devise1.lower() + "/" + devise2.lower()

    try:
        response = requests.get(url, timeout=10)

        print("Code HTTP :", response.status_code)

        if response.status_code != 200:
            print("Erreur : devise invalide ou serveur indisponible.")
            return None

        data = response.json()
        print("Reponse API :", data)

        return data["rate"]

    except requests.exceptions.RequestException as e:
        print("Erreur de connexion :", e)
        return None

    except (KeyError, ValueError, TypeError):
        print("Erreur : format de reponse API invalide.")
        return None


# Test du module
if __name__ == "__main__":
    print("Test de l'API en cours...")

    taux = obtenir_taux("EUR", "USD")

    if taux is not None:
        print("1 EUR =", taux, "USD")
    else:
        print("Impossible de recuperer le taux.")
