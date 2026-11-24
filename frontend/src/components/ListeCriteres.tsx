import { Card, CardContent } from "@/components/ui/card"
import { Notation, type Note } from "@/components/Notation"

export type Critere = { court: string; long: string }

// liste des informations à afficher pour un poste donné
export function ListeCriteres({
    titre,
    criteres,
    notes,
    noter
}: {
    titre: string
    criteres: Record<string, Critere>
    notes: Record<string, Note>
    noter: (id: string, valeur: Note) => void
}) {
    return (
        <Card className="bg-white/5 text-base">
            <CardContent className="gap-4">

                {/* Titre de section */}
                <h2 className="border-b border-white/10 pb-2 text-sm font-bold text-slate-300">
                    {titre}
                </h2>

                {/* Téléphone */}
                <div className="grid grid-cols-1 gap-3 md:grid-cols-2">

                    {/* Une carte par critère */}
                    {Object.entries(criteres).map(([id, critere]) => (
                        <div key={id} className="flex flex-col gap-2 rounded-xl bg-white/5 p-3 ring-1 ring-white/10">
                            <span className="font-bold">{critere.long}</span>
                            {/* boutons notations avec une note définie */}
                            <Notation note={notes[id]} quandClic={(valeur) => noter(id, valeur)} />
                        </div>
                    ))}
                </div>

            </CardContent>
        </Card>
    )
}

