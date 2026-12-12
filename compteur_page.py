class CompteurPage:
    # Attribut de classe : partagé par toutes les instances
    total_visites = 0

    def __init__(self, nom_page):
        # Attribut d'instance : unique à chaque objet
        self.nom_page = nom_page
        self.visites = 0
        # On incrémente le compteur global à la création
        CompteurPage.total_visites += 1

    def ajouter_visite(self):
        self.visites += 1
        CompteurPage.total_visites += 1

    def afficher_statistiques(self):
        return f"Page '{self.nom_page}': {self.visites} visites. Total global: {CompteurPage.total_visites}"
   