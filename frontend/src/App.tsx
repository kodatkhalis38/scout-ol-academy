import { useEffect, useState } from "react"
import { Card, CardContent } from "@/components/ui/card"
import { ListeCriteres, type Critere } from "@/components/ListeCriteres"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { type Note } from "@/components/Notation" // mémoire des notes
import { Synthese } from "./components/Synthese"
import { CarteJoueur, type Joueur, type Pied } from "@/components/CarteJoueur"
import { CartePostes, type PostesJoueur } from "@/components/CartePostes"
import { CarteObservation, type Observation, type Support } from "@/components/CarteObservation"
import { AvisFinal, type Recommandation } from "@/components/AvisFinal"
import { Bandeau } from "@/components/Bandeau"


function App() {

  // --- POSTES ---
  const [postes, setPostes] = useState<Record<string, string>>({}) // mémoire des postes
  // postes du joueur (1 à 3) + aisance : tout vide au départ
  const [postesJoueur, setPostesJoueur] = useState<PostesJoueur>({
    poste1: "", aisance1: "", poste2: "", aisance2: "", poste3: "", aisance3: "",
  })
  function changerPoste(champ: keyof PostesJoueur, texte: string) {
    setPostesJoueur({ ...postesJoueur, [champ]: texte })
  }

  // le poste choisi = le poste 1 (case vide → null : aucun poste choisi)
  const posteChoisi = postesJoueur.poste1 === "" ? null : postesJoueur.poste1
  const CATEGORIES = ["Technique", "Tactique", "Athlétique", "Mental"] // liste catégories
  const [citation, setCitation] = useState("") // mémoire de la citation du poste (un texte)
  const [introduction, setIntroduction] = useState("") // mémoire de l'introduction (un texte)

  useEffect(() => {
    // on va chercher les postes dans la mémoire du serveur
    fetch('/api/postes')
      .then((response) => response.json()) // quand c'est pret, on lit le json
      .then((data) => setPostes(data)) // on range dans la mémoire 
  }, [])

  // --- CRITERES ---
  const [criteres, setCriteres] = useState<Record<string, Record<string, Critere>>>({}) // mémoire critère


  useEffect(() => {
    if (posteChoisi === null) return // aucun poste choisi → on ne demande rien
    fetch(`/api/criteres/${posteChoisi}`)  // chemin de l'API
      .then((response) => response.json())
      .then((data) => {
        setCriteres(data) // critères
        setCitation(Object.values<string>(data.Citation ?? {})[0] ?? "") // citation
        setIntroduction(Object.values<string>(data.Introduction ?? {})[0] ?? "") // introduction
      })
  }, [posteChoisi]) // se relance à chaque nouveau poste


  // --- NOTES ---
  // quand le scout clique sur un bouton : on garde toutes les notes déjà données, et on change celle de ce critère
  const [notes, setNotes] = useState<Record<string, Note>>({}) // mémoire des notes
  function noter(id: string, valeur: Note) {
    setNotes({ ...notes, [id]: valeur })
  }

  // --- COMMENTAIRES ---
  // un texte par catégorie (Technique, Tactique…) : rien tant que le scout n'a rien écrit
  const [commentaires, setCommentaires] = useState<Record<string, string>>({})
  function commenter(categorie: string, texte: string) {
    setCommentaires({ ...commentaires, [categorie]: texte })
  }

  // --- JOUEUR ---
  // mémoire du joueur : toutes les cases existent dès le départ, vides
  const [joueur, setJoueur] = useState<Joueur>({
    prenom: "", nom: "", naissance: "", nationalite: "", club: "", equipe: "",
  })
  function changerJoueur(champ: keyof Joueur, texte: string) {
    setJoueur({ ...joueur, [champ]: texte })
  }

  // pied fort : null = rien de choisi pour l'instant
  const [pied, setPied] = useState<Pied | null>(null)


  // --- OBSERVATION ---
  // mémoire du match observé : toutes les cases vides au départ
  const [observation, setObservation] = useState<Observation>({
    date: "", adversaire: "", competition: "", lieu: "", duree: "", conditions: "",
  })
  function changerObservation(champ: keyof Observation, texte: string) {
    setObservation({ ...observation, [champ]: texte })
  }

  const [support, setSupport] = useState<Support | null>(null)


  // --- AVIS FINAL ---
  // recommandation : null = rien de choisi ; résumé : vide au départ
  const [recommandation, setRecommandation] = useState<Recommandation | null>(null)
  const [resume, setResume] = useState("")




  return (

    <div className="min-h-screen bg-[#081B3B] p-4 md:p-8 text-slate-100">  {/* fond */}

      <h1 className="mb-6 text-3xl font-titre"> {/* titre */}
        Scout OL
      </h1>

      <Bandeau joueur={joueur} pied={pied} postesJoueur={postesJoueur} /> {/* bandeau */}

      {posteChoisi !== null && postes[posteChoisi] === "Gardiens" && (
        <p className="mb-4 text-[#E3B341]">Critères gardiens à venir</p>
      )}

      {/* --- CITATION + INTRODUCTION --- */}
      {citation && (
        <div className="mt-6 flex flex-col gap-4 md:flex-row">

          {/* Citation */}
          <p className="flex-1 rounded-xl border-l-4 border-[#BB8027] bg-[#BB8027]/10 px-4 py-3 text-base leading-snug md:text-lg">
            {citation}
          </p>

          {/* Introduction */}
          <div className="rounded-xl bg-white/5 px-4 py-3 text-sm leading-relaxed text-slate-300 ring-1 ring-white/10 md:w-[420px]">
            <span className="mb-1 block text-xs font-bold text-slate-400">Introduction</span>
            {introduction}
          </div>

        </div>
      )}

      {/* --- CRITÈRES EN ONGLETS --- */}
      <Tabs defaultValue="Identité" className="mt-6"> {/* bôite qui contient tout */}
        <div className="overflow-x-auto pb-2">
          <TabsList variant="line"> {/* la rangée de boutons */}
            <TabsTrigger value="Identité" className="text-base after:bg-[#E70039]">
              Identité
            </TabsTrigger>
            {CATEGORIES.map((categorie) => (
              <TabsTrigger // un bouton d'onglet
                key={categorie}
                value={categorie}
                className="text-base after:bg-[#E70039]"
              >
                {categorie}
              </TabsTrigger>
            ))}
            <TabsTrigger value="Atouts" className="text-base after:bg-[#E70039]"> {/* Atouts / à part */}
              Atouts
            </TabsTrigger>
          </TabsList>
        </div>
        {posteChoisi == null && (
          <p className="mb-4 text-sm text-slate-400">Choisis le poste 1 dans Identité pour afficher les critères</p>
        )}


        {/* Onglet Identité : les cartes l'une sous l'autre sur téléphone, côte à côte sur grand écran */}
        <TabsContent value="Identité">
          <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
            <CarteJoueur
              joueur={joueur}
              changerJoueur={changerJoueur}
              pied={pied}
              choisirPied={setPied}
            />
            <CartePostes
              postesJoueur={postesJoueur}
              changerPoste={changerPoste}
              codes={Object.keys(postes)}
            />
            <CarteObservation
              observation={observation}
              changerObservation={changerObservation}
              support={support}
              choisirSupport={setSupport}
            />
          </div>
        </TabsContent>

        {/* --- SYNTHESE --- */}
        {CATEGORIES.map((categorie) => (
          <TabsContent key={categorie} value={categorie}> {/* le contenu de l'onglet actif */}
            {/* liste des critères à gauche, synthèse à droite (l'une sous l'autre sur téléphone) */}
            <div className="grid grid-cols-1 gap-6 lg:grid-cols-[1fr_300px]">
              <ListeCriteres
                titre={categorie}
                criteres={criteres[categorie] ?? {}}
                notes={notes}   // toutes les notes déjà données
                noter={noter}   // la fonction à appeler au clic
              />
              <Synthese
                titre={categorie}
                criteres={criteres[categorie] ?? {}}
                notes={notes}
                commentaire={commentaires[categorie] ?? ""}
                changerCommentaire={(texte) => commenter(categorie, texte)}
              />
            </div>
          </TabsContent>
        ))}

        {/* Onglet Atouts */}
        <TabsContent value="Atouts" className="flex flex-col gap-6">
          <Card className="bg-white/5 text-base">
            <CardContent className="gap-4">
              <h2 className="border-b border-white/10 pb-2 text-sm font-bold text-slate-300">
                Atouts
              </h2>

              <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
                {Object.entries(criteres["Atouts"] ?? {}).map(([id, profil]) => (
                  <div key={id} className="flex flex-col gap-1 rounded-xl bg-white/5 p-3 ring-1 ring-white/10">
                    <span className="font-titre text-lg tracking-wide">{profil.court}</span>
                    <span className="text-sm text-slate-400">{profil.long}</span>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
          <AvisFinal
            recommandation={recommandation}
            choisirRecommandation={setRecommandation}
            resume={resume}
            changerResume={setResume}
          />
        </TabsContent>

      </Tabs>

    </div>
  )

  // --- FOND ---
  // min-h-screen --> hauteur de l'écran
  // bg-[#081B3B] --> couleur de fond (bleu nuit OL)
  // p-4 md:p-8 --> marge intérieure : 16 px sur téléphone, 32 px dès 768 px   ← CHANGÉ
  // text-slate-100 --> couleur du texte

  // --- TITRE ---
  // text-3xl --> taille du texte
  // font-titre --> police OL Stadium (jamais en gras)
  // mb-6 --> marge en bas

  // --- PANNEAU (Card shadcn) ---
  // déjà fournis par la Card : coins arrondis, contour fin, marges intérieures
  // max-w-sm --> largeur maximum
  // bg-white/5 --> couleur de fond (remplace le gris de shadcn)
  // text-base --> taille de texte normale (la Card met text-sm par défaut)

  // --- LISTE ---
  // flex --> disposition en ligne
  // justify-between --> espace entre les éléments
  // rounded-md --> coins arrondis
  // px-3 --> marge intérieure horizontale
  // py-2 --> marge intérieure verticale
  // odd:bg-white/5 --> couleur de fond pour les éléments impairs

}

export default App