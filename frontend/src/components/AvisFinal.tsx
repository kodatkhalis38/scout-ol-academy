import { Card, CardContent } from "@/components/ui/card"
import { Textarea } from "@/components/ui/textarea"
import { cn } from "@/lib/utils"

// l'avis du scout sur la suite à donner (libellés à confirmer avec le staff)
export type Recommandation = "Écarter" | "À revoir" | "Suivre de près" | "Prioritaire" | "À signer"

const RECOMMANDATIONS: Recommandation[] = ["Écarter", "À revoir", "Suivre de près", "Prioritaire", "À signer"]


// carte « Avis final » de l'onglet Atouts : la recommandation (boutons) puis le résumé (texte)
export function AvisFinal({ recommandation, choisirRecommandation, resume, changerResume }: {
    recommandation: Recommandation | null
    choisirRecommandation: (choix: Recommandation) => void
    resume: string
    changerResume: (texte: string) => void
}) {
    return (
        <Card className="bg-white/5 text-base">
            <CardContent className="gap-4">
                <h2 className="border-b border-white/10 pb-2 text-sm font-bold text-slate-300">
                    Avis final du scout
                </h2>

                {/* recommandation : 5 boutons, celui choisi s'allume en doré OL */}
                <div className="flex flex-col gap-1">
                    <span className="text-xs text-slate-400">Recommandation</span>
                    <div className="grid grid-cols-2 gap-2 md:grid-cols-5">
                        {RECOMMANDATIONS.map((choix) => (
                            <button
                                key={choix}
                                type="button"
                                onClick={() => choisirRecommandation(choix)}
                                className={cn(
                                    "h-11 rounded-lg text-sm ring-1 last:col-span-2 md:h-9 md:last:col-span-1",
                                    choix === recommandation ? "bg-[#BB8027] font-bold text-[#081B3B] ring-[#BB8027]" : "text-slate-400 ring-white/10"
                                )}
                            >
                                {choix}
                            </button>
                        ))}
                    </div>
                </div>

                {/* résumé : l'avis du scout en quelques phrases */}
                <label className="flex flex-col gap-1">
                    <span className="text-xs text-slate-400">Résumé du scout</span>
                    <Textarea
                        value={resume}
                        onChange={(e) => changerResume(e.target.value)}
                        placeholder="Profil, points forts, ce qu'il faut revoir…"
                    />
                </label>

            </CardContent>
        </Card>
    )
}