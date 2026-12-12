import gc
from ressource import Ressource

# Création de l'objet
r = Ressource("Fichier de données")
r.utiliser()

# Suppression explicite
del r

# Forçage du garbage collector
gc.collect()