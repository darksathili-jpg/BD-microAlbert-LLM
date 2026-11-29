# Reprise sobre et contrôlée du tome SNT

État : production suspendue. Aucun Goal ni appel à un générateur d’images ne doit être relancé sans autorisation explicite du propriétaire. Les validations des révisions scientifiques ne lèvent pas ce verrou.

## Avant reprise
- Exécuter la CI et python 08_audit/recette_globale.py ; exiger zéro erreur de sources.
- Examiner les huit planches déjà exportées ; vérifier les pixels et la correspondance PDF/SVG avec les outils existants.
- Rechercher P05–P08 et les éventuelles autres ressources dans les espaces de travail précédents. Les réutiliser seulement après inspection et comparaison avec la source canonique ; ne pas prétendre qu’elles sont présentes dans GitHub.
- Les images P08 et P38 proposées dans la conversation constituent des références de composition, pas des exports éditables validés ; P08 doit définir ␠ comme espace et P38 doit représenter clairement la question dans le contexte. Aucun texte raster non conforme ne peut être caché sous un simple rapport de réussite.

## Après autorisation de reprise
1. Priorité P07–P08 : réutiliser les illustrations existantes, ôter les anciens mots sur les cartes et intégrer les nouveaux calques. Si aucune source utilisable n’est disponible, le signaler avant toute dépense.
2. Limiter le premier lot à deux pages ; vérifier SVG, transcription, PDF, PNG à taille réelle et miniatures. Mesurer nombre d’appels image et temps réellement utilisés. Ne pas déclarer une dépense nulle si elle n’est pas mesurable.
3. Si le premier lot est accepté artistiquement et pédagogiquement, traiter les chapitres suivants par lots de quatre pages, dans la limite de crédits explicitement autorisée. Arrêt en cas de défaut critique, dépassement du plafond ou ressource manquante. Pas de feu vert technique à chaque étape, pas d’infrastructure nouvelle.
4. Préserver P01–P04 et P09–P12 tant qu’aucun défaut avéré ne justifie une correction. Ne pas générer des couvertures ou illustrations alternatives inutiles.
5. Publication finale GitHub Pages après vérification du volume complet et activation administrative. Le lecteur actuel peut rester limité au pilote ; ne jamais annoncer l’album complet sur sa seule existence.

La réussite de la CI ne dispense pas d’un contrôle visuel indépendant. Les liens numériques entre expériences sont explicités dans docs/SCIENCE.md : le jouet d’attention/entraînement, le générateur par fréquences et le mini-calcul SFT ne sont pas un même Transformer entraîné.
