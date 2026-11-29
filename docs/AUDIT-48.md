# Audit narratif et scientifique des 48 planches

Revue du storyboard canonique `05_storyboard/planches.json`, de ses vues de lecture et des valeurs de `03_referentiel_scientifique/exemples.json`. Les constats portent sur les textes et les calques prévus. Pour les pages hors pilote, la mise en scène, la lisibilité et l’accord des illustrations avec chaque case restent à vérifier sur les planches assemblées.

## Points à traiter avant composition

- Faire défiler une même question depuis le lycée jusqu’au retour de la réponse. La chaîne canonique commence en P01, sert d’exemple de tokenisation en P10, revient en P37 et reçoit sa réponse de démonstration en P40. P20 se déroule pendant l’exploration du mécanisme, après l’affichage initial P01 et avant la reconstitution P37.
- Matérialiser la miniaturisation sur la P02 et le changement de temporalité P03. La visite P28 de l’atelier GRADIENT explique un ajustement passé et P36 fixe le retour à l’inférence. Assurer cette lecture avant la P37 par un repère graphique ou un court dialogue.
- Relier au référentiel les données locales P07 (phrase et cible), P17–P19 (phrase et positions), P21 (séquence et exemples de liens), P31 (deux pertes illustratives), et P34 (valeurs dérivées). Le programme de vérification couvre actuellement les exemples centraux et la structure. La composition, les simulations et les corrigés doivent lire les valeurs communes ou leurs dérivations.
- Les scènes P08, P29–P30 et P38–P39 montrent trois objets différents. P08 compte quatre continuations fictives du préfixe NSI : trois Python et une Java. P29 montre une distribution fictive pour un exemple d’entraînement dont la cible est « ␠Python ». En P30, comparer cette perte avec un scénario où la probabilité **de la cible** serait 0,75. P38–P40 montrent la génération complète du premier token à la sélection du token de fin, par fréquences sur cinq réponses fictives.
- L’album présente des mécanismes de LLM comme enrichissement SNT. Le chapitre sur les tokens s’ancre dans les données structurées. La séquence P44–46 se prête au Web, à la recherche d’information et aux réseaux sociaux si l’on rend explicites ces situations. Cartographie, photographie numérique, informatique embarquée et contexte client-serveur demandent encore des situations ou activités explicites, à distinguer des métaphores de l’album. [Programme et ressources SNT](https://eduscol.education.gouv.fr/5841/programmes-et-ressources-en-sciences-numeriques-et-technologie-voie-gt)

## Vérification par page

| Page | Résultat de la revue et action de composition |
| --- | --- |
| 01 | Poser et afficher la question/réponse canonique. La question contextualise NSI sans faire de Python une obligation réglementaire absolue. |
| 02 | Interface, application et modèle différenciés. Montrer le portail et la miniaturisation annoncée au synopsis. Introduire visuellement la notion de token avant sa définition P09. |
| 03 | Rendre lisible le passage au passé. En génération ordinaire, les paramètres du modèle restent fixes. Une formulation directe évite le doute sur l’apprentissage pendant chaque conversation. |
| 04 | Les deux hypothèses animent l’enquête. Rappeler ce qu’elles deviennent lors de la réponse P40. |
| 05 | Corpus bien présenté comme ensemble de données sélectionnées. Les sources varient selon les modèles. |
| 06 | Risques, droits et vie privée. L’adresse représentée doit être fictive et sans donnée personnelle lisible. |
| 07 | La cible d’entraînement est le token suivant observé. Représenter le passage par une segmentation de démonstration et éviter d’identifier automatiquement « ␠Python » à un token réel. |
| 08 | 3 occurrences sur 4 donnent 75 %. Calque dérivable du corpus canonique. Séparer cette fréquence des probabilités produites par le modèle. |
| 09 | TOKEN personnifie le tokeniseur. Un token peut être un mot, un fragment, une ponctuation ou contenir de l’espace. |
| 10 | Les 21 tokens GPT-2 mesurés reconstruisent exactement la chaîne. Le signe ␠ indique l’espace. Le corpus de P09 reste fictif. |
| 11 | Les identifiants GPT-2 mesurés sont stables ; le tiret apparaît deux fois. Leur ordre numérique n’exprime pas le sens. |
| 12 | Les 21 identifiants GPT-2 décodent la question initiale à l’identique. |
| 13 | Expliquer le passage de l’identifiant au vecteur initial. Le mot « embedding » peut être introduit ici avec une définition brève pour préparer P15. |
| 14 | Points conformes au JSON. Axes à échelle commune, espace de représentation fictif. Le parallèle avec une carte géographique requiert une activité explicite pour valoir ancrage SNT. |
| 15 | Même identifiant dans l’exemple, même embedding lexical initial. Les représentations contextualisées changent. Préciser que le « contexte disponible » en causal s’arrête à la position courante. Les deux préfixes retenus sont « En NSI, » et « En seconde, » : la virgule a des contextes antérieurs différents. |
| 16 | Écart horizontal En / ␠NS égal à 1 ; la virgule est plus éloignée sur la grille fictive. Conserver une échelle commune sur la grille. |
| 17 | Permuter les deux fragments GPT-2 déjà tokenisés, sans retokeniser la chaîne permutée. |
| 18 | Les 21 places du train sont numérotées de 0 à 20, distinctement des identifiants. |
| 19 | Dans le train, seules les places changent. Limiter la stabilité des identifiants au jeu et tenir compte des espaces liés aux tokens si le calque affiche le texte. |
| 20 | Le récapitulatif s’arrête à la préparation des représentations et prépare l’arrivée d’ATTENTION. La phrase « jus­que-là » doit désigner le parcours à l’intérieur du modèle. |
| 21 | Causalité correcte dans le dialogue. Montrer les flèches comme exemples, et les orienter en requête → source consultée. Une position peut aussi se consulter. L’exemple de liens provient des 21 positions ; P24 est un extrait de quatre positions. |
| 22 | Deux tokens GPT-2, embeddings fictifs, positions, Q/K/V et scores calculés par attention_liee.py. |
| 23 | Poids calculés par softmax, combinaison vectorielle des V du même exemple. |
| 24 | Masque inférieur triangulaire 4×4, inclusion de la diagonale. Lignes requêtes et colonnes clés. Distinguer 1 autorisé et 0 masqué de poids d’attention effectifs. |
| 25 | Le décodeur causal étudié comprend attention et réseau de neurones par position. Le cadrage doit conserver les étapes et leurs sens. |
| 26 | Bloc réel expliqué ; la mini-chaîne illustre uniquement attention et résidu. |
| 27 | Projection du même résidu sur deux candidats et softmax ; sortie jouet pour En NS, pas une réponse GPT-2. |
| 28 | Transition vers l’atelier d’entraînement. Ancrer le changement de temporalité et distinguer ses portes de celles du décodeur. |
| 29 | Cible réelle I après les deux premiers tokens ; poids de sortie initial alternatif −0,5. |
| 30 | Perte −ln(p(I)) calculée avant et après la première mise à jour. |
| 31 | (1 + 3) / 2 = 2. Ces valeurs sont un exemple indépendant et demandent une entrée canonique ou une dérivation documentée. |
| 32 | Évaluation indépendante des mises à jour. Rendre explicite que l’évaluation séparée mesure la généralisation, tandis qu’une mesure d’entraînement renseigne sur l’ajustement. |
| 33 | Un poids de sortie variable ; toutes les autres transformations sont figées. |
| 34 | Gradient analytique calculé, contrôlé par différences finies. |
| 35 | Cinq mises à jour par descente de gradient (pas 0,1), pertes et probabilités dérivées du code. |
| 36 | Un poids entraîné dans le jouet ; rétropropagation et optimiseur dans un Transformer réel. La génération P38 est une autre simulation. |
| 37 | Question identique à P01/P10. Représenter le contexte transmis et le retour à l’inférence. La projection finale prépare la P38. |
| 38 | Réponse vide. Premier choix à partir du corpus conditionnel fictif ; fréquences calculées par code. |
| 39 | Séquence complète, un token à la fois, et distribution au choix Python/Java. Point distinct du token de fin. |
| 40 | Décodage du texte généré, arrêt explicite par token de fin. Les hypothèses P04 sont refermées. |
| 41 | Distinguer modèle de base et adaptation supervisée. L’adaptation n’implique pas une consigne toujours suivie. |
| 42 | Exemples de consignes/réponses et mise à jour de paramètres. Garder la même fiche d’un plan à l’autre pour lier la cause et l’effet. |
| 43 | Les préférences fournissent un signal. Montrer que la plausibilité ou la préférence sur un exemple ne garantit pas la vérité. |
| 44 | Prévoir une distinction visuelle entre historique transmis par l’application, recherche outillée et paramètres du modèle. |
| 45 | « Zorblang » et sa citation sont fictifs. Éviter toute imitation de marque institutionnelle et expliciter la mise en situation avant lecture isolée. |
| 46 | Vérifier le site, l’auteur, la date et la source. L’enquête gagne à montrer la confrontation concrète de la citation fictive avec une source primaire. |
| 47 | La boucle ajoute un token et réutilise le nouveau contexte. Les cartes compressent projection et softmax dans le passage blocs → probabilités. |
| 48 | Revenir au lieu et aux personnages P01. Les trois acquis sont cohérents avec le voyage et ouvrent le tome suivant. |

Contrôle exécuté depuis le dépôt avec `python 08_audit/test_contract.py`. Dix tests réussissent. Répéter ce contrôle après toute correction du référentiel et vérifier manuellement les données visibles dans les rendus.

Les corrections textuelles prioritaires ont été intégrées dans le storyboard et les vues de chapitre. Les vérifications de mise en scène sur pages non assemblées restent au tableau.
