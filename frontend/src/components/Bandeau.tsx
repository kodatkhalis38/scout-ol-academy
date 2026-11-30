import { type Joueur, type Pied } from "@/components/CarteJoueur"
import { type PostesJoueur } from "@/components/CartePostes"
import { cn } from "@/lib/utils"

// âge du joueur aujourd'hui, à partir de la date de naissance "AAAA-MM-JJ" (ce que range la case date)
export function calculerAge(naissance: string) {
    const [annee, mois, jour] = naissance.split("-").map(Number) // "2008-03-14" → 2008, 3, 14
    const aujourdhui = new Date()                                // la date du jour (horloge du téléphone)
    const moisActuel = aujourdhui.getMonth() + 1                 // janvier = 0 pour l'ordinateur → on ajoute 1
    const jourActuel = aujourdhui.getDate()

    let age = aujourdhui.getFullYear() - annee                   // différence des années
    // anniversaire pas encore passé cette année → on enlève 1
    if (moisActuel < mois || (moisActuel === mois && jourActuel < jour)) age = age - 1
    return age
}


// bandeau en haut de l'écran : le récapitulatif vivant de ce que le scout tape dans Identité
export function Bandeau({ joueur, pied, postesJoueur }: {
    joueur: Joueur
    pied: Pied | null
    postesJoueur: PostesJoueur
}) {
    // « Noah DELACROIX » ; rien de tapé → texte vide
    const nomComplet = `${joueur.prenom} ${joueur.nom.toUpperCase()}`.trim()

    // les postes remplis seulement, dans l'ordre (le poste 1 en premier)
    const postes = [postesJoueur.poste1, postesJoueur.poste2, postesJoueur.poste3].filter((code) => code !== "")

    return (
        <div className="mb-6 flex flex-col gap-2 rounded-xl bg-linear-to-r from-[#0F239E]/60 via-[#0F239E]/15 to-transparent px-4 py-4 ring-1 ring-white/10 md:px-6">
            <h2 className="font-titre text-3xl tracking-wide md:text-4xl">
                {nomComplet || "Nouveau joueur"}
            </h2>


            {/* ligne de détails : chaque information n'apparaît que si elle est remplie */}
            <div className="flex flex-wrap items-center gap-x-3 gap-y-2 text-sm text-slate-300">
                {postes.map((code, i) => (
                    <span
                        key={i}
                        className={cn(
                            "rounded-md px-2 py-0.5 font-bold ring-1",
                            i === 0 ? "bg-[#E70039]/20 ring-[#E70039]/50" : "bg-white/5 ring-white/10"
                        )}
                    >
                        {code}
                    </span>
                ))}
                {joueur.naissance !== "" && (
                    <span>{calculerAge(joueur.naissance)} ans ({joueur.naissance.split("-").reverse().join("/")})</span>
                )}
                {joueur.club !== "" && <span>{joueur.club}</span>}
                {joueur.equipe !== "" && <span>{joueur.equipe}</span>}
                {pied !== null && <span>Pied fort : {pied === "NO" ? "N.O." : pied}</span>}
            </div>

        </div>
    )
}