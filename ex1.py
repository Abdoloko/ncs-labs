class CompteurPage:
    # Attribut de classe
    total_visites = 0

    def __init__(self, url: str):
        self.url = url
        CompteurPage.total_visites += 1  # Incrémente le compteur global

        # Extension : attribut d’instance pour le compteur individuel
        self.visites_par_page = 0

    def afficher_stats(self) -> str:
        return f"Page {self.url} — visites globales : {CompteurPage.total_visites}"

    def enregistrer_lecture(self):
        """Incrémente le compteur local pour cette page."""
        self.visites_par_page += 1
from compteur_page import CompteurPage

p1 = CompteurPage("https://example.com/")
p2 = CompteurPage("https://example.com/blog")
p3 = CompteurPage("https://example.com/contact")

for p in (p1, p2, p3):
    print(p.afficher_stats())

# Test extension : compter les lectures
p1.enregistrer_lecture()
p1.enregistrer_lecture()
p2.enregistrer_lecture()

print("\n--- Lectures par page ---")
print(f"{p1.url} -> {p1.visites_par_page} lecture(s)")
print(f"{p2.url} -> {p2.visites_par_page} lecture(s)")
print(f"{p3.url} -> {p3.visites_par_page} lecture(s)")
