from datetime import datetime
import copy


class ValidationMixin:
    def valider(self):
        if not getattr(self, "titre", None) or not self.titre.strip():
            raise ValueError("Titre obligatoire.")


class HistoriqueMixin:
    def init_historique(self):
        self.historique = []

    def enregistrer_historique(self):
        self.historique.append(copy.deepcopy(self.description))

    def afficher_historique(self):
        for i, version in enumerate(self.historique, 1):
            print(f"Version {i} : {version}")


class JournalisationMixin:
    def journaliser(self, message):
        print(f"[{datetime.now()}] {message}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description=""):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.init_historique()
        self.valider()
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, nouvelle_description):
        self.enregistrer_historique()
        self.description = nouvelle_description
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'")