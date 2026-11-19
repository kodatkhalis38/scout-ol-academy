import { useEffect, useState } from "react"

function App() {
  // mémoire de l'écran 
  // poste --> ce qu'il y a dans la mémoire
  // setPostes --> outils pour la modifier
  const [postes, setPostes] = useState({}) 

  useEffect(() => {
    // on va chercher les postes dans la mémoire du serveur
    fetch('/api/postes')
      .then((response) => response.json()) // quand c'est pret, on lit le json
      .then((data) => setPostes(data)) // on range dans la mémoire 
  }, [])

  return <p>Poste reçus: {JSON.stringify(postes)}</p> // affiche le contenu de la mémoire
}

export default App