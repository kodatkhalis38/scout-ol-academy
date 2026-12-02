from fastapi import FastAPI
from config_criteres import MAPPING_POSTES, CRITERES_EVALUATION
from modeles import Rapport

# region INITIALISATION API

app = FastAPI(title="Scout OL API") # je créer ma cuisine

@app.get("/api/sante")
def verifier_sante():
    return {"statut": "ok"}

@app.get("/api/postes")
def lister_postes():
    postes = {} # dico vide
    for code, famille in MAPPING_POSTES.items():
        if code != "Aucun":
            postes[code] = famille # on garde que les code + famille filtré
    return postes

@app.get("/api/criteres/{poste}") # {} car partie variable
def critere_poste(poste: str):
    famille_poste = MAPPING_POSTES.get(poste, "Aucun")
    return CRITERES_EVALUATION.get(famille_poste, {})


# les rapports reçus, gardés en mémoire
rapports: list[Rapport] = []

@app.post("/api/rapports")  # post = la salle envoie
def recevoir_rapport(rapport: Rapport):
    rapports.append(rapport)
    return rapport

# endregion