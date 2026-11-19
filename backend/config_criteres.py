MAPPING_POSTES = {
    "GB": "Gardiens",
    "DD": "Latéraux", "DG": "Latéraux", "DLD": "Latéraux", "DLG": "Latéraux",
    "DCD": "Centraux", "DCG": "Centraux",
    "MDC": "Milieux Défensifs", "MC": "Milieux Relayeurs",
    "MOC": "Milieux Offensifs", "MD": "Ailiers", "MG": "Ailiers",
    "AD": "Ailiers", "AG": "Ailiers", "BU": "Avant-Centres",
    "Aucun": "Aucun"
}

CRITERES_EVALUATION = {

    # region Latéraux
    "Latéraux": {
        "Technique": {
            "LAT_TEC_01": {"court": "Technique sous pression", "long": "Maîtrise technique sous pression"},
            "LAT_TEC_02": {"court": "Contrôle orienté", "long": "Contrôle orienté en course"},
            "LAT_TEC_03": {"court": "Conduite sécurisée", "long": "Conduite sécurisée le long de la ligne"},
            "LAT_TEC_04": {"court": "Sortie de pressing", "long": "Capacité à sortir d’un pressing court"},
            "LAT_TEC_05": {"court": "Deux pieds", "long": "Utilisation des deux pieds"},
            "LAT_TEC_06": {"court": "Relance pied faible", "long": "Relance intérieure pied faible"},
            "LAT_TEC_07": {"court": "Centre pied faible", "long": "Centre pied faible"},
            "LAT_TEC_08": {"court": "Jeu court", "long": "Jeu court des deux côtés du corps"},
            "LAT_TEC_09": {"court": "Centres variés", "long": "Qualité de centre variée"},
            "LAT_TEC_10": {"court": "Centre en course", "long": "Centre en pleine course"},
            "LAT_TEC_11": {"court": "Centre 1 touche", "long": "Centre en première intention"},
            "LAT_TEC_12": {"court": "Centre en retrait", "long": "Centre en retrait"},
            "LAT_TEC_13": {"court": "Passe espaces réduits", "long": "Qualité de passe dans les petits espaces"},
            "LAT_TEC_14": {"court": "Triangle ailier", "long": "Jeu combiné court (triangle ailier-milieu)"},
            "LAT_TEC_15": {"court": "Passe cassante", "long": "Passe cassant une ligne"},
            "LAT_TEC_16": {"court": "1-2 touches", "long": "Jeu en une ou deux touches"},
            "LAT_TEC_17": {"court": "Technique défensive", "long": "Technique défensive maîtrisée"},
            "LAT_TEC_18": {"court": "Tacle", "long": "Tacle maîtrisé"},
            "LAT_TEC_19": {"court": "Défense debout", "long": "Défendre debout"},
            "LAT_TEC_20": {"court": "Orientation porteur", "long": "Orientation du porteur vers l’extérieur"}
        },
        "Tactique": {
            "LAT_TAC_01": {"court": "Timing projection", "long": "Lecture des moments de projection"},
            "LAT_TAC_02": {"court": "Dédoublement", "long": "Savoir quand dédoubler"},
            "LAT_TAC_03": {"court": "Rester bas", "long": "Savoir quand rester bas"},
            "LAT_TAC_04": {"court": "Synchro ailier", "long": "Synchronisation avec l’ailier"},
            "LAT_TAC_05": {"court": "Équilibre défensif", "long": "Compréhension des équilibres défensifs"},
            "LAT_TAC_06": {"court": "Couvertures", "long": "Gestion des couvertures"},
            "LAT_TAC_07": {"court": "Second poteau", "long": "Défense du second poteau"},
            "LAT_TAC_08": {"court": "Repli", "long": "Repli rapide et structuré"},
            "LAT_TAC_09": {"court": "Polyvalence", "long": "Polyvalence de rôle"},
            "LAT_TAC_10": {"court": "Latéral classique", "long": "Latéral traditionnel"},
            "LAT_TAC_11": {"court": "Piston", "long": "Pistons (système à 3 centraux)"},
            "LAT_TAC_12": {"court": "Faux latéral", "long": "Faux latéral intérieur"},
            "LAT_TAC_13": {"court": "Transitions", "long": "Lecture des transitions"},
            "LAT_TAC_14": {"court": "Contre-pressing", "long": "Réaction immédiate à la perte"},
            "LAT_TAC_15": {"court": "Projection rapide", "long": "Projection rapide à la récupération"},
            "LAT_TAC_16": {"court": "1v1 défensif", "long": "Capacité à défendre en 1v1 isolé"},
            "LAT_TAC_17": {"court": "Occupation espaces", "long": "Occupation rationnelle des espaces"},
            "LAT_TAC_18": {"court": "Largeur", "long": "Largeur maximale en attaque"},
            "LAT_TAC_19": {"court": "Fermeture intervalle", "long": "Fermeture de l’intervalle intérieur"},
            "LAT_TAC_20": {"court": "Profondeur défensive", "long": "Gestion de la profondeur défensive"}
        },
        "Athlétique": {
            "LAT_ATH_01": {"court": "Répétition HI", "long": "Capacité à répéter les efforts haute intensité"},
            "LAT_ATH_02": {"court": "Sprints >25 km/h", "long": "Courses >25 km/h répétées"},
            "LAT_ATH_03": {"court": "Volume de jeu", "long": "Volume offensif + défensif constant"},
            "LAT_ATH_04": {"court": "Vitesse", "long": "Vitesse maximale et vitesse de réaction"},
            "LAT_ATH_05": {"court": "Sprint 10-30m", "long": "Sprint sur 10-30m"},
            "LAT_ATH_06": {"court": "Défense vs vitesse", "long": "Capacité à défendre face à un ailier rapide"},
            "LAT_ATH_07": {"court": "Changement direction", "long": "Puissance dans les changements de direction"},
            "LAT_ATH_08": {"court": "Duel 1v1", "long": "Duel 1v1"},
            "LAT_ATH_09": {"court": "Réactivité", "long": "Réactivité défensive"},
            "LAT_ATH_10": {"court": "Endurance poste", "long": "Endurance spécifique au poste"},
            "LAT_ATH_11": {"court": "90 minutes", "long": "90 minutes à haute activité"},
            "LAT_ATH_12": {"court": "Lucidité", "long": "Maintien de la lucidité technique"},
            "LAT_ATH_13": {"court": "Robustesse", "long": "Robustesse et prévention des blessures"},
            "LAT_ATH_14": {"court": "Solidité musculaire", "long": "Solidité musculaire"},
            "LAT_ATH_15": {"court": "Contacts", "long": "Résistance aux contacts"}
        },
        "Mental": {
            "LAT_MEN_01": {"court": "Scanning", "long": "Prise d'information permanente (scanning)"},
            "LAT_MEN_02": {"court": "Décision rapide", "long": "Capacité décisionnelle rapide"},
            "LAT_MEN_03": {"court": "Choix de jeu", "long": "Choix centre / intérieur / fixation"},
            "LAT_MEN_04": {"court": "Timing de passe", "long": "Lecture du timing de passe"},
            "LAT_MEN_05": {"court": "Résilience", "long": "Résilience défensive"},
            "LAT_MEN_06": {"court": "Gestion échec", "long": "Gérer l'échec après un dribble subi"},
            "LAT_MEN_07": {"court": "Persévérance", "long": "Continuer à attaquer après erreur"},
            "LAT_MEN_08": {"court": "Courage", "long": "Courage dans le duel"},
            "LAT_MEN_09": {"court": "Défense haute", "long": "Défendre loin du but"},
            "LAT_MEN_10": {"court": "Défense vs créatifs", "long": "Défendre des joueurs rapides et créatifs"},
            "LAT_MEN_11": {"court": "Discipline", "long": "Discipline tactique et concentration"},
            "LAT_MEN_12": {"court": "Second poteau", "long": "Défense du second poteau"},
            "LAT_MEN_13": {"court": "Consignes", "long": "Respect des consignes collectives"}
        },

        "Introduction": {
            "LAT_INTRO_01": "le latéral moderne n’est plus seulement un défenseur. Il est devenu :"
        },

        "Atouts":{
            "LAT_ATT_01": {"court": "Créateur excentré", "long": "Un créateur excentré (comme Trent Alexander-Arnold)"},
            "LAT_ATT_02": {"court": "Milieu supplémentaire", "long": "Un milieu supplémentaire dans le jeu intérieur"},
            "LAT_ATT_03": {"court": "Sprinteur répétitif", "long": "Un sprinteur répétitif"},
            "LAT_ATT_04": {"court": "Défenseur isolé", "long": "Un défenseur isolé en grand espace"}
        },

        "Citation":{
            "LAT_CIT_01": "Dans une logique centre de formation, le point différenciant aujourd’hui n’est plus seulement l’endurance ou le centre, mais la capacité à comprendre le jeu intérieur et à s’adapter au système."
        }
    },
# endregion

    # region Défenseurs Centraux
    "Centraux": {
        "Technique": {
            "CEN_TEC_01": {"court": "Technique sous pression", "long": "Maîtrise technique sous pression"},
            "CEN_TEC_02": {"court": "Contrôle orienté", "long": "Contrôle orienté face au pressing"},
            "CEN_TEC_03": {"court": "1-2 touches", "long": "Capacité à jouer en 1-2 touches"},
            "CEN_TEC_04": {"court": "Sortie dos au jeu", "long": "Sortie propre dos au jeu"},
            "CEN_TEC_05": {"court": "Relance", "long": "Qualité de relance courte et longue"},
            "CEN_TEC_06": {"court": "Passe verticale", "long": "Passe verticale cassant une ligne"},
            "CEN_TEC_07": {"court": "Diagonale ailier", "long": "Jeu diagonal vers l'ailier"},
            "CEN_TEC_08": {"court": "Changement d'aile", "long": "Changement d'aile précis"},
            "CEN_TEC_09": {"court": "Conduite", "long": "Conduite de balle progressive"},
            "CEN_TEC_10": {"court": "Fixation", "long": "Fixation balle au pied"},
            "CEN_TEC_11": {"court": "Port de balle", "long": "Port de balle pour créer un surnombre"},
            "CEN_TEC_12": {"court": "Élimination ligne", "long": "Capacité à éliminer la première ligne"},
            "CEN_TEC_13": {"court": "Jeu aérien", "long": "Jeu aérien maîtrisé"},
            "CEN_TEC_14": {"court": "Timing de saut", "long": "Timing de saut"},
            "CEN_TEC_15": {"court": "Têtes défensives", "long": "Direction des têtes défensives"},
            "CEN_TEC_16": {"court": "Apport CPA", "long": "Apport offensif sur CPA"},
            "CEN_TEC_17": {"court": "Technique défensive", "long": "Technique défensive propre"},
            "CEN_TEC_18": {"court": "Défense debout", "long": "Défense debout prioritaire"},
            "CEN_TEC_19": {"court": "Tacle", "long": "Tacle maîtrisé"},
            "CEN_TEC_20": {"court": "Duel surface", "long": "Gestion du duel dans la surface"}
        },
        "Tactique": {
            "CEN_TAC_01": {"court": "Anticipation", "long": "Lecture des trajectoires et anticipation"},
            "CEN_TAC_02": {"court": "Interception", "long": "Interception"},
            "CEN_TAC_03": {"court": "Coupe-passes", "long": "Coupe des passes intérieures"},
            "CEN_TAC_04": {"court": "Lecture jeu long", "long": "Lecture du jeu long adverse"},
            "CEN_TAC_05": {"court": "Profondeur", "long": "Gestion de la profondeur"},
            "CEN_TAC_06": {"court": "Bloc haut", "long": "Défense en bloc haut"},
            "CEN_TAC_07": {"court": "Ligne défensive", "long": "Maîtrise de la ligne défensive"},
            "CEN_TAC_08": {"court": "Synchro latéral", "long": "Synchronisation avec le latéral"},
            "CEN_TAC_09": {"court": "Sorties de balle", "long": "Compréhension des sorties de balle"},
            "CEN_TAC_10": {"court": "Placement", "long": "Se placer entre les lignes de pression"},
            "CEN_TAC_11": {"court": "Côté de relance", "long": "Identifier le bon côté de relance"},
            "CEN_TAC_12": {"court": "Adaptation système", "long": "Adapter son positionnement selon le système (3 ou 4 défenseurs)"},
            "CEN_TAC_13": {"court": "Transitions", "long": "Gestion des transitions défensives"},
            "CEN_TAC_14": {"court": "1v1 espace", "long": "Défendre en 1v1 en grand espace"},
            "CEN_TAC_15": {"court": "Repli", "long": "Repli intelligent"},
            "CEN_TAC_16": {"court": "Protection axe", "long": "Protection axe prioritaire"},
            "CEN_TAC_17": {"court": "Organisation", "long": "Communication et organisation"},
            "CEN_TAC_18": {"court": "Diriger ligne", "long": "Diriger la ligne"},
            "CEN_TAC_19": {"court": "Distances", "long": "Ajuster les distances"},
            "CEN_TAC_20": {"court": "Hors-jeu", "long": "Orchestrer le hors-jeu"}
        },
        "Athlétique": {
            "CEN_ATH_01": {"court": "Vitesse longue", "long": "Vitesse sur longue distance"},
            "CEN_ATH_02": {"court": "Défense profondeur", "long": "Défense de profondeur"},
            "CEN_ATH_03": {"court": "Rattrapage", "long": "Capacité à rattraper un attaquant lancé"},
            "CEN_ATH_04": {"court": "Puissance duel", "long": "Puissance dans les duels"},
            "CEN_ATH_05": {"court": "Épaule-épaule", "long": "Épaule contre épaule"},
            "CEN_ATH_06": {"court": "Contacts", "long": "Résistance au contact"},
            "CEN_ATH_07": {"court": "Ballons aériens", "long": "Solidité sur ballons aériens"},
            "CEN_ATH_08": {"court": "Explosivité", "long": "Explosivité sur premiers appuis"},
            "CEN_ATH_09": {"court": "Réaction déviation", "long": "Réaction à une déviation"},
            "CEN_ATH_10": {"court": "Démarrage", "long": "Démarrage court"},
            "CEN_ATH_11": {"court": "Endurance", "long": "Endurance spécifique"},
            "CEN_ATH_12": {"court": "Concentration 90'", "long": "Concentration physique sur 90 minutes"},
            "CEN_ATH_13": {"court": "Répétition duels", "long": "Capacité à répéter les duels"},
            "CEN_ATH_14": {"court": "Robustesse", "long": "Robustesse structurelle"},
            "CEN_ATH_15": {"court": "Chocs", "long": "Résistance aux chocs"},
            "CEN_ATH_16": {"court": "Prévention blessures", "long": "Prévention blessures (adducteurs, ischios)"}
        },
        "Mental": {
            "CEN_MEN_01": {"court": "Sang-froid", "long": "Sang-froid sous pression"},
            "CEN_MEN_02": {"court": "Calme surface", "long": "Ne pas paniquer dans la surface"},
            "CEN_MEN_03": {"court": "Calme pressing", "long": "Calme face au pressing"},
            "CEN_MEN_04": {"court": "Anticipation", "long": "Capacité d'anticipation"},
            "CEN_MEN_05": {"court": "Lecture intentions", "long": "Lecture précoce des intentions adverses"},
            "CEN_MEN_06": {"court": "Jeu d'avance", "long": "Jeu d'avance permanent"},
            "CEN_MEN_07": {"court": "Leadership", "long": "Leadership naturel"},
            "CEN_MEN_08": {"court": "Communication", "long": "Communication constante"},
            "CEN_MEN_09": {"court": "Responsabilité", "long": "Responsabilité dans les moments clés"},
            "CEN_MEN_10": {"court": "Influence ligne", "long": "Influence sur la ligne"},
            "CEN_MEN_11": {"court": "Résilience", "long": "Résilience"},
            "CEN_MEN_12": {"court": "Gestion erreur", "long": "Gérer une erreur individuelle"},
            "CEN_MEN_13": {"court": "Stabilité", "long": "Rester stable après un but encaissé"},
            "CEN_MEN_14": {"court": "Courage", "long": "Courage décisionnel"},
            "CEN_MEN_15": {"court": "Sortie sur 9", "long": "Sortir fort sur un 9"},
            "CEN_MEN_16": {"court": "Défense haute", "long": "Défendre haut et loin du but"}
        },

        "Introduction": {
            "CEN_INTRO_01": "le central moderne est un « milieu reculé ». Aujourd’hui, le très haut niveau demande :"
        },

        "Atouts":{
            "CEN_ATT_01": {"court": "Créateur de jeu", "long": "Un défenseur capable de créer le jeu (ex : Virgil van Dijk)"},
            "CEN_ATT_02": {"court": "Défenseur profondeur", "long": " Un central capable de défendre 50 mètres dans son dos (ex : Raphaël Varane)"},
            "CEN_ATT_03": {"court": "Hybride organisateur", "long": "Un profil hybride défenseur–organisateur (ex : Sergio Ramos)"}
        },

        "Citation":{
            "CEN_CIT_01": "La vraie rupture aujourd’hui en formation n’est plus le duel aérien. C’est la maîtrise du jeu sous pression + la gestion de la profondeur en bloc haut."
        }
    },
    # endregion

    # region Milieux Défensifs
    "Milieux Défensifs": {
        "Technique": {
            "MDF_TEC_01": {"court": "Technique sous pression", "long": "Maîtrise technique sous pression axiale"},
            "MDF_TEC_02": {"court": "Contrôle trafic", "long": "Contrôle orienté dans le trafic"},
            "MDF_TEC_03": {"court": "1-2 touches", "long": "Jeu en une ou deux touches"},
            "MDF_TEC_04": {"court": "Protection balle", "long": "Protection du ballon dos au jeu"},
            "MDF_TEC_05": {"court": "Passe multidirection", "long": "Qualité de passe multidirectionnelle"},
            "MDF_TEC_06": {"court": "Passe verticale", "long": "Passe verticale cassant une ligne"},
            "MDF_TEC_07": {"court": "Changement d'aile", "long": "Changement d'aile long et précis"},
            "MDF_TEC_08": {"court": "Jeu court", "long": "Jeu court sécurisé dans les petits espaces"},
            "MDF_TEC_09": {"court": "1 touche", "long": "Jeu à une touche"},
            "MDF_TEC_10": {"court": "Circulation", "long": "Fluidifier la circulation"},
            "MDF_TEC_11": {"court": "Sortie pressing", "long": "Sortir d'un pressing dense"},
            "MDF_TEC_12": {"court": "Renversement", "long": "Rediriger le jeu rapidement"},
            "MDF_TEC_13": {"court": "Conduite", "long": "Conduite de balle fonctionnelle"},
            "MDF_TEC_14": {"court": "Fixation", "long": "Fixation courte pour libérer un partenaire"},
            "MDF_TEC_15": {"court": "Port de balle", "long": "Port de balle pour casser la première ligne"},
            "MDF_TEC_16": {"court": "Technique défensive", "long": "Technique défensive propre"},
            "MDF_TEC_17": {"court": "Interception", "long": "Interception pied fort"},
            "MDF_TEC_18": {"court": "Tacle propre", "long": "Tacle maîtrisé sans faute"},
            "MDF_TEC_19": {"court": "Orientation porteur", "long": "Orientation du porteur vers zones fermées"}
        },
        "Tactique": {
            "MDF_TAC_01": {"court": "Anticipation", "long": "Lecture du jeu et anticipation"},
            "MDF_TAC_02": {"court": "Coupe-passes", "long": "Coupe des lignes de passe"},
            "MDF_TAC_03": {"court": "Entre les lignes", "long": "Positionnement entre lignes"},
            "MDF_TAC_04": {"court": "Interception", "long": "Interception proactive"},
            "MDF_TAC_05": {"court": "Équilibres", "long": "Gestion des équilibres"},
            "MDF_TAC_06": {"court": "Couverture latéraux", "long": "Couverture des latéraux projetés"},
            "MDF_TAC_07": {"court": "Compensation", "long": "Compensation lors des pertes"},
            "MDF_TAC_08": {"court": "Fermeture axe", "long": "Fermeture de l'axe prioritaire"},
            "MDF_TAC_09": {"court": "Première relance", "long": "Capacité à organiser la première relance"},
            "MDF_TAC_10": {"court": "Disponibilité", "long": "Se rendre disponible sous pression"},
            "MDF_TAC_11": {"court": "Côté faible", "long": "Identifier le côté faible"},
            "MDF_TAC_12": {"court": "Tempo", "long": "Ajuster le tempo (accélérer / temporiser)"},
            "MDF_TAC_13": {"court": "Transitions", "long": "Compréhension des transitions"},
            "MDF_TAC_14": {"court": "Contre-pressing", "long": "Réaction immédiate à la perte"},
            "MDF_TAC_15": {"court": "Stop contre", "long": "Stopper la contre-attaque"},
            "MDF_TAC_16": {"court": "Faute tactique", "long": "Faute tactique intelligente si nécessaire"},
            "MDF_TAC_17": {"court": "Adaptabilité", "long": "Adaptabilité systémique"},
            "MDF_TAC_18": {"court": "6 seul", "long": "6 seul devant la défense"},
            "MDF_TAC_19": {"court": "Double pivot", "long": "Double pivot"},
            "MDF_TAC_20": {"court": "6 hybride", "long": "6 hybride devenant central à la relance"}
        },
        "Athlétique": {
            "MDF_ATH_01": {"court": "Volume de course", "long": "Volume de course intelligent"},
            "MDF_ATH_02": {"court": "Déplacements courts", "long": "Déplacements courts répétés"},
            "MDF_ATH_03": {"court": "Couverture latérale", "long": "Couverture latérale constante"},
            "MDF_ATH_04": {"court": "Explosivité", "long": "Explosivité sur 5-10 mètres"},
            "MDF_ATH_05": {"court": "Interception", "long": "Interception"},
            "MDF_ATH_06": {"court": "Duel court", "long": "Duel court"},
            "MDF_ATH_07": {"court": "Puissance duel", "long": "Puissance dans le duel"},
            "MDF_ATH_08": {"court": "Contacts", "long": "Résistance au contact"},
            "MDF_ATH_09": {"court": "Protection balle", "long": "Protection du ballon"},
            "MDF_ATH_10": {"court": "Endurance", "long": "Endurance spécifique au rôle axial"},
            "MDF_ATH_11": {"court": "Intensité", "long": "Intensité continue"},
            "MDF_ATH_12": {"court": "Lucidité", "long": "Lucidité technique en fin de match"},
            "MDF_ATH_13": {"court": "Mobilité", "long": "Mobilité multidirectionnelle"},
            "MDF_ATH_14": {"court": "Orientation rapide", "long": "Capacité à tourner rapidement"},
            "MDF_ATH_15": {"court": "Réactivité", "long": "Réactivité dans les petits périmètres"}
        },
        "Mental": {
            "MDF_MEN_01": {"court": "Scanning", "long": "Prise d'information permanente (scanning)"},
            "MDF_MEN_02": {"court": "Lecture espaces", "long": "Lecture constante des espaces"},
            "MDF_MEN_03": {"court": "Calme", "long": "Calme décisionnel"},
            "MDF_MEN_04": {"court": "Résistance pressing", "long": "Résister au pressing"},
            "MDF_MEN_05": {"court": "Patience", "long": "Ne pas forcer la passe verticale"},
            "MDF_MEN_06": {"court": "Responsabilités", "long": "Sens des responsabilités"},
            "MDF_MEN_07": {"court": "Solution constante", "long": "Être solution constante"},
            "MDF_MEN_08": {"court": "Temps faibles", "long": "Assumer les temps faibles"},
            "MDF_MEN_09": {"court": "Discipline", "long": "Discipline tactique"},
            "MDF_MEN_10": {"court": "Respect zones", "long": "Respect des zones"},
            "MDF_MEN_11": {"court": "Structure", "long": "Maintien de la structure"},
            "MDF_MEN_12": {"court": "Leadership", "long": "Leadership silencieux"},
            "MDF_MEN_13": {"court": "Orientation", "long": "Orientation des partenaires"},
            "MDF_MEN_14": {"court": "Communication", "long": "Communication préventive"}
        },

        "Introduction": {
            "MDF_INTRO_01": "le 6 moderne est un chef d’orchestre défensif. Il peut être :"
        },

        "Atouts":{
            "MDF_ATT_01": {"court": "Régulateur technique", "long": "Un régulateur technique (ex : Sergio Busquets)"},
            "MDF_ATT_02": {"court": "Récupérateur dynamique", "long": "Un récupérateur dynamique (ex : N'Golo Kanté)"},
            "MDF_ATT_03": {"court": "6 organisateur", "long": "Un 6 organisateur hybride (ex : Rodri)"}
        },

        "Citation":{
            "MDF_CIT_01": "La vraie différence au très haut niveau aujourd’hui n’est pas la récupération seule. C’est la capacité à penser le jeu avant de recevoir le ballon."
        }

    },
    # endregion

    # region Milieux Relayeurs
    "Milieux Relayeurs": {
        "Technique": {
            "MRE_TEC_01": {"court": "Technique sous pression", "long": "Maîtrise technique sous pression dynamique"},
            "MRE_TEC_02": {"court": "Contrôle orienté", "long": "Contrôle orienté en mouvement"},
            "MRE_TEC_03": {"court": "1-2 touches", "long": "Jeu en 1-2 touches dans le trafic"},
            "MRE_TEC_04": {"court": "Protection balle", "long": "Protection du ballon en course"},
            "MRE_TEC_05": {"court": "Passe verticale", "long": "Qualité de passe verticale"},
            "MRE_TEC_06": {"court": "Passe cassante", "long": "Passe cassant une ligne"},
            "MRE_TEC_07": {"court": "Passe demi-espace", "long": "Passe dans le demi-espace"},
            "MRE_TEC_08": {"court": "Combinaisons", "long": "Jeu combiné rapide dans les intervalles"},
            "MRE_TEC_09": {"court": "Dribble", "long": "Capacité à éliminer balle au pied"},
            "MRE_TEC_10": {"court": "Conduite", "long": "Conduite progressive"},
            "MRE_TEC_11": {"court": "Fixation", "long": "Fixation pour libérer un partenaire"},
            "MRE_TEC_12": {"court": "Changement rythme", "long": "Changement de rythme court"},
            "MRE_TEC_13": {"court": "Frappe", "long": "Frappe de balle"},
            "MRE_TEC_14": {"court": "Tir lointain", "long": "Tir lointain"},
            "MRE_TEC_15": {"court": "Frappe sur remise", "long": "Frappe après remise"},
            "MRE_TEC_16": {"court": "Entrée surface", "long": "Timing d'entrée dans la surface"},
            "MRE_TEC_17": {"court": "Changement d'aile", "long": "Jeu long/changement d'aile"},
            "MRE_TEC_18": {"court": "Inversion", "long": "Inversion rapide"}
        },
        "Tactique": {
            "MRE_TAC_01": {"court": "Côté faible", "long": "Lecture du côté faible"},
            "MRE_TAC_02": {"court": "Espaces intermédiaires", "long": "Lecture des espaces intermédiaires"},
            "MRE_TAC_03": {"court": "Demi-espace", "long": "Occupation du demi-espace"},
            "MRE_TAC_04": {"court": "Entre les lignes", "long": "Jeu entre les lignes"},
            "MRE_TAC_05": {"court": "Synchro couloir", "long": "Synchronisation avec l'ailier et le latéral"},
            "MRE_TAC_06": {"court": "Projection", "long": "Projection offensive intelligente"},
            "MRE_TAC_07": {"court": "Courses surface", "long": "Timing des courses dans la surface"},
            "MRE_TAC_08": {"court": "Deuxième vague", "long": "Arrivées en deuxième vague"},
            "MRE_TAC_09": {"court": "Soutien/profondeur", "long": "Alternance soutien / profondeur"},
            "MRE_TAC_10": {"court": "Apport défensif", "long": "Contribution défensive structurée"},
            "MRE_TAC_11": {"court": "Repli", "long": "Repli rapide"},
            "MRE_TAC_12": {"court": "Pressing", "long": "Pressing coordonné"},
            "MRE_TAC_13": {"court": "Lignes de passe", "long": "Fermeture de ligne de passe"},
            "MRE_TAC_14": {"court": "Transitions", "long": "Compréhension des transitions"},
            "MRE_TAC_15": {"court": "Accélération", "long": "Accélérer à la récupération"},
            "MRE_TAC_16": {"court": "Temporisation", "long": "Temporiser si nécessaire"},
            "MRE_TAC_17": {"court": "Replacement", "long": "Se replacer immédiatement à la perte"},
            "MRE_TAC_18": {"court": "Adaptabilité", "long": "Adaptabilité systémique (8 dans un 4-3-3, Relayeur d'un double pivot)"},
            "MRE_TAC_19": {"court": "8 haut", "long": "8 haut proche du 10"}
        },
        "Athlétique": {
            "MRE_ATH_01": {"court": "Courses longues", "long": "Capacité à répéter les courses longues"},
            "MRE_ATH_02": {"court": "Box-to-box", "long": "Box-to-box constant"},
            "MRE_ATH_03": {"court": "Projection-repli", "long": "Projection + repli"},
            "MRE_ATH_04": {"court": "Puissance aérobie", "long": "Puissance aérobie élevée"},
            "MRE_ATH_05": {"court": "Volume de course", "long": "Volume de course > moyenne équipe"},
            "MRE_ATH_06": {"court": "Intensité technique", "long": "Maintien de l'intensité technique"},
            "MRE_ATH_07": {"court": "Explosivité", "long": "Explosivité intermédiaire"},
            "MRE_ATH_08": {"court": "Démarrage", "long": "Démarrage sur 10-20 m"},
            "MRE_ATH_09": {"court": "Duel médian", "long": "Duel en zone médiane"},
            "MRE_ATH_10": {"court": "Mobilité", "long": "Mobilité multidirectionnelle"},
            "MRE_ATH_11": {"court": "Appuis", "long": "Changements d'appuis fréquents"},
            "MRE_ATH_12": {"court": "Réactivité", "long": "Réactivité dans les petits espaces"},
            "MRE_ATH_13": {"court": "Contacts", "long": "Résistance au contact"},
            "MRE_ATH_14": {"court": "Duels axiaux", "long": "Duels axiaux"},
            "MRE_ATH_15": {"court": "Protection balle", "long": "Protection balle en mouvement"}
        },
        "Mental": {
            "MRE_MEN_01": {"court": "Lecture du jeu", "long": "Lecture permanente du jeu"},
            "MRE_MEN_02": {"court": "Scanning", "long": "Scanning avant réception"},
            "MRE_MEN_03": {"court": "Intervalles", "long": "Identification des intervalles"},
            "MRE_MEN_04": {"court": "Décision rapide", "long": "Capacité décisionnelle rapide"},
            "MRE_MEN_05": {"court": "Accélérer/sécuriser", "long": "Accélérer ou sécuriser"},
            "MRE_MEN_06": {"court": "Vertical/latéral", "long": "Jouer vertical ou latéral"},
            "MRE_MEN_07": {"court": "Intelligence situation", "long": "Intelligence situationnelle"},
            "MRE_MEN_08": {"court": "Momentum", "long": "Comprendre le momentum du match"},
            "MRE_MEN_09": {"court": "Dosage projection", "long": "Adapter son volume de projection"},
            "MRE_MEN_10": {"court": "Engagement", "long": "Engagement compétitif"},
            "MRE_MEN_11": {"court": "Intensité", "long": "Intensité constante"},
            "MRE_MEN_12": {"court": "Influence", "long": "Influence émotionnelle positive"},
            "MRE_MEN_13": {"court": "Polyvalence", "long": "Polyvalence mentale"},
            "MRE_MEN_14": {"court": "6-8-10", "long": "Capacité à jouer 6, 8 ou 10"},
            "MRE_MEN_15": {"court": "Scénarios", "long": "S'adapter aux scénarios de match"}
        },

        "Introduction": {
            "MRE_INTRO_01": "le relayeur moderne est un « accélérateur intelligent ». Il peut être :"
        },

        "Atouts":{
            "MRE_ATT_01": {"court": "8 organisateur", "long": "Un 8 organisateur (ex : Luka Modrić)"},
            "MRE_ATT_02": {"court": "8 percussion", "long": "Un 8 projection / percussion (ex : Jude Bellingham)"},
            "MRE_ATT_03": {"court": "8 pressing", "long": "Un 8 pressing / volume (ex : Federico Valverde)"}
        },

        "Citation":{
            "MRE_CIT_01": "Aujourd’hui, la différence au très haut niveau ne se fait plus seulement sur le volume de course. Elle se fait sur la capacité à choisir le bon tempo au bon moment."
        }
    },
    # endregion

    # region Milieux Offensifs
    "Milieux Offensifs": {
        "Technique": {
            "MOF_TEC_01": {"court": "Technique espace réduit", "long": "Maîtrise technique en espace réduit"},
            "MOF_TEC_02": {"court": "Contrôle orienté", "long": "Contrôle orienté court"},
            "MOF_TEC_03": {"court": "1-2 touches", "long": "Jeu en 1-2 touches sous pression"},
            "MOF_TEC_04": {"court": "Protection balle", "long": "Protection du ballon dos au jeu"},
            "MOF_TEC_05": {"court": "Dernière passe", "long": "Qualité de dernière passe"},
            "MOF_TEC_06": {"court": "Passe dans le dos", "long": "Passe dans le dos de la défense"},
            "MOF_TEC_07": {"court": "Passe en rupture", "long": "Passe en rupture dans le demi-espace"},
            "MOF_TEC_08": {"court": "Timing intervalle", "long": "Timing parfait dans l'intervalle"},
            "MOF_TEC_09": {"court": "Élimination", "long": "Capacité d'élimination courte"},
            "MOF_TEC_10": {"court": "Dribble", "long": "Dribble court"},
            "MOF_TEC_11": {"court": "Crochet", "long": "Crochet intérieur / extérieur"},
            "MOF_TEC_12": {"court": "Changement rythme", "long": "Changement de rythme sur 3-5 mètres"},
            "MOF_TEC_13": {"court": "Frappe", "long": "Frappe de balle variée"},
            "MOF_TEC_14": {"court": "Tir mi-distance", "long": "Tir mi-distance"},
            "MOF_TEC_15": {"court": "Frappe en conduite", "long": "Frappe en sortie de conduite"},
            "MOF_TEC_16": {"court": "Finition", "long": "Finition rapide dans la surface"},
            "MOF_TEC_17": {"court": "Jeu combiné", "long": "Jeu combiné avancé"},
            "MOF_TEC_18": {"court": "Appui-remise", "long": "Appui-remise"},
            "MOF_TEC_19": {"court": "Jeu à 3", "long": "Jeu à 3 dans les intervalles"},
            "MOF_TEC_20": {"court": "Appels attaquant", "long": "Compréhension des courses de l'attaquant"}
        },
        "Tactique": {
            "MOF_TAC_01": {"court": "Entre les lignes", "long": "Lecture des espaces entre les lignes"},
            "MOF_TAC_02": {"court": "Démarquage", "long": "Se rendre invisible au marquage"},
            "MOF_TAC_03": {"court": "Zones libres", "long": "Trouver les zones libres"},
            "MOF_TAC_04": {"court": "Dos des milieux", "long": "Se déplacer dans le dos des milieux adverses"},
            "MOF_TAC_05": {"court": "Timing offensif", "long": "Compréhension du timing offensif"},
            "MOF_TAC_06": {"court": "Bon timing", "long": "Jouer au bon moment"},
            "MOF_TAC_07": {"court": "Attirer", "long": "Retarder pour attirer"},
            "MOF_TAC_08": {"court": "Déséquilibre", "long": "Accélérer pour déséquilibrer"},
            "MOF_TAC_09": {"court": "Tempo", "long": "Capacité à influencer le tempo"},
            "MOF_TAC_10": {"court": "Ralentir", "long": "Ralentir dans les temps faibles"},
            "MOF_TAC_11": {"court": "Transition rapide", "long": "Accélérer en transition"},
            "MOF_TAC_12": {"court": "Pressing axial", "long": "Participation au pressing axial"},
            "MOF_TAC_13": {"court": "Orientation", "long": "Orientation vers un côté"},
            "MOF_TAC_14": {"court": "Déclenchement", "long": "Déclenchement coordonné"},
            "MOF_TAC_15": {"court": "Polyvalence", "long": "Adaptabilité positionnelle"},
            "MOF_TAC_16": {"court": "10 axial", "long": "10 axial"},
            "MOF_TAC_17": {"court": "Faux ailier", "long": "Faux ailier intérieur"},
            "MOF_TAC_18": {"court": "8 offensif", "long": "8 offensif dans un 4-3-3"}
        },
        "Athlétique": {
            "MOF_ATH_01": {"court": "Explosivité", "long": "Explosivité courte distance"},
            "MOF_ATH_02": {"court": "Démarrage", "long": "Démarrage sur 5-10 m"},
            "MOF_ATH_03": {"court": "Séparation", "long": "Séparation rapide du défenseur"},
            "MOF_ATH_04": {"court": "Mobilité", "long": "Mobilité multidirectionnelle"},
            "MOF_ATH_05": {"court": "Appuis", "long": "Changements d'appuis fréquents"},
            "MOF_ATH_06": {"court": "Fluidité", "long": "Fluidité dans les petits espaces"},
            "MOF_ATH_07": {"court": "Coordination", "long": "Coordination fine"},
            "MOF_ATH_08": {"court": "Geste-vision", "long": "Synchronisation geste / vision"},
            "MOF_ATH_09": {"court": "Équilibre", "long": "Équilibre après contact"},
            "MOF_ATH_10": {"court": "Contacts", "long": "Résistance aux contacts"},
            "MOF_ATH_11": {"court": "Protection balle", "long": "Protection du ballon"},
            "MOF_ATH_12": {"court": "Duel court", "long": "Duel court axial"},
            "MOF_ATH_13": {"court": "Répétition efforts", "long": "Capacité à répéter les efforts offensifs"},
            "MOF_ATH_14": {"court": "Appels", "long": "Multiplication des appels"},
            "MOF_ATH_15": {"court": "Lucidité", "long": "Maintien de la lucidité technique"}
        },
        "Mental": {
            "MOF_MEN_01": {"court": "Vision périphérique", "long": "Vision périphérique avancée"},
            "MOF_MEN_02": {"court": "Lecture des appels", "long": "Lecture simultanée des appels"},
            "MOF_MEN_03": {"court": "Anticipation", "long": "Anticipation des mouvements"},
            "MOF_MEN_04": {"court": "Créativité", "long": "Créativité situationnelle"},
            "MOF_MEN_05": {"court": "Imprévu", "long": "Solutions imprévues"},
            "MOF_MEN_06": {"court": "Improvisation", "long": "Capacité à improviser dans le cadre collectif"},
            "MOF_MEN_07": {"court": "Courage", "long": "Courage décisionnel"},
            "MOF_MEN_08": {"court": "Passe difficile", "long": "Oser la passe difficile"},
            "MOF_MEN_09": {"court": "Responsabilité", "long": "Prendre la responsabilité du jeu"},
            "MOF_MEN_10": {"court": "Émotions", "long": "Gestion émotionnelle"},
            "MOF_MEN_11": {"court": "Influence", "long": "Rester influent même peu servi"},
            "MOF_MEN_12": {"court": "Résilience", "long": "Résilience après perte de balle"},
            "MOF_MEN_13": {"court": "Personnalité", "long": "Personnalité influente"},
            "MOF_MEN_14": {"court": "Demande ballon", "long": "Demander le ballon"},
            "MOF_MEN_15": {"court": "Moments clés", "long": "Assumer les moments clés"}
        },

        "Introduction": {
            "MOF_INTRO_01": "Le 10 moderne est un « accélérateur de déséquilibre ». Il peut être :"
        },

        "Atouts":{
            "MOF_ATT_01": {"court": "Créateur libre", "long": "Un créateur libre (ex : Kevin De Bruyne)"},
            "MOF_ATT_02": {"court": "10 dribbleur", "long": "Un 10 dribbleur axial (ex : Jamal Musiala)"},
            "MOF_ATT_03": {"court": "10 buteur", "long": "Un 10 buteur moderne (ex : Martin Ødegaard)"}
        },

        "Citation":{
            "MOF_CIT_01": "La différence au très haut niveau ne se fait plus seulement sur la qualité technique. Elle se fait sur la vitesse de lecture + la prise de décision dans les 3 secondes après réception."
        }
    },
    # endregion

    # region Ailiers
    "Ailiers": {
        "Technique": {
            "AIL_TEC_01": {"court": "1v1", "long": "Maîtrise du 1v1 offensif"},
            "AIL_TEC_02": {"court": "Dribble", "long": "Dribble court et long"},
            "AIL_TEC_03": {"court": "Changement rythme", "long": "Changement de rythme"},
            "AIL_TEC_04": {"court": "Élimination", "long": "Capacité à éliminer extérieur / intérieur"},
            "AIL_TEC_05": {"court": "Deux pieds", "long": "Utilisation des deux pieds"},
            "AIL_TEC_06": {"court": "Centre pied faible", "long": "Centre pied faible"},
            "AIL_TEC_07": {"court": "Frappe pied faible", "long": "Frappe pied faible"},
            "AIL_TEC_08": {"court": "Conduite", "long": "Conduite intérieure / extérieure"},
            "AIL_TEC_09": {"court": "Centres variés", "long": "Qualité de centre variée"},
            "AIL_TEC_10": {"court": "Centre en course", "long": "Centre en course"},
            "AIL_TEC_11": {"court": "Centre en retrait", "long": "Centre en retrait"},
            "AIL_TEC_12": {"court": "Centre 1 touche", "long": "Centre en première intention"},
            "AIL_TEC_13": {"court": "Finition", "long": "Finition dans la surface"},
            "AIL_TEC_14": {"court": "Second poteau", "long": "Appel second poteau"},
            "AIL_TEC_15": {"court": "Frappe angle fermé", "long": "Frappe en angle fermé"},
            "AIL_TEC_16": {"court": "Finition 1 touche", "long": "Finition en une touche"},
            "AIL_TEC_17": {"court": "Jeu combiné", "long": "Jeu combiné rapide"},
            "AIL_TEC_18": {"court": "Appui-remise", "long": "Appui-remise avec le latéral"},
            "AIL_TEC_19": {"court": "Demi-espace", "long": "Jeu dans le demi-espace"},
            "AIL_TEC_20": {"court": "Remise courte", "long": "Remise courte dans l'intervalle"}
        },
        "Tactique": {
            "AIL_TAC_01": {"court": "Lecture espaces", "long": "Lecture des espaces latéraux et intérieurs"},
            "AIL_TAC_02": {"court": "Fixer large", "long": "Fixer large"},
            "AIL_TAC_03": {"court": "Rentrer demi-espace", "long": "Rentrer dans le demi-espace"},
            "AIL_TAC_04": {"court": "Largeur/intérieur", "long": "Alterner largeur / intérieur"},
            "AIL_TAC_05": {"court": "Timing appels", "long": "Timing des appels"},
            "AIL_TAC_06": {"court": "Appel profondeur", "long": "Appel profondeur extérieur"},
            "AIL_TAC_07": {"court": "Appel intérieur", "long": "Appel intérieur dans le dos du latéral"},
            "AIL_TAC_08": {"court": "Lien avec le 9", "long": "Coordination avec le 9"},
            "AIL_TAC_09": {"court": "Apport défensif", "long": "Contribution défensive"},
            "AIL_TAC_10": {"court": "Repli", "long": "Repli rapide"},
            "AIL_TAC_11": {"court": "Fermeture passe", "long": "Fermeture ligne de passe latérale"},
            "AIL_TAC_12": {"court": "Aide latéral", "long": "Aide au latéral"},
            "AIL_TAC_13": {"court": "Transitions", "long": "Compréhension des transitions"},
            "AIL_TAC_14": {"court": "Projection", "long": "Projection immédiate à la récupération"},
            "AIL_TAC_15": {"court": "Attaque espace", "long": "Attaque de l'espace libre"},
            "AIL_TAC_16": {"court": "Polyvalence", "long": "Adaptabilité positionnelle"},
            "AIL_TAC_17": {"court": "Pied inversé", "long": "Ailier pied fort / pied inversé"},
            "AIL_TAC_18": {"court": "Faux ailier", "long": "Faux ailier intérieur"},
            "AIL_TAC_19": {"court": "Joueur de couloir", "long": "Joueur de couloir dans système à 3 centraux"}
        },
        "Athlétique": {
            "AIL_ATH_01": {"court": "Vitesse max", "long": "Vitesse maximale élevée"},
            "AIL_ATH_02": {"court": "Sprint 20-40m", "long": "Sprint sur 20-40 m"},
            "AIL_ATH_03": {"court": "Accélérations", "long": "Capacité à répéter les accélérations"},
            "AIL_ATH_04": {"court": "Explosivité", "long": "Explosivité sur premiers appuis"},
            "AIL_ATH_05": {"court": "Démarrage", "long": "Démarrage court"},
            "AIL_ATH_06": {"court": "Séparation", "long": "Séparation rapide du défenseur"},
            "AIL_ATH_07": {"court": "Répétition efforts", "long": "Capacité à répéter les efforts"},
            "AIL_ATH_08": {"court": "1v1 répétés", "long": "Multiples 1v1 dans un match"},
            "AIL_ATH_09": {"court": "Repli-projection", "long": "Repli + projection constante"},
            "AIL_ATH_10": {"court": "Agilité", "long": "Agilité multidirectionnelle"},
            "AIL_ATH_11": {"court": "Appuis", "long": "Changements d'appuis"},
            "AIL_ATH_12": {"court": "Dribble espace réduit", "long": "Dribbles dans espace réduit"},
            "AIL_ATH_13": {"court": "Contacts", "long": "Résistance au contact"},
            "AIL_ATH_14": {"court": "Équilibre", "long": "Maintien de l'équilibre"},
            "AIL_ATH_15": {"court": "Protection balle", "long": "Protection balle en course"}
        },
        "Mental": {
            "AIL_MEN_01": {"court": "Audace", "long": "Audace dans le duel"},
            "AIL_MEN_02": {"court": "Provocation", "long": "Oser provoquer"},
            "AIL_MEN_03": {"court": "Rebond", "long": "Recommencer après échec"},
            "AIL_MEN_04": {"court": "Décision rapide", "long": "Capacité décisionnelle rapide"},
            "AIL_MEN_05": {"court": "Dribble/centre", "long": "Dribbler ou centrer"},
            "AIL_MEN_06": {"court": "Tir/remise", "long": "Tirer ou remettre"},
            "AIL_MEN_07": {"court": "Créativité", "long": "Créativité situationnelle"},
            "AIL_MEN_08": {"court": "Imprévu", "long": "Solutions imprévues"},
            "AIL_MEN_09": {"court": "Variété", "long": "Variété dans les gestes"},
            "AIL_MEN_10": {"court": "Résilience", "long": "Résilience émotionnelle"},
            "AIL_MEN_11": {"court": "Gestion perte", "long": "Accepter la perte de balle"},
            "AIL_MEN_12": {"court": "Influence", "long": "Rester influent malgré le marquage"},
            "AIL_MEN_13": {"court": "Décisif", "long": "Mentalité de joueur décisif"},
            "AIL_MEN_14": {"court": "Création danger", "long": "Chercher à créer danger"},
            "AIL_MEN_15": {"court": "Moments clés", "long": "Assumer les moments clés"}
        },

        "Introduction": {
            "AIL_INTRO_01": "l’ailier moderne est un « déséquilibreur décisif ». Il peut être :"
        },

        "Atouts":{
            "AIL_ATT_01": {"court": "Percussion profondeur", "long": "Un ailier percussion / profondeur (ex : Kylian Mbappé)"},
            "AIL_ATT_02": {"court": "Créatif intérieur", "long": "Un ailier créatif intérieur (ex : Mohamed Salah)"},
            "AIL_ATT_03": {"court": "Associatif technique", "long": "Un ailier associatif technique (ex : Bukayo Saka)"}
        },

        "Citation":{
            "AIL_CIT_01": "Aujourd’hui, la vraie différence au très haut niveau ne se fait plus uniquement sur la vitesse. Elle se fait sur la qualité des choix dans les 20 derniers mètres."
        }
    },
    # endregion

    # region Avant-Centres
    "Avant-Centres": {
        "Technique": {
            "AVC_TEC_01": {"court": "Finition", "long": "Finition variée et efficace"},
            "AVC_TEC_02": {"court": "Frappe 1 touche", "long": "Frappe en une touche"},
            "AVC_TEC_03": {"court": "Finition pied faible", "long": "Finition pied faible"},
            "AVC_TEC_04": {"court": "Jeu de tête", "long": "Jeu de tête offensif"},
            "AVC_TEC_05": {"court": "Adaptation geste", "long": "Adaptation du geste à la situation"},
            "AVC_TEC_06": {"court": "Dos au but", "long": "Jeu dos au but"},
            "AVC_TEC_07": {"court": "Contrôle orienté", "long": "Contrôle orienté sous pression"},
            "AVC_TEC_08": {"court": "Protection balle", "long": "Protection du ballon"},
            "AVC_TEC_09": {"court": "Remise courte", "long": "Remise courte précise"},
            "AVC_TEC_10": {"court": "Attaque du centre", "long": "Qualité d'attaque du centre"},
            "AVC_TEC_11": {"court": "Premier poteau", "long": "Timing premier poteau"},
            "AVC_TEC_12": {"court": "Second poteau", "long": "Lecture second poteau"},
            "AVC_TEC_13": {"court": "Ajustement course", "long": "Ajustement de course"},
            "AVC_TEC_14": {"court": "Petits espaces", "long": "Capacité à jouer dans les petits espaces"},
            "AVC_TEC_15": {"court": "Contrôle-frappe", "long": "Enchaînement contrôle-frappe"},
            "AVC_TEC_16": {"court": "Déviation", "long": "Déviation rapide"},
            "AVC_TEC_17": {"court": "Jeu combiné", "long": "Jeu combiné court"},
            "AVC_TEC_18": {"court": "Conduite", "long": "Conduite de balle en projection"},
            "AVC_TEC_19": {"court": "Attaque espace", "long": "Attaque d'espace"},
            "AVC_TEC_20": {"court": "Duel défenseur", "long": "Duel face au dernier défenseur"},
            "AVC_TEC_21": {"court": "Face-à-face", "long": "Gestion du face-à-face"}
        },
        "Tactique": {
            "AVC_TAC_01": {"court": "Lecture profondeur", "long": "Lecture de la profondeur"},
            "AVC_TAC_02": {"court": "Appel dans le dos", "long": "Appel dans le dos"},
            "AVC_TAC_03": {"court": "Appel croisé", "long": "Appel croisé"},
            "AVC_TAC_04": {"court": "Soutien/profondeur", "long": "Alternance soutien / profondeur"},
            "AVC_TAC_05": {"court": "Fixer défense", "long": "Capacité à fixer la défense"},
            "AVC_TAC_06": {"court": "Mobilité", "long": "Mobilité pour désorganiser"},
            "AVC_TAC_07": {"court": "Fixation central", "long": "Fixation du central"},
            "AVC_TAC_08": {"court": "Création d'espace", "long": "Création d'espace pour les 10 / ailiers"},
            "AVC_TAC_09": {"court": "Circuits offensifs", "long": "Compréhension des circuits offensifs"},
            "AVC_TAC_10": {"court": "Jeu à 3", "long": "Jeu à 3 dans l'axe"},
            "AVC_TAC_11": {"court": "Décrochage", "long": "Décrochage intelligent"},
            "AVC_TAC_12": {"court": "Occupation surface", "long": "Occupation de la surface"},
            "AVC_TAC_13": {"court": "Pressing", "long": "Participation au pressing"},
            "AVC_TAC_14": {"court": "Orientation", "long": "Orientation du jeu"},
            "AVC_TAC_15": {"court": "Déclenchement", "long": "Déclenchement coordonné"},
            "AVC_TAC_16": {"court": "Pressing relance", "long": "Intensité sur relance centrale"},
            "AVC_TAC_17": {"court": "Adaptabilité", "long": "Adaptabilité de rôle"},
            "AVC_TAC_18": {"court": "9 de surface", "long": "9 de surface"},
            "AVC_TAC_19": {"court": "Faux 9", "long": "9 mobile / faux 9"},
            "AVC_TAC_20": {"court": "9 pivot", "long": "9 pivot dans système à deux attaquants"}
        },
        "Athlétique": {
            "AVC_ATH_01": {"court": "Explosivité", "long": "Explosivité sur premiers mètres"},
            "AVC_ATH_02": {"court": "Démarrage", "long": "Démarrage court"},
            "AVC_ATH_03": {"court": "Attaque de zone", "long": "Attaque de zone"},
            "AVC_ATH_04": {"court": "Puissance duel", "long": "Puissance dans le duel"},
            "AVC_ATH_05": {"court": "Contact défenseur", "long": "Contact avec défenseur"},
            "AVC_ATH_06": {"court": "Jeu aérien", "long": "Jeu aérien"},
            "AVC_ATH_07": {"court": "Protection balle", "long": "Protection du ballon"},
            "AVC_ATH_08": {"court": "Vitesse", "long": "Vitesse sur moyenne distance"},
            "AVC_ATH_09": {"court": "Appel profondeur", "long": "Appel profondeur 20-30 m"},
            "AVC_ATH_10": {"court": "Séparation", "long": "Séparation du central"},
            "AVC_ATH_11": {"court": "Répétition appels", "long": "Capacité à répéter les appels"},
            "AVC_ATH_12": {"court": "Courses", "long": "Multiplication des courses"},
            "AVC_ATH_13": {"court": "Lucidité", "long": "Maintien de la lucidité en fin de match"},
            "AVC_ATH_14": {"court": "Robustesse", "long": "Robustesse physique"},
            "AVC_ATH_15": {"court": "Chocs", "long": "Résistance aux chocs"},
            "AVC_ATH_16": {"court": "Disponibilité", "long": "Disponibilité permanente"}
        },
        "Mental": {
            "AVC_MEN_01": {"court": "Instinct buteur", "long": "Instinct de buteur"},
            "AVC_MEN_02": {"court": "Anticipation", "long": "Anticipation trajectoire"},
            "AVC_MEN_03": {"court": "Sens du rebond", "long": "Sens du rebond"},
            "AVC_MEN_04": {"court": "Opportunisme", "long": "Opportunisme"},
            "AVC_MEN_05": {"court": "Calme surface", "long": "Calme dans la surface"},
            "AVC_MEN_06": {"court": "Face-à-face", "long": "Gestion du face-à-face"},
            "AVC_MEN_07": {"court": "Maîtrise émotionnelle", "long": "Maîtrise émotionnelle"},
            "AVC_MEN_08": {"court": "Résilience", "long": "Résilience"},
            "AVC_MEN_09": {"court": "Persévérance", "long": "Continuer après occasions manquées"},
            "AVC_MEN_10": {"court": "Concentration", "long": "Rester concentré malgré peu de ballons"},
            "AVC_MEN_11": {"court": "Leadership", "long": "Leadership offensif"},
            "AVC_MEN_12": {"court": "Communication", "long": "Communication avec les créateurs"},
            "AVC_MEN_13": {"court": "Exigence", "long": "Exigence dans la surface"},
            "AVC_MEN_14": {"court": "Compétiteur", "long": "Mentalité de compétiteur"},
            "AVC_MEN_15": {"court": "Envie de marquer", "long": "Volonté de marquer"},
            "AVC_MEN_16": {"court": "Goût du duel", "long": "Goût du duel"},
            "AVC_MEN_17": {"court": "Impact décisif", "long": "Impact décisif"}
        },

        "Introduction": {
            "AVC_INTRO_01": "le 9 moderne est un « finisseur intelligent et structurant ». Il peut être :"
        },

        "Atouts":{
            "AVC_ATT_01": {"court": "9 complet mobile", "long": "Un 9 complet mobile (ex : Karim Benzema)"},
            "AVC_ATT_02": {"court": "9 de surface", "long": "Un 9 de surface dominant (ex : Erling Haaland)"},
            "AVC_ATT_03": {"court": "9 hybride", "long": "Un 9 hybride associatif (ex : Harry Kane)"}
        },

        "Citation":{
    "AVC_CIT_01": "La vraie rupture au très haut niveau ne se fait plus uniquement sur la finition. Elle se fait sur la capacité à influencer le jeu collectif en plus de marquer."
        }
    }
}
    # endregion