from fastapi import FastAPI
from config_criteres import MAPPING_POSTES, CRITERES_EVALUATION

# region INITIALISATION API

app = FastAPI(title="Scout OL API") # je créer ma cuisine

@app.get("/api/sante")
def verifier_sante():
    return {"statut": "ok"}

@app.get("/api/postes")
def lister_postes():
    return MAPPING_POSTES

@app.get("/api/criteres/{poste}") # {} car partie variable
def critere_poste(poste: str):
    famille_poste = MAPPING_POSTES.get(poste, "Aucun")
    return CRITERES_EVALUATION.get(famille_poste, {})

# endregion