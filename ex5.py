from datetime import datetime

class JournalTaches:

    def __enter__(self):
        # Ouverture du fichier en mode ajout
        self._fichier = open("journal.txt", "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str):
        """Enregistre une tâche avec un timestamp ISO."""
        horodatage = datetime.now().isoformat()
        self._fichier.write(f"{horodatage} — {tache}\n")

    def __exit__(self, exc_type, exc, tb):
        # Fermeture automatique du fichier, quoi qu'il arrive
        self._fichier.close()

    @classmethod
    def lire(cls):
        """Affiche l'historique en ordre chronologique inverse."""
        try:
            with open("journal.txt", "r", encoding="utf-8") as f:
                lignes = f.readlines()
        except FileNotFoundError:
            print("Aucun journal trouvé.")
            return
        
        for ligne in reversed(lignes):
            print(ligne.rstrip())
from journal import JournalTaches
from time import sleep

with JournalTaches() as journal:
    journal.enregistrer("Préparer la réunion du projet X")
    sleep(1)
    journal.enregistrer("Faire la revue de code")
    sleep(1)
    journal.enregistrer("Envoyer le rapport hebdomadaire")

print("\n--- Historique (ordre inverse) ---")
JournalTaches.lire()
