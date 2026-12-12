from produit import Produit

p1 = Produit("Café", 5.5, 10, ["boisson", "chaud"])
p2 = Produit("Café", 5.5, 10, ["boisson", "chaud"])

print(p1)
print(p1 == p2)
print(p1.valeur_totale())

p3 = Produit("Thé", 3.0)
print(p3.tags)
p3.tags.append("infusion")
p4 = Produit("Sucre", 2.0)
print(p3.tags)  
print(p4.tags)