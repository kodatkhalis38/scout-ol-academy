import { cn } from "@/lib/utils"

export type Note = number | "NO" // les 2 valeurs qu'un critère peut recevoir



export function couleurNote(n: number) { // une couleur par note
    return ["#E70039", "#F2994A", "#E3B341", "#9BD36A", "#3CCB7F"][n - 1]
}

// Pas de note (undefined) = pas encore observé : rien n'est allumé
// quandClic : ce qu'on fait quand le scout touche un bouton (décidé par le parent)
export function Notation({ note, quandClic }: { note: Note | undefined; quandClic: (valeur: Note) => void }) {

    return (
        // une rangée de 6 cases 
        <div className="grid grid-cols-[repeat(5,1fr)_1.2fr] gap-1.5">
            {[1, 2, 3, 4, 5].map((n) => (
                <button
                    key={n}
                    type="button"
                    onClick={() => quandClic(n)}
                    className={cn(
                        "h-11 rounded-lg text-base font-bold ring-1 md:h-9",
                        // allumé quand c'est la note choisie
                        note === n ? "text-[#081B3B] ring-transparent" : "bg-white/5 text-slate-400 ring-white/10"
                    )}
                    style={note === n ? { background: couleurNote(n) } : undefined}                >
                    {n}
                </button>
            ))}

            {/* button N.0 */}
            <button
                type="button"
                onClick={() => quandClic("NO")}
                className={cn(
                    "h-11 rounded-lg text-xs font-bold ring-1 md:h-9",
                    // allumé quand le scout a choisi NO
                    note === "NO" ? "bg-slate-400/30 text-white ring-slate-300/40" : "text-slate-500 ring-white/10"
                )}
            >
                N.O.
            </button>
        </div>
    )
}