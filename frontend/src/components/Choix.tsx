// une liste déroulante, avec son nom en petit au-dessus (Poste 1, Aisance…)
// options : ce qu'on propose ; la 1re ligne « — » veut dire « rien de choisi »
export function Choix({ label, valeur, changer, options }: {
    label: string
    valeur: string
    changer: (texte: string) => void
    options: string[]
}) {
    return (
        <label className="flex flex-col gap-1">
            <span className="text-xs text-slate-400">{label}</span>
            <select
                value={valeur}
                onChange={(e) => changer(e.target.value)}
                className="h-12 rounded-md border border-input bg-input/30 px-2.5 text-base md:h-10 md:text-sm"
            >
                <option value="">—</option>
                {options.map((option) => (
                    <option key={option} value={option}>
                        {option}
                    </option>
                ))}
            </select>
        </label>
    )
}