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
    <ul>
      {Object.entries(postes).map(([code, famille]) => (
        <li key={code}>{code} : {famille}</li>
      ))}
    </ul>
  )
}


export default App