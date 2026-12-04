import random
from datetime import date, timedelta
from base import Base, moteur
from modeles import Rapport
from main import recevoir_rapport, CATEGORIES_NOTEES
from config_criteres import MAPPING_POSTES, CRITERES_EVALUATION


# region DONNEES FICTIVES

random.seed(42)  # le même "hasard" à chaque fois : la démo est toujours identique

# joueurs inventés (aucun vrai joueur)
JOUEURS = [
    {"prenom": "Lucas", "nom": "Moreau", "naissance": "2007-05-12", "nationalite": "France", "club": "FC Metz", "equipe": "U19", "pied": "Droit", "poste1": "MC"},
    {"prenom": "Yanis", "nom": "Benali", "naissance": "2008-01-23", "nationalite": "France", "club": "RC Lens", "equipe": "U17", "pied": "Gauche", "poste1": "DG"},
    {"prenom": "Ibrahima", "nom": "Sarr", "naissance": "2006-09-04", "nationalite": "Sénégal", "club": "Stade de Reims", "equipe": "Réserve", "pied": "Droit", "poste1": "BU"},
    {"prenom": "Théo", "nom": "Garnier", "naissance": "2007-11-30", "nationalite": "France", "club": "AS Saint-Étienne", "equipe": "U19", "pied": "Droit", "poste1": "DCD"},
    {"prenom": "Enzo", "nom": "Ricci", "naissance": "2008-03-17", "nationalite": "Italie", "club": "OGC Nice", "equipe": "U17", "pied": "Gauche", "poste1": "MOC"},
    {"prenom": "Kylian", "nom": "Mendy", "naissance": "2006-07-08", "nationalite": "France", "club": "Montpellier HSC", "equipe": "Réserve", "pied": "Droit", "poste1": "AD"},
    {"prenom": "Noah", "nom": "Lefèvre", "naissance": None, "nationalite": "Belgique", "club": "Standard de Liège", "equipe": "U19", "pied": None, "poste1": "MDC"},
    {"prenom": "Adam", "nom": "Haddad", "naissance": "2007-02-14", "nationalite": "Maroc", "club": "FC Nantes", "equipe": "U19", "pied": "Gauche", "poste1": "AG"},
]

ADVERSAIRES = ["Paris FC", "Toulouse FC", "Stade Rennais", "Girondins de Bordeaux", "AJ Auxerre", "Le Havre AC"]
COMPETITIONS = ["Championnat National U19", "Championnat National U17", "Coupe Gambardella", "National 2"]
RECOMMANDATIONS = ["Écarter", "À revoir", "Suivre de près", "Prioritaire", "À signer"]



# region FABRICATION

# notes au hasard : 70 % notées, 10 % N.O., 20 % pas encore observées
def notes_au_hasard(poste: str) -> dict:
    criteres = CRITERES_EVALUATION.get(MAPPING_POSTES[poste], {})
    notes = {}
    for categorie in CATEGORIES_NOTEES:
        for critere in criteres.get(categorie, {}):
            tirage = random.random()  # un nombre entre 0 et 1
            if tirage < 0.70:
                notes[critere] = random.randint(2, 5)
            elif tirage < 0.80:
                notes[critere] = "NO"
            # sinon : pas de note -> "À observer"
    return notes


# un rapport fictif pour un joueur, à une date donnée
def rapport_fictif(joueur: dict, date_match: date) -> Rapport:
    return Rapport.model_validate({
        "joueur": {cle: valeur for cle, valeur in joueur.items() if cle != "poste1"},
        "postesJoueur": {"poste1": joueur["poste1"], "aisance1": "Naturel"},
        "observation": {
            "date": date_match,
            "adversaire": random.choice(ADVERSAIRES),
            "competition": random.choice(COMPETITIONS),
            "lieu": random.choice(["Domicile", "Extérieur", "Neutre"]),
            "duree": random.choice([45, 70, 90]),
            "support": random.choice(["Au stade", "Vidéo"]),
        },
        "notes": notes_au_hasard(joueur["poste1"]),
        "commentaires": {"Technique": "Commentaire de démonstration."},
        "recommandation": random.choice(RECOMMANDATIONS),
        "resume": "Rapport fictif créé pour la démo.",
    })


# efface la base, la recrée et la remplit
def recreer_base():
    Base.metadata.drop_all(moteur)    # supprime les 3 tables (et leurs lignes)
    Base.metadata.create_all(moteur)  # les recrée, vides
    nombre = 0
    for joueur in JOUEURS:
        for _ in range(random.randint(1, 3)):  # 1 à 3 rapports par joueur
            date_match = date(2026, 9, 1) + timedelta(days=random.randint(0, 90))
            recevoir_rapport(rapport_fictif(joueur, date_match))
            nombre = nombre + 1
    print(f"Base de démo recréée : {len(JOUEURS)} joueurs, {nombre} rapports.")

# endregion


recreer_base()

# endregion