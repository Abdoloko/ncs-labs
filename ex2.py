from datetime import datetime

class Article:
    def __init__(self, reference: str, designation: str, prix_ht: float, stock: int):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    def valeur_stock(self) -> float:
        """Retourne la valeur du stock : prix * quantité."""
        return self.prix_ht * self.stock

    def approvisionner(self, qte: int):
        """Augmente le stock et journalise dans un fichier."""
        self.stock += qte
        with open("mouvements.log", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] +{qte} unités pour {self.reference} ({self.designation})\n")

    def __str__(self):
        return (f"Réf {self.reference} — {self.designation} : "
                f"{self.stock} unités à {self.prix_ht} € HT")
from article import Article

# Création des articles
a1 = Article("A1", "Clé USB", 5.0, 10)
a2 = Article("A2", "Souris gaming", 25.0, 5)
a3 = Article("A3", "Clavier mécanique", 70.0, 2)

articles = (a1, a2, a3)

# Affichage
for a in articles:
    print(a)

# Calcul de l'inventaire total
total = sum(a.valeur_stock() for a in articles)
print(f"\nValeur d’inventaire : {total:.2f} €")

# Exemple extension : approvisionnement
a2.approvisionner(3)
print(f"\nAprès approvisionnement : {a2}")
