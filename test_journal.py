from journal import JournalTaches

with JournalTaches("taches_demo.txt") as journal:
    journal.ajouter_tache("Réviser la POO")
    journal.ajouter_tache("Faire le TP 1")
# Le fichier est fermé automatiquement ici

# Vérification du contenu
with open("taches_demo.txt", "r", encoding="utf-8") as f:
    print(f.read())