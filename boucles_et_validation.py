# Lab 4 - Boucles (while / for), conditions, break, for...else, enumerate() et validation

def limiter_saisies_while(max_entrees: int = 10) -> list[str]:
    """Exemple de boucle while limitée par un compteur et break."""
    entrees = []
    compteur = 0
    while True:
        if compteur == max_entrees:
            break
        valeur = input(f"Entrée #{compteur + 1} (ou 'stop') : ").strip()
        compteur += 1
        if valeur.lower() == "stop":
            break
        entrees.append(valeur)
    return entrees


def verifier_notes(notes: list[float], seuil: float = 10.0) -> None:
    """Parcourt les notes avec enumerate (start=1), affiche le statut et utilise for...else."""
    for index, note in enumerate(notes, start=1):
        if note < 0 or note > 20:
            print(f"Note #{index} invalide ({note}) : arrêt de la vérification.")
            break
        statut = "Admis" if note >= seuil else "Refusé"
        print(f"#{index} -> note={note} : {statut}")
    else:
        print("Toutes les notes ont été vérifiées sans entrée invalide.")


def filtrer_messages(messages: list[str], mot_cle: str = "stop") -> None:
    """Évite de réafficher le mot-clé d'arrêt à l'intérieur de la boucle."""
    mot_cle_normalise = mot_cle.strip().lower()
    for msg in messages:
        if msg.strip().lower() != mot_cle_normalise:
            print("Message :", msg)


def est_flottant_valide(texte: str) -> bool:
    """Valide une chaîne représentant un nombre flottant (évite isdigit() pour décimales/signes)."""
    try:
        float(texte.strip().replace(",", "."))
        return True
    except ValueError:
        return False


if __name__ == "__main__":
    filtrer_messages(["Bonjour", "STOP", "Tout va bien"], mot_cle="stop")
    verifier_notes([12.0, 8.5, 14.0], seuil=10.0)

    saisie = input("Entrez une note (ex. 12.5 ou -3) : ")
    if est_flottant_valide(saisie):
        print("Nombre flottant valide :", float(saisie.strip().replace(",", ".")))
    else:
        print("Entrée flottante invalide.")
