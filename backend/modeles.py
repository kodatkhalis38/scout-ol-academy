from typing import Literal
from pydantic import BaseModel, Field
from datetime import date


# region MODELES DU RAPPORT

# les seuls pieds acceptés (mêmes choix que les boutons)
Pied = Literal["Droit", "Gauche", "NO"]
Aisance = Literal["Naturel", "Compétent", "Dépanne", ""]
Lieu = Literal["Domicile", "Extérieur", "Neutre", ""]
Support = Literal["Au stade", "Vidéo"]
Note = Literal[1, 2, 3, 4, 5, "NO"]
Recommandation = Literal["Écarter", "À revoir", "Suivre de près", "Prioritaire", "À signer"]


# ce qu'on sait du joueur
class Joueur(BaseModel):
    prenom: str = ""
    nom: str = Field(min_length=1)  # au moins 1 lettre
    naissance: date | None = None
    nationalite: str = ""
    club: str = ""
    equipe: str = ""
    pied: Pied | None = None

# les postes du joueur
class PostesJoueur(BaseModel):
    poste1: str = Field(min_length=1)  # obligatoire : il choisit les critères
    aisance1: Aisance = ""
    poste2: str = ""
    aisance2: Aisance = ""
    poste3: str = ""
    aisance3: Aisance = ""

# le contexte du match
class Observation(BaseModel):
    date: date  # obligatoire
    adversaire: str = ""
    competition: str = ""
    lieu: Lieu = ""
    duree: int | None = Field(default=None, ge=1, le=130)  # en minutes
    conditions: str = ""
    support: Support | None = None


# le rapport complet envoyé par la salle
class Rapport(BaseModel):
    joueur: Joueur # fiche dans une fiche
    postesJoueur: PostesJoueur
    observation: Observation
    notes: dict[str, Note] = {}  # dictionnaire où les clés sont des textes et les valeurs des Note
    commentaires: dict[str, str] = {}
    recommandation: Recommandation
    resume: str = ""

# endregion