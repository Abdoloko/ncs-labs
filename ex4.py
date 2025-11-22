from math import pi

class Cercle:
    def __init__(self, rayon: float):
        self._rayon = None  # initialisation propre
        self.rayon = rayon  # passe par la validation de la propriété

    @property
    def rayon(self):
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float):
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        self._rayon = valeur

    @property
    def perimetre(self):
        """Retourne le périmètre du cercle (2πr)."""
        return 2 * pi * self._rayon

    @property
    def surface(self):
        """Retourne l'aire du cercle (πr²)."""
        return pi * (self._rayon ** 2)

    def agrandir(self, pourcentage: float):
        """Augmente le rayon de p %. Exemple : 20 -> rayon * 1.20"""
        self.rayon *= (1 + pourcentage / 100)
from cercle import Cercle
from math import pi

c = Cercle(3)
print(c.perimetre)  # 2πr
print(c.surface)    # πr²

try:
    c.rayon = -5
except ValueError as e:
    print("Erreur capturée :", e)

# Test extension : augmenter le rayon
c.agrandir(50)  # +50%
print("\nAprès agrandissement de 50% :")
print("Rayon :", c.rayon)
print("Périmètre :", c.perimetre)
print("Surface :", c.surface)
