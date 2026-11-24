import { useEffect, useState } from "react"
import { Card, CardContent } from "@/components/ui/card"
import { cn } from "@/lib/utils"
import { ListeCriteres, type Critere } from "@/components/ListeCriteres"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { type Note } from "@/components/Notation" // mémoire des notes
import { Synthese } from "./components/Synthese"

function App() {

  // --- POSTES ---

  const [postes, setPostes] = useState<Record<string, string>>({}) // mémoire des postes
  const [posteChoisi, setPosteChoisi] = useState<string | null>(null) // mémoire poste choisi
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

  const [notes, setNotes] = useState<Record<string, Note>>({}) // mémoire des notes

  // quand le scout clique sur un bouton : on garde toutes les notes déjà données, et on change celle de ce critère
  function noter(id: string, valeur: Note) {
    setNotes({ ...notes, [id]: valeur })
  }

  return (

    <div className="min-h-screen bg-[#081B3B] p-4 md:p-8 text-slate-100">  {/* fond */}

      <h1 className="mb-6 text-3xl font-titre"> {/* titre */}
        Scout OL
      </h1>

      {posteChoisi !== null && postes[posteChoisi] === "Gardiens" && (
        <p className="mb-4 text-[#E3B341]">Critères gardiens à venir</p>
      )}

      <Card className="max-w-sm bg-white/5 text-base"> {/* panneau */}

        {/* --- LISTE DES POSTES --- */}
        <CardContent>
          <ul>
            {Object.entries(postes).map(([code, famille]) => (
              <li
                key={code}
                onClick={() => setPosteChoisi(code)}
                className={cn(
                  "flex cursor-pointer justify-between rounded-md px-3 py-2",
                  code === posteChoisi ? "bg-[#E70039]/20 ring-1 ring-[#E70039]/50" : "odd:bg-white/5"
                )}
              >
                <span className="font-semibold">{code}</span>
                <span className="text-slate-400">{famille}</span>
              </li>
            ))}
          </ul>
        </CardContent>
      </Card>

      {/* --- CITATION + INTRODUCTION --- */}
      {citation && (
        <div className="mt-6 flex flex-col gap-4 md:flex-row">

          {/* Citation */}
          <p className="flex-1 rounded-xl border-l-4 border-[#BB8027] bg-[#BB8027]/10 px-4 py-3 text-lg leading-snug">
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
      {criteres["Technique"] && (
        <Tabs defaultValue="Technique" className="mt-6"> {/* bôite qui contient tout */}

          <div className="overflow-x-auto pb-2">
            <TabsList variant="line"> {/* la rangée de boutons */}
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
                />
              </div>
            </TabsContent>
          ))}

          {/* Onglet Atouts */}
          <TabsContent value="Atouts">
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
          </TabsContent>

        </Tabs>
      )}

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