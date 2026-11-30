import { Card, CardContent } from "@/components/ui/card"
import { Champ } from "@/components/Champ"
import { Choix } from "@/components/Choix"
import { cn } from "@/lib/utils"


// le contexte du match observé : un tiroir par information, tout en texte
export type Observation = {
    date: string
    adversaire: string
    competition: string
    lieu: string
    duree: string
    conditions: string
}

// comment le scout a vu le match
export type Support = "Au stade" | "Vidéo"
const SUPPORTS: Support[] = ["Au stade", "Vidéo"]

const LIEUX = ["Domicile", "Extérieur", "Neutre"]

// carte « Observation » de l'onglet Identité
export function CarteObservation({ observation, changerObservation, support, choisirSupport }: {
    observation: Observation
    changerObservation: (champ: keyof Observation, texte: string) => void
    support: Support | null
    choisirSupport: (choix: Support) => void
}) {
    return (
        <Card className="bg-white/5 text-base">
            <CardContent className="gap-4">
                <h2 className="border-b border-white/10 pb-2 text-sm font-bold text-slate-300">
                    Observation
                </h2>

                <div className="grid grid-cols-2 gap-3">
                    <Champ
                        label="Date du match"
                        valeur={observation.date}
                        changer={(texte) => changerObservation("date", texte)}
                        type="date"
                    />
                    <Champ
                        label="Adversaire"
                        valeur={observation.adversaire}
                        changer={(texte) => changerObservation("adversaire", texte)}
                    />
                    <Champ
                        label="Compétition"
                        valeur={observation.competition}
                        changer={(texte) => changerObservation("competition", texte)}
                    />
                    <Choix
                        label="Lieu"
                        valeur={observation.lieu}
                        changer={(texte) => changerObservation("lieu", texte)}
                        options={LIEUX}
                    />
                    <Champ
                        label="Durée"
                        valeur={observation.duree}
                        changer={(texte) => changerObservation("duree", texte)}
                        type="number"
                    />
                    <Champ
                        label="Conditions"
                        valeur={observation.conditions}
                        changer={(texte) => changerObservation("conditions", texte)}
                    />
                </div>

                {/* au stade ou en vidéo : 2 boutons, celui choisi s'allume en bleu OL */}
                <div className="flex flex-col gap-1">
                    <span className="text-xs text-slate-400">Type d'observation</span>
                    <div className="grid grid-cols-2 gap-2">
                        {SUPPORTS.map((choix) => (
                            <button
                                key={choix}
                                type="button"
                                onClick={() => choisirSupport(choix)}
                                className={cn(
                                    "h-11 rounded-lg text-sm ring-1 md:h-9",
                                    choix === support ? "bg-[#0F239E] font-bold ring-[#0F239E]" : "text-slate-400 ring-white/10"
                                )}
                            >
                                {choix}
                            </button>
                        ))}
                    </div>
                </div>
            </CardContent>
        </Card>
    )
}