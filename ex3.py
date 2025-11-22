class Contact:
    def __init__(self, nom: str, telephone: str, email: str):
        self.nom = nom
        self.telephone = telephone
        self.email = email

    @property
    def initiale(self) -> str:
        """Retourne la première lettre du nom en majuscule."""
        return self.nom[0].upper()

    def __str__(self):
        return f"{self.nom} — {self.telephone} — {self.email}"
from contact import Contact

class Carnet:
    def __init__(self):
        self._contacts = []  # attribut privé

    def ajouter(self, contact: Contact):
        self._contacts.append(contact)

    def recherche(self, fragment: str):
        """Retourne une liste de contacts dont le nom contient le fragment (insensible à la casse)."""
        fragment = fragment.lower()
        return [c for c in self._contacts if fragment in c.nom.lower()]

    def afficher_tous(self):
        for contact in self._contacts:
            print(contact)

    @property
    def nombre_contacts(self):
        """Lecture seule : nombre total de contacts."""
        return len(self._contacts)
from carnet import Carnet
from contact import Contact

c = Carnet()
c.ajouter(Contact("Amina Saidi", "0612345678", "amina@example.com"))
c.ajouter(Contact("Youssef Belkhou", "0699988877", "youssef@example.com"))
c.ajouter(Contact("Said Toumi", "0677001122", "said@example.com"))

# Recherche
resultat = c.recherche("sa")
for contact in resultat:
    print(contact.nom, contact.telephone)

#  afficher tous les contacts
print("\nTous les contacts :")
c.afficher_tous()

#  afficher le nombre total de contacts
print(f"\nNombre total de contacts : {c.nombre_contacts}")
