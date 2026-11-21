import { useEffect, useState } from "react"
import { Card, CardContent } from "@/components/ui/card"
import { cn } from "@/lib/utils"

function App() {

  // --- POSTES ---

  const [postes, setPostes] = useState<Record<string, string>>({}) // mémoire des postes
  const [posteChoisi, setPosteChoisi] = useState<string | null>(null) // mémoire poste choisi
  const CATEGORIES = ["Technique", "Tactique", "Athlétique", "Mental"] // liste catégories


  useEffect(() => {
    // on va chercher les postes dans la mémoire du serveur
    fetch('/api/postes')
      .then((response) => response.json()) // quand c'est pret, on lit le json
      .then((data) => setPostes(data)) // on range dans la mémoire 
  }, [])

  // --- CRITERES ---

  const [criteres, setCriteres] = useState<Record<string, Record<string, Critere>>>({}) // mémoire critère
  type Critere = { court: string; long: string } // forme d'un critère, telle que la cuisine l'envoie


  useEffect(() => {
    if (posteChoisi === null) return // aucun poste choisi → on ne demande rien
    fetch(`/api/criteres/${posteChoisi}`)  // chemin de l'API
      .then((response) => response.json())
      .then((data) => setCriteres(data))
  }, [posteChoisi]) // se relance à chaque nouveau poste

  return ( // affiche le contenu de la mémoire


    <div className="min-h-screen bg-[#081B3B] p-8 text-slate-100">  {/* fond */}

      <h1 className="mb-6 text-3xl font-titre"> {/* titre */}
        Scout OL
      </h1>

      <p className="mb-4 text-slate-400">Poste choisi : {posteChoisi ?? "aucun"}</p>
      <p className="mb-4 text-slate-400">Catégories reçues : {Object.keys(criteres).join(", ")}</p>
      {posteChoisi !== null && postes[posteChoisi] === "Gardiens" && (
        <p className="mb-4 text-[#E3B341]">Critères gardiens à venir</p>
      )}

      {CATEGORIES.map((categorie) => (
        <div key={categorie} className="mt-6">
          <h2 className="font-bold">{categorie}</h2>
          {Object.entries(criteres[categorie] ?? {}).map(([id, critere]) => (
            <p key={id}>{critere.long}</p>
          ))}
        </div>

      ))}

      <Card className="max-w-sm bg-white/5 text-base"> {/* panneau */}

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
    </div>
  )

  // --- FOND ---
  // min-h-screen --> hauteur de l'écran
  // bg-[#081B3B] --> couleur de fond (bleu nuit OL)
  // p-8 --> marge intérieure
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