# Audit narratif et scientifique des 48 planches

Revue du storyboard canonique `05_storyboard/planches.json`, de ses vues de lecture et des valeurs de `03_referentiel_scientifique/exemples.json`. Les constats portent sur les textes et les calques prévus. Pour les pages hors pilote, la mise en scène, la lisibilité et l’accord des illustrations avec chaque case restent à vérifier sur les planches assemblées.

## Points à traiter avant composition

- Faire défiler une même question depuis le lycée jusqu’au retour de la réponse. La chaîne canonique commence en P01, sert d’exemple de tokenisation en P10, revient en P37 et reçoit sa réponse de démonstration en P40. P20 se déroule pendant l’exploration du mécanisme, après l’affichage initial P01 et avant la reconstitution P37.
- Matérialiser la miniaturisation sur la P02 et le changement de temporalité P03. La visite P28 de l’atelier GRADIENT explique un ajustement passé et P36 fixe le retour à l’inférence. Assurer cette lecture avant la P37 par un repère graphique ou un court dialogue.
- Relier au référentiel les données locales P07 (phrase et cible), P17–P19 (phrase et positions), P21 (séquence et exemples de liens), P31 (deux pertes illustratives), et P34 (valeurs dérivées). Le programme de vérification couvre actuellement les exemples centraux et la structure. La composition, les simulations et les corrigés doivent lire les valeurs communes ou leurs dérivations.
- Les scènes P08, P29–P30 et P38–P39 montrent trois objets différents. P08 compte quatre continuations fictives du préfixe NSI : trois Python et une Java. P29 montre une distribution fictive pour un exemple d’entraînement dont la cible est « ␠Python ». En P30, comparer cette perte avec un scénario où la probabilité **de la cible** serait 0,75. P38 et P39 sont deux itérations fictives de génération à partir de préfixes distincts.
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
| 15 | Même identifiant dans l’exemple, même embedding lexical initial. Les représentations contextualisées changent. Préciser que le « contexte disponible » en causal s’arrête à la position courante. Les deux fragments commençant par « banque » ne diffèrent à cette position que si leur contexte antérieur diffère. Donner des préfixes distincts, par exemple « Dans la banque de données » et « Près de la banque qui prête ». |
| 16 | Écart horizontal En / ␠NS égal à 1 ; la virgule est plus éloignée sur la grille fictive. Conserver une échelle commune sur la grille. |
| 17 | Les phrases permutent deux mots. Le train représente un découpage pédagogique, déjà distingué de tout tokeniseur précis. |
| 18 | Les places du train sont numérotées de 0 à 4, distinctement des identifiants. Garder les cinq places et le même référentiel visuel jusqu’à P19. |
| 19 | Dans le train, seules les places changent. Limiter la stabilité des identifiants au jeu et tenir compte des espaces liés aux tokens si le calque affiche le texte. |
| 20 | Le récapitulatif s’arrête à la préparation des représentations et prépare l’arrivée d’ATTENTION. La phrase « jus­que-là » doit désigner le parcours à l’intérieur du modèle. |
| 21 | Causalité correcte dans le dialogue. Montrer les flèches comme exemples, et les orienter en requête → source consultée. Une position peut aussi se consulter. Marquer l’exemple de cinq positions comme distinct de celui de P24. |
| 22 | Q/K calculent des scores, V fournit les valeurs combinées. Si le schéma détaille la transformation, placer le masque avant la normalisation. |
| 23 | 0,25 + 0,75 = 1. La somme 0,25 × 2 + 0,75 × 6 donne 5. Calque et corrigé dérivables des mêmes données. |
| 24 | Masque inférieur triangulaire 4×4, inclusion de la diagonale. Lignes requêtes et colonnes clés. Distinguer 1 autorisé et 0 masqué de poids d’attention effectifs. |
| 25 | Le décodeur causal étudié comprend attention et réseau de neurones par position. Le cadrage doit conserver les étapes et leurs sens. |
| 26 | Blocs successifs, normalisation et connexions résiduelles. La séparation des paramètres décrit cette architecture usuelle, avec possibilité de partage dans d’autres architectures. |
| 27 | Scores négatifs possibles. La softmax appliquée à des scores finis donne des probabilités strictement positives en arithmétique exacte. Un zéro peut venir du masque ou des limites numériques. |
| 28 | Transition vers l’atelier d’entraînement. Ancrer le changement de temporalité et distinguer ses portes de celles du décodeur. |
| 29 | La cible « ␠Python » provient du corpus. Le modèle fictif lui attribue une probabilité 0,25. La probabilité 0,75 se rapporte à « ␠Java » dans cette expérience. |
| 30 | −ln(0,25) ≈ 1,39 et −ln(0,75) ≈ 0,29. Le second nombre suppose un autre scénario où la cible reçoit 0,75. Le calcul logarithmique reste facultatif en SNT. |
| 31 | (1 + 3) / 2 = 2. Ces valeurs sont un exemple indépendant et demandent une entrée canonique ou une dérivation documentée. |
| 32 | Évaluation indépendante des mises à jour. Rendre explicite que l’évaluation séparée mesure la généralisation, tandis qu’une mesure d’entraînement renseigne sur l’ajustement. |
| 33 | Minimum (3, 0), L(8) = 25. Utiliser la formule et la cible canoniques. Séparer la parabole miniature des pertes de P30. |
| 34 | L(5) = 4 et L(4) = 1. Dériver les pertes et le signe de pente de la même fonction. |
| 35 | Deux itérations valides, 8 → 7 → 6,2 pour un pas de 0,1. Afficher les nombres dans des colonnes distinctes pour éviter l’ambiguïté avec la virgule décimale. |
| 36 | Rétropropagation, optimiseur et possibilité de mémorisation bien séparés. Les paramètres restent fixes pendant la génération montrée. |
| 37 | Question identique à P01/P10. Représenter le contexte transmis et le retour à l’inférence. La projection finale prépare la P38. |
| 38 | Les trois probabilités font 100 %. Le préfixe « On utilise principalement » est déjà généré dans l’expérience et le token choisi contient l’espace initial. |
| 39 | Ajouter exactement le token « ␠Python » pour retrouver le préfixe du second état. Les probabilités de « . » et « ␠et » font 100 %. La décision d’arrêt est distincte du point. |
| 40 | Le texte correspond à la concaténation du préfixe et des deux sélections. Refermer les deux hypothèses P04 en rappelant la production progressive. |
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
