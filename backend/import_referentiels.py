import csv
import gzip
import gettext
import pycountry
from base import Base, moteur, Session, CompetitionBD, ClubBD, NationBD


# --- LECTURE DES FICHIERS ---

def lire_csv(chemin: str) -> list[dict]:
    if chemin.endswith(".gz"): # vrai si chemin se termine par ".gz"
        fichier = gzip.open(chemin, "rt", encoding="utf-8") # alors on l'ouvre en mode texte
    else:
        fichier = open(chemin, encoding="utf-8") # sinon on l'ouvre normalement
    with fichier:
        return list(csv.DictReader(fichier)) # on retourne la liste des lignes (chaque ligne = un dictionnaire)



# --- COMPETITIONS ---

def importer_competitions(session):
    lignes = lire_csv("referentiels/competitions_academie.csv")
    for ligne in lignes:
        session.merge(CompetitionBD( # si l'id existe déjà, on met à jour la ligne, sinon on l'ajoute
            id=ligne["id"],
            nom=ligne["nom"],
            categorie=ligne["categorie"],
            type_competition=ligne["type_competition"],
            pays=ligne["pays"],
        ))
    print(f"Compétitions : {len(lignes)}")


# --- CLUBS ---

SAISON_ACTUELLE = "2025" # club encore actif

CORRESPONDANCE = {
    "GB1": "ENG1", "ES1": "ESP1", "IT1": "ITA1", "L1": "GER1", "PO1": "POR1",
    "NL1": "NED1", "BE1": "BEL1", "SC1": "SCO1", "C1": "SUI1", "A1": "AUT1",
    "TR1": "TUR1", "GR1": "GRE1", "DK1": "DEN1", "SE1": "SWE1", "NO1": "NOR1",
    "TS1": "CZE1", "PL1": "POL1", "RO1": "ROU1", "KR1": "CRO1", "SER1": "SRB1",
    "RU1": "RUS1", "MLS1": "USA1", "SA1": "KSA1", "JAP1": "JPN1", "RSK1": "KOR1",
}

def importer_clubs(session):
    nombre = 0
    for ligne in lire_csv("donnees/clubs.csv.gz"):
        if ligne["last_season"] != SAISON_ACTUELLE:
            continue # saute fin du tour de boucle puis passe à la suivante
        code = ligne["domestic_competition_id"]
        session.merge(ClubBD(
            id=int(ligne["club_id"]),
            nom=ligne["name"],
            competition_id=CORRESPONDANCE.get(code, code),
        ))
        nombre = nombre + 1
    print(f"Clubs : {nombre}")



# --- NATIONS ---

francais = gettext.translation("iso3166-1", pycountry.LOCALES_DIR, languages=["fr"])

NATIONS_EN_PLUS = [
    NationBD(code="gb-eng", nom="Angleterre", nom_source="England"),
    NationBD(code="gb-sct", nom="Écosse", nom_source="Scotland"),
    NationBD(code="gb-wls", nom="Pays de Galles", nom_source="Wales"),
    NationBD(code="gb-nir", nom="Irlande du Nord", nom_source="Northern Ireland"),
    NationBD(code="xk", nom="Kosovo", nom_source="Kosovo"),
    NationBD(code="ru", nom="Russie", nom_source="Russia"),
    NationBD(code="cd", nom="RD Congo", nom_source="DR Congo"),
    NationBD(code="ps", nom="Palestine", nom_source="Palestine"),
]

NOMS_DIFFERENTS = {
    "England": "gb-eng", "Scotland": "gb-sct", "Wales": "gb-wls",
    "Northern Ireland": "gb-nir", "Kosovo": "xk", "Korea, South": "kr",
    "Korea, North": "kp", "Russia": "ru", "Cote d'Ivoire": "ci",
    "Bosnia-Herzegovina": "ba", "DR Congo": "cd", "Cape Verde": "cv",
    "Chinese Taipei": "tw", "The Gambia": "gm", "Hongkong": "hk",
    "Curacao": "cw", "Palestine": "ps", "Saint-Martin": "mf",
    "Southern Sudan": "ss", "St. Vincent & Grenadinen": "vc", "St. Lucia": "lc",
    "Turkey": "tr", "Tahiti": "pf", "Sint Maarten": "sx",
    "Neukaledonien": "nc", "St. Kitts & Nevis": "kn", "Bonaire": "bq",
}

def trouver_code(nom_source: str) -> str | None:
    if nom_source in NOMS_DIFFERENTS: # on regarde le 1er dico
        return NOMS_DIFFERENTS[nom_source] # si on trouve, on la renvoie
    try:
        return pycountry.countries.lookup(nom_source).alpha_2.lower() # sinon on cherche dans pycountry
    except LookupError:
        return None # sinon renvoie None

def importer_nations(session):
    for pays in pycountry.countries: # fait le tour des pays
        nom_anglais = getattr(pays, "common_name", pays.name) # prend le nom courant sinon le nom officiel
        session.merge(NationBD( # range dans la table, si elle existe déjà on met à jour, sinon on l'ajoute
            code=pays.alpha_2.lower(), # tout en minuscules
            nom=francais.gettext(nom_anglais), # traduit en français
            nom_source=nom_anglais,
        ))
    for nation in NATIONS_EN_PLUS:
        session.merge(nation) # ajoute les nations qui ne sont pas dans pycountry
    print("Nations importées")


# --- LANCEMENT ---

with Session() as session:
    Base.metadata.create_all(moteur)  # crée les tables qui manquent
    importer_competitions(session)
    importer_clubs(session)
    importer_nations(session)
    session.commit() # tout est enregistré d'un coup
    print("Import terminé")