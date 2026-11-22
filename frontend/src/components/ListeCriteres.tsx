import { Card, CardContent } from "@/components/ui/card"

export type Critere = { court: string; long: string }

// liste des informations à afficher pour un poste donné
export function ListeCriteres({
    titre,
    criteres,
}: {
    titre: string
    criteres: Record<string, Critere>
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
                        <div key={id} className="rounded-xl bg-white/5 p-3 font-bold ring-1 ring-white/10">
                            {critere.long}
                        </div>
                    ))}
                </div>

            </CardContent>
        </Card>
    )
}

