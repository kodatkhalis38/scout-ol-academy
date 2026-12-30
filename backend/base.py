from sqlalchemy import create_engine, ForeignKey, String, Text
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
    prenom: Mapped[str] = mapped_column(String(50)) # colonne de texte obligatoire
    nom: Mapped[str] = mapped_column(String(50))
    nationalite: Mapped[str] = mapped_column(String(50))
    club: Mapped[str] = mapped_column(String(100))
    equipe: Mapped[str] = mapped_column(String(50))
    naissance: Mapped[date | None]
    pied: Mapped[str | None]


# la table des rapports : un match vu par un scout
class RapportBD(Base):
    __tablename__ = "rapports"

    id: Mapped[int] = mapped_column(primary_key=True)  # id du rapport
    joueur_id: Mapped[int] = mapped_column(ForeignKey("joueurs.id"))  # quel joueur
    club: Mapped[str] = mapped_column(String(100))    # club au moment du match
    equipe: Mapped[str] = mapped_column(String(50))
    poste1: Mapped[str] = mapped_column(String(50))
    aisance1: Mapped[str] = mapped_column(String(50))
    poste2: Mapped[str] = mapped_column(String(50))
    aisance2: Mapped[str] = mapped_column(String(50))
    poste3: Mapped[str] = mapped_column(String(50))
    aisance3: Mapped[str] = mapped_column(String(50))
    date_match: Mapped[date] = mapped_column()
    adversaire: Mapped[str] = mapped_column(String(50))
    competition: Mapped[str] = mapped_column(String(50))
    lieu: Mapped[str] = mapped_column(String(50))
    duree: Mapped[int | None]
    conditions: Mapped[str] = mapped_column(String(50))
    support: Mapped[str | None]
    commentaire_technique: Mapped[str] = mapped_column(Text())
    commentaire_tactique: Mapped[str] = mapped_column(Text())
    commentaire_athletique: Mapped[str] = mapped_column(Text())
    commentaire_mental: Mapped[str] = mapped_column(Text())
    recommandation: Mapped[str] = mapped_column(Text())
    resume: Mapped[str] = mapped_column(Text())

# la table des notes : une ligne par critère du poste 1
class NoteBD(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(primary_key=True)  # id de la ligne
    rapport_id: Mapped[int] = mapped_column(ForeignKey("rapports.id"))  # quel rapport
    critere: Mapped[str] = mapped_column(String(50))  # ex. "LAT_TEC_01"
    categorie: Mapped[str] = mapped_column(String(50))  # ex. "Technique"
    note: Mapped[int | None]
    statut: Mapped[str] = mapped_column(String(50))

# endregion



# region REFERENTIELS

# la table des nations
class NationBD(Base):
    __tablename__ = "nations"

    code: Mapped[str] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(50))
    nom_source: Mapped[str] = mapped_column(String(50))


# la table des compétitions
class CompetitionBD(Base):
    __tablename__ = "competitions"

    id: Mapped[str] = mapped_column(String(10), primary_key=True)  # ex. "FR1", "U19N"
    nom: Mapped[str] = mapped_column(String(50)) # ex. "Ligue 1", "U19 National"
    categorie: Mapped[str] = mapped_column(String(50)) # ex. "Professionnelle", "Jeunes"
    type_competition: Mapped[str] = mapped_column(String(50)) # ex. "Championnat", "Coupe", "Match amical"
    pays: Mapped[str] = mapped_column(String(50)) # ex. "France", "Allemagne"
    logo: Mapped[str | None] = mapped_column(String(255))


# la table des clubs
class ClubBD(Base):
    __tablename__ = "clubs"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)  # numéro donné par la source
    nom: Mapped[str] = mapped_column(String(100))  # ex. "Olympique Lyon"
    competition_id: Mapped[str] = mapped_column(String(10))  # son championnat, ex. "FR1"
    logo: Mapped[str | None] = mapped_column(String(255))

# endregion