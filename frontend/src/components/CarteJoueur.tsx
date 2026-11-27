import { Card, CardContent } from "@/components/ui/card"
import { Champ } from "@/components/Champ"
import { cn } from "@/lib/utils"

// ce qu'on sait du joueur : un tiroir par information, tout en texte
export type Joueur = {
    prenom: string
    nom: string
    naissance: string
    nationalite: string
    club: string
    equipe: string
}

export type Pied = "Droitier" | "Gaucher" | "NO"
const PIEDS: Pied[] = ["Droitier", "Gaucher", "NO"]

// carte « Joueur » de l'onglet Identité
export function CarteJoueur({ joueur, changerJoueur, pied, choisirPied }: {
    joueur: Joueur
    changerJoueur: (champ: keyof Joueur, texte: string) => void
    pied: Pied | null
    choisirPied: (pied: Pied) => void
}) {
    return (
        <Card className="bg-white/5 text-base">
            <CardContent className="gap-4">
                <h2 className="border-b border-white/10 pb-2 text-sm font-bold text-slate-300">
                    Joueur
                </h2>
                <div className="grid grid-cols-2 gap-3">
                    <Champ
                        label="Prénom"
                        valeur={joueur.prenom}
                        changer={(texte) => changerJoueur("prenom", texte)}
                    />
                    <Champ
                        label="Nom"
                        valeur={joueur.nom}
                        changer={(texte) => changerJoueur("nom", texte)}
                    />
                    <Champ
                        label="Date de naissance"
                        valeur={joueur.naissance}
                        changer={(texte) => changerJoueur("naissance", texte)}
                        type="date"
                    />
                    <Champ
                        label="Nationalité"
                        valeur={joueur.nationalite}
                        changer={(texte) => changerJoueur("nationalite", texte)}
                    />
                    <Champ
                        label="Club"
                        valeur={joueur.club}
                        changer={(texte) => changerJoueur("club", texte)}
                    />
                    <Champ
                        label="Équipe"
                        valeur={joueur.equipe}
                        changer={(texte) => changerJoueur("equipe", texte)}
                    />
                </div>

                {/* pied fort : 3 boutons, celui choisi s'allume en bleu OL */}
                <div className="flex flex-col gap-1">
                    <span className="text-xs text-slate-400">Pied fort</span>
                    <div className="grid grid-cols-3 gap-2">
                        {PIEDS.map((choix) => (
                            <button
                                key={choix}
                                type="button"
                                onClick={() => choisirPied(choix)}
                                className={cn(
                                    "h-11 rounded-lg text-sm ring-1 md:h-9",
                                    choix === pied ? "bg-[#0F239E] font-bold ring-[#0F239E]" : "text-slate-400 ring-white/10"
                                )}
                            >
                                {choix === "NO" ? "N.O." : choix}
                            </button>
                        ))}
                    </div>
                </div>
            </CardContent>
        </Card >
    )
}