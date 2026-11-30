import { Card, CardContent } from "@/components/ui/card"
import { type Critere } from "@/components/ListeCriteres"
import { couleurNote, type Note } from "@/components/Notation"
import { Textarea } from "@/components/ui/textarea"

// carte de synthèse d'une catégorie : moyenne, répartition, compteurs
export function Synthese({ titre, criteres, notes, commentaire, changerCommentaire }: {
    titre: string
    criteres: Record<string, Critere>
    notes: Record<string, Note>
    commentaire: string
    changerCommentaire: (texte: string) => void
}) {


    // --- CALCULS ---
    const ids = Object.keys(criteres) // les identifiants des critères de l'onglet (LAT_TEC_01, LAT_TEC_02…)
    const chiffres = ids.map((id) => notes[id]).filter((n) => typeof n === "number") // seulement les critères observés


    // la moyenne des chiffres. Aucun critère observé → null (on affichera « — », jamais 0)
    let somme = 0
    for (const n of chiffres) somme = somme + n // on ajoute chaque chiffre, un par un
    const moyenne = chiffres.length > 0 ? somme / chiffres.length : null

    // combien de critères ont reçu cette note (pour les barres de répartition)
    function combien(note: number) {
        return chiffres.filter((n) => n === note).length
    }

    // compteurs : critères marqués N.O., et critères pas encore traités
    const nonObserves = ids.filter((id) => notes[id] === "NO").length
    const pasEncore = ids.length - chiffres.length - nonObserves

    return (
        <Card className="bg-white/5 text-base">
            <CardContent className="gap-4">

                {/* titre de la carte, même style que la liste des critères */}
                <h2 className="border-b border-white/10 pb-2 text-sm font-bold text-slate-300">
                    Synthèse {titre.toLowerCase()}
                </h2>

                {/* la moyenne en grand, dans la couleur de la note la plus proche ; « — » si rien d'observé */}
                <div className="flex items-end gap-2">
                    <span
                        className="font-titre text-6xl"
                        style={{ color: moyenne === null ? "#64748b" : couleurNote(Math.round(moyenne)) }}
                    >
                        {moyenne === null ? "—" : moyenne.toFixed(1).replace(".", ",")}
                    </span>
                    <span className="pb-2 text-slate-400">/ 5</span>
                </div>

                {/* la base de la moyenne : combien de critères ont un chiffre */}
                <span className="text-sm text-slate-400">sur {chiffres.length} critères observés</span>

                {/* répartition : une barre par note, de 5 à 1, plus longue s'il y a plus de critères */}
                <div className="flex flex-col gap-2">
                    {[5, 4, 3, 2, 1].map((note) => (
                        <div key={note} className="flex items-center gap-3 text-xs">
                            <span className="w-3 text-slate-400">{note}</span>
                            {/* le rail gris, puis la barre colorée dedans */}
                            <div className="h-2 flex-1 rounded-full bg-white/5">
                                <div
                                    className="h-2 rounded-full"
                                    style={{ width: `${(combien(note) / ids.length) * 100}%`, background: couleurNote(note) }}
                                />
                            </div>
                            <span className="w-4 text-right text-slate-400">{combien(note)}</span>
                        </div>

                    ))}
                </div>
                {/* compteurs sous les barres */}
                <span className="text-xs text-slate-500">
                    <div>{nonObserves} non observé(s) </div>
                    <div>{pasEncore} pas encore observé(s) - exclus de la moyenne</div>
                </span>


                {/* commentaire du scout : ce qu'il a vu dans cette catégorie */}
                <label className="flex flex-col gap-1">
                    <span className="text-xs text-slate-400">Commentaire du scout</span>
                    <Textarea
                        value={commentaire}
                        onChange={(e) => changerCommentaire(e.target.value)}
                        placeholder="Ce que tu as vu dans cette catégorie…"
                        className="min-h-28"
                    />
                </label>

            </CardContent>
        </Card>
    )
}