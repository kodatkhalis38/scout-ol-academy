import { Card, CardContent } from "@/components/ui/card"
import { Choix } from "@/components/Choix"

// les postes du joueur (1 à 3) et son aisance sur chacun, tout en texte ("" = rien de choisi)
export type PostesJoueur = {
    poste1: string
    aisance1: string
    poste2: string
    aisance2: string
    poste3: string
    aisance3: string
}

// les 3 niveaux d'aisance (libellés à confirmer avec le staff)
const AISANCES = ["Naturel", "Compétent", "Dépanne"]

// carte « Postes » de l'onglet Identité : le poste 1 choisit les critères des onglets
export function CartePostes({ postesJoueur, changerPoste, codes }: {
    postesJoueur: PostesJoueur
    changerPoste: (champ: keyof PostesJoueur, texte: string) => void
    codes: string[]
}) {
    return (
        <Card className="bg-white/5 text-base">
            <CardContent className="gap-4">
                <h2 className="border-b border-white/10 pb-2 text-sm font-bold text-slate-300">
                    Postes
                </h2>
                <span className="text-xs text-slate-400">Le poste 1 choisit les critères des onglets</span>

                {/* une ligne par poste : le poste à gauche, l'aisance à droite */}
                <div className="grid grid-cols-2 gap-3">
                    <Choix
                        label="Poste 1"
                        valeur={postesJoueur.poste1}
                        changer={(texte) => changerPoste("poste1", texte)}
                        options={codes}
                    />
                    <Choix
                        label="Aisance"
                        valeur={postesJoueur.aisance1}
                        changer={(texte) => changerPoste("aisance1", texte)}
                        options={AISANCES}
                    />
                    <Choix
                        label="Poste 2"
                        valeur={postesJoueur.poste2}
                        changer={(texte) => changerPoste("poste2", texte)}
                        options={codes}
                    />
                    <Choix
                        label="Aisance"
                        valeur={postesJoueur.aisance2}
                        changer={(texte) => changerPoste("aisance2", texte)}
                        options={AISANCES}
                    />
                    <Choix
                        label="Poste 3"
                        valeur={postesJoueur.poste3}
                        changer={(texte) => changerPoste("poste3", texte)}
                        options={codes}
                    />
                    <Choix
                        label="Aisance"
                        valeur={postesJoueur.aisance3}
                        changer={(texte) => changerPoste("aisance3", texte)}
                        options={AISANCES}
                    />
                </div>
            </CardContent>
        </Card>
    )
}