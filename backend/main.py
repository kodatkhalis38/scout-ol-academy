from fastapi import FastAPI
from config_criteres import MAPPING_POSTES, CRITERES_EVALUATION
from modeles import Rapport, Joueur
from base import Base, moteur, Session, JoueurBD, RapportBD, NoteBD, NationBD, CompetitionBD, ClubBD
from sqlalchemy import select, func
from datetime import date

# region INITIALISATION API

Base.metadata.create_all(moteur)  # crée les tables si elles n'existent pas encore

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

# reçoit un rapport et le range dans la base
@app.post("/api/rapports")  # post = la salle envoie
def recevoir_rapport(rapport: Rapport):
    with Session() as session: # ouvre une session
        existant = trouver_joueur(session, rapport.joueur)
        if existant is None: # si le joueur n'existe pas on le crée
            joueur_bd = creer_joueur(session, rapport.joueur)
        else: # si il existe on le modifie
            mettre_a_jour_joueur(session, existant, rapport.joueur, rapport.observation.date)
            joueur_bd = existant
        rapport_bd = creer_rapport(session, rapport, joueur_bd.id)
        creer_notes(session, rapport, rapport_bd.id)
        session.commit()  # tout est enregistré pour de bon, d'un coup
        return {"id": rapport_bd.id, "joueur_id": joueur_bd.id}


# la liste des rapports enregistrés, du plus récent au plus ancien
@app.get("/api/rapports")
def lister_rapports():
    with Session() as session:
        lignes = session.execute(
            select(RapportBD, JoueurBD)
            .join(JoueurBD, RapportBD.joueur_id == JoueurBD.id) # colle chaque rapport à son joueur
            .order_by(RapportBD.date_match.desc()) # du + récent au + ancien
        ).all() # toute les lignes d'un coup
        liste = []  # liste vide
        for rapport, joueur in lignes:
            liste.append({
                "id": rapport.id,
                "joueur_id": joueur.id,
                "joueur": f"{joueur.prenom} {joueur.nom}",
                "date_match": rapport.date_match,
                "poste1": rapport.poste1,
                "club": rapport.club,
                "recommandation": rapport.recommandation,
            })
        return liste

# endregion


# region ENREGISTREMENT

# "  Mohamed   DIALLO " devient "mohamed diallo" (pour comparer deux noms)
def simplifier(texte: str) -> str:
    return " ".join(texte.split()).lower()


# cherche un joueur déjà en base (même prénom + nom + naissance)
def trouver_joueur(session, joueur: Joueur) -> JoueurBD | None: # renvoi ligne de la table ou None
    for existant in session.scalars(select(JoueurBD)): # envoi une requete a la base pour récup ligne joueur
        if (
            simplifier(existant.prenom) == simplifier(joueur.prenom)
            and simplifier(existant.nom) == simplifier(joueur.nom)
            and existant.naissance == joueur.naissance
        ):
            return existant     # trouvé : on s'arrête là
    return None     # personne : c'est un nouveau joueur


# crée un nouveau joueur dans la table joueurs
def creer_joueur(session, joueur: Joueur) -> JoueurBD:
    nouveau = JoueurBD(
        prenom=joueur.prenom,
        nom=joueur.nom,
        naissance=joueur.naissance,
        nationalite=joueur.nationalite,
        club=joueur.club,
        equipe=joueur.equipe,
        pied=joueur.pied
    )
    session.add(nouveau)    # prépare la nouvelle ligne
    session.flush()     # la base lui donne son id tout de suite
    return nouveau


# un joueur déjà connu garde sa fiche à jour
def mettre_a_jour_joueur(session, existant: JoueurBD, joueur: Joueur, date_match: date):
    dernier_match = session.scalar(
        select(func.max(RapportBD.date_match)).where(RapportBD.joueur_id == existant.id)
    )
    if dernier_match is not None and date_match < dernier_match:
        return  # match plus ancien que son dernier rapport : on ne touche à rien
    if joueur.club != "":
        existant.club = joueur.club
    if joueur.equipe != "":
        existant.equipe = joueur.equipe
    if joueur.nationalite != "":
        existant.nationalite = joueur.nationalite
    if joueur.pied is not None:
        existant.pied = joueur.pied


# crée la ligne du rapport, reliée à son joueur
def creer_rapport(session, rapport: Rapport, joueur_id: int) -> RapportBD:
    postes = rapport.postesJoueur
    obs = rapport.observation
    nouveau = RapportBD(
        joueur_id=joueur_id,
        club=rapport.joueur.club,
        equipe=rapport.joueur.equipe,
        poste1=postes.poste1, 
        aisance1=postes.aisance1,
        poste2=postes.poste2, 
        aisance2=postes.aisance2,
        poste3=postes.poste3, 
        aisance3=postes.aisance3,
        date_match=obs.date,
        adversaire=obs.adversaire,
        competition=obs.competition,
        lieu=obs.lieu,
        duree=obs.duree,
        conditions=obs.conditions,
        support=obs.support,
        commentaire_technique=rapport.commentaires.get("Technique", ""),
        commentaire_tactique=rapport.commentaires.get("Tactique", ""),
        commentaire_mental=rapport.commentaires.get("Mental", ""),
        commentaire_athletique=rapport.commentaires.get("Athlétique", ""),
        recommandation=rapport.recommandation,
        resume=rapport.resume,
    )
    session.add(nouveau)
    session.flush()  # la base lui donne son id (les notes en ont besoin)
    return nouveau


# les catégories qui ont des notes (Atouts n'en a pas)
CATEGORIES_NOTEES = ["Technique", "Tactique", "Athlétique", "Mental"]

# une ligne par critère du poste 1 (Noté / N.O. / À observer)
def creer_notes(session, rapport: Rapport, rapport_id: int):
    famille = MAPPING_POSTES.get(rapport.postesJoueur.poste1, "Aucun")
    criteres = CRITERES_EVALUATION.get(famille, {})
    for categorie in CATEGORIES_NOTEES:
        for critere in criteres.get(categorie, {}):
            note = rapport.notes.get(critere)  # absent -> None
            if note is None:
                valeur = None
                statut = "À observer"
            elif note == "NO":
                valeur = None
                statut = "N.O."
            else:
                valeur = note
                statut = "Noté"

            session.add(NoteBD(rapport_id=rapport_id, critere=critere, categorie=categorie, note=valeur, statut=statut))

# endregion



# region REFERENTIELS

# la liste des nations, de A à Z, avec l'adresse de leur drapeau
@app.get("/api/nations")
def lister_nations():
    with Session() as session:
        requete = select(NationBD).order_by(NationBD.nom)
        nations = session.scalars(requete).all()
        liste = []
        for nation in nations:
            drapeau = f"https://flagcdn.com/w80/{nation.code}.png"
            liste.append({
                "code": nation.code,
                "nom": nation.nom,
                "drapeau": drapeau,
            })
        return liste

# la liste des compétitions, de A à Z
@app.get("/api/competitions")
def lister_competitions():
    with Session() as session:
        requete = select(CompetitionBD).order_by(CompetitionBD.nom)
        competitions = session.scalars(requete).all()
        liste = []
        for competition in competitions:
            liste.append({
                "id": competition.id,
                "nom": competition.nom,
                "categorie": competition.categorie,
                "type_competition": competition.type_competition,
                "pays": competition.pays,
                "logo": competition.logo,
            })
        return liste


# les clubs dont le nom contient le texte tapé par le scout (20 au maximum)
@app.get("/api/clubs")
def lister_clubs(recherche: str = ""):
    with Session() as session:
        requete = select(ClubBD)
        requete = requete.where(ClubBD.nom.icontains(recherche))
        requete = requete.order_by(ClubBD.nom)
        requete = requete.limit(20)
        clubs = session.scalars(requete).all()
        liste = []
        for club in clubs:
            liste.append({
                "id": club.id,
                "nom": club.nom,
                "competition_id": club.competition_id,
                "logo": club.logo,
            })
        return liste

# endregion