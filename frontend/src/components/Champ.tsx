import { Input } from "@/components/ui/input"

// une case à remplir, avec son nom en petit au-dessus (Prénom, Nom, Club…)
// changer : ce qu'on fait quand le scout tape (décidé par le parent)
export function Champ({ label, valeur, changer, type }: {
    label: string
    valeur: string
    changer: (texte: string) => void
    type?: string
}) {
    return (
        <label className="flex flex-col gap-1">
            <span className="text-xs text-slate-400">{label}</span>
            <Input
                type={type}
                value={valeur}
                onChange={(e) => changer(e.target.value)}
                className="h-12 md:h-10"
            />
        </label>
    )
}