import { useEffect, useState } from "react"

function App() {
  // mémoire de l'écran 
  // poste --> ce qu'il y a dans la mémoire
  // setPostes --> outils pour la modifier
  const [postes, setPostes] = useState<Record<string, string>>({})

  useEffect(() => {
    // on va chercher les postes dans la mémoire du serveur
    fetch('/api/postes')
      .then((response) => response.json()) // quand c'est pret, on lit le json
      .then((data) => setPostes(data)) // on range dans la mémoire 
  }, [])

    return ( // affiche le contenu de la mémoire

    // --- FOND ---
    // min-h-screen --> hauteur de l'écran
    // bg-slate-950 --> couleur de fond
    // p-8 --> marge intérieure
    // text-slate-100 --> couleur du texte

    // --- TITRE ---
    // text-3xl --> taille du texte
    // font-bold --> texte en gras
    // mb-6 --> marge en bas

    // --- PANNEAU ---
    // rounded-xl --> coins arrondis
    // border --> bordure
    // border-white/10 --> couleur de la bordure
    // bg-white/5 --> couleur de fond
    // p-6 --> marge intérieure

    // --- LISTE ---
    // flex --> disposition en ligne
    // justify-between --> espace entre les éléments
    // rounded-md --> coins arrondis
    // px-3 --> marge intérieure horizontale
    // py-2 --> marge intérieure verticale
    // odd:bg-white/5 --> couleur de fond pour les éléments impairs


    <div className="min-h-screen bg-[#081B3B] p-8 text-slate-100">  {/* fond */}

      <h1 className="mb-6 text-3xl font-titre"> {/* titre */}
        Scout OL
      </h1>

      <div className="max-w-sm rounded-xl border border-white/10 bg-white/5 p-6"> {/* panneau */}
        <ul>
          {Object.entries(postes).map(([code, famille]) => (
            <li key={code} className="flex justify-between rounded-md px-3 py-2 odd:bg-white/5"> {/* liste */}
              <span className="font-semibold">{code}</span>
              <span className="text-slate-400">{famille}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  )

}

export default App