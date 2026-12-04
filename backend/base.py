from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Mapped, mapped_column
from datetime import date



# region CONNEXION A LA BASE

# la base = un fichier scout.db dans le dossier backend
ADRESSE_BASE = "sqlite:///scout.db"

# le moteur : celui qui parle à la base
moteur = create_engine(ADRESSE_BASE)

# l'ouvreur de sessions : une session = un aller-retour avec la base
Session = sessionmaker(moteur)

# le modèle commun de toutes nos tables
class Base(DeclarativeBase):
    pass

# endregion

# region TABLES

# la table des joueurs : leur identité (le club est dans rapports)
class JoueurBD(Base): # 'Base' devient une table
    __tablename__ = "joueurs"

    id: Mapped[int] = mapped_column(primary_key=True)  # id du joueur
    prenom: Mapped[str] # colonne de texte obligatoire
    nom: Mapped[str]
    nationalite: Mapped[str]
    club: Mapped[str]
    equipe: Mapped[str]
    naissance: Mapped[date | None]
    pied: Mapped[str | None]


# la table des rapports : un match vu par un scout
class RapportBD(Base):
    __tablename__ = "rapports"

    id: Mapped[int] = mapped_column(primary_key=True)  # id du rapport
    joueur_id: Mapped[int] = mapped_column(ForeignKey("joueurs.id"))  # quel joueur
    club: Mapped[str]    # club au moment du match
    equipe: Mapped[str]
    poste1: Mapped[str]
    aisance1: Mapped[str]
    poste2: Mapped[str]
    aisance2: Mapped[str]
    poste3: Mapped[str]
    aisance3: Mapped[str]
    date_match: Mapped[date]
    adversaire: Mapped[str]
    competition: Mapped[str]
    lieu: Mapped[str]
    duree: Mapped[int | None]
    conditions: Mapped[str]
    support: Mapped[str | None]
    commentaire_technique: Mapped[str]
    commentaire_tactique: Mapped[str]
    commentaire_athletique: Mapped[str]
    commentaire_mental: Mapped[str]
    recommandation: Mapped[str]
    resume: Mapped[str]

# la table des notes : une ligne par critère du poste 1
class NoteBD(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(primary_key=True)  # id de la ligne
    rapport_id: Mapped[int] = mapped_column(ForeignKey("rapports.id"))  # quel rapport
    critere: Mapped[str]  # ex. "LAT_TEC_01"
    categorie: Mapped[str]  # ex. "Technique"
    note: Mapped[int | None]
    statut: Mapped[str]



# endregion
