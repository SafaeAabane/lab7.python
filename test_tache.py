from tache import Tache

t = Tache("Rapport", "Première version")
t.mettre_a_jour("Deuxième version")
t.mettre_a_jour("Version finale")

print("\nDescription actuelle :", t.description)
print("Historique :")
t.afficher_historique()