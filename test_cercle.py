from cercle import Cercle

c = Cercle(5.0)
print(c.aire())

try:
    c.rayon = -10
except ValueError as e:
    print(f"Erreur interceptée : {e}")