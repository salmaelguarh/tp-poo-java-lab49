from convertisseur import Convertisseur

# Appel sans instance
print(Convertisseur.vers_dh(100))

# Modification du taux via méthode de classe
Convertisseur.changer_taux(11.0)
print(Convertisseur.depuis_dh(110))

# Création d'une instance (pas nécessaire ici, mais possible)
conv = Convertisseur()
print(conv.vers_dh(50))