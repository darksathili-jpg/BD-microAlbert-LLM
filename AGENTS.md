# Contrat de production V2
Livrer des bandes dessinées originales, lisibles et scientifiquement exactes, pas des rapports à la place des planches. Codex est responsable de l'intégration et des décisions techniques. Préserver les références originales et les ressources du pilote (empreintes dans assets/manifest.json). Les anciennes instructions dans heritage-v1 ne gouvernent plus la production.
- Lire docs/GOAL.md, docs/BENCHMARK.md, docs/PROGRAMMES.md et docs/SCIENCE.md. Détecter les outils réels ; ne pas prétendre utiliser un sous-agent, un outil image ou Goals sans preuve. Vérifier les coûts et permissions avant toute action payante ou publication.
- Utiliser les skills à la demande, préférer trois rôles parallèles indépendants si disponibles : science/pédagogie, art/production, recette critique. Un seul intégrateur écrit les fichiers finaux. Sinon travailler séquentiellement avec contrôle distinct.
- Partir des quatre planches lettrées annoncées si accessibles. Tester A/B/C sur une page commune et choisir à partir de rendus réellement inspectés ; ne pas systématiser une méthode inefficace. Ne pas régénérer les ressources valides.
- Générer les données scientifiques par code ; distinguer jouet, modèle entraîné et données illustratives. Ne jamais utiliser les sorties d'un modèle GPT-2 comme preuve du fonctionnement interne d'un service propriétaire actuel.
- Chaque page doit avoir texte éditable (source de vérité), données liées, PNG rendu, transcript, preuve visuelle. Une page aplatie peut être candidate au benchmark mais la production doit permettre une correction locale sans dégrader le résultat.
- Au plus deux corrections ciblées par défaut détecté, puis changer de méthode ou consigner le blocage. Ne pas déclencher de dépenses supplémentaires sans autorisation. Aucune validation intermédiaire technique : un seul arbitrage humain sur le chapitre pilote, puis recette de chaque tome avant publication.
- Git : main, commits atomiques, pas de push forcé, pas de secrets, pas de PDF commercial, pas de données personnelles d'élèves. Ne publier que les artefacts validés. Ne pas ajouter de branches permanentes. CI légère ; aucun appel IA facturé en CI.
- Le rapport final distingue tests locaux, contrôles humains, essais non réalisés et publication réelle. Aucun score automatique ne remplace une lecture visuelle.

Dépôt officiel : darksathili-jpg/BD-microAlbert-LLM, branche main.

## Protocole GPT-2 du chapitre pilote

Mesurer la question entière avec `science/tokenisation_gpt2.py`. Les octets, les positions et les identifiants viennent de `tokenisation_gpt2` dans `03_referentiel_scientifique/exemples.json`. Le corpus de P09 est fictif. Les fusions de P10 et la séquence P10–P12 sont mesurées. Dériver les exemples suivants avec `science/synchroniser_suite.py`. Exécuter la trace, les tests de mutation, la comparaison avec tiktoken et la vérification des exports. La production des autres planches attend l’accord sur le pilote.

## Arrêt de production — prioritaire
Le propriétaire a arrêté la génération pour préserver ses crédits. Tant que `production/status.json` indique `production_paused: true`, aucune génération/édition d’image par IA, aucun lancement ou reprise automatique du Goal de production. Ne modifier ni ce verrou ni les données de contrôle pour le contourner. Seul un accord explicite ultérieur du propriétaire permet de lever ce verrou. Les réparations de sources et le contrôle local sans IA sont permis. P07/P08 doivent suivre le corpus NSI canonique, sans exemples animaliers. Avant toute reprise, exécuter les tests de sources et vérifier les 48 pages. Réutiliser les illustrations existantes ; corriger les inscriptions incorporées avec retouche locale déterministe et calques éditables si possible. Ne jamais déclarer une image valide sur seule preuve textuelle.

Le chapitre 10 doit désormais utiliser `science/generation_complete.py` : réponse initiale vide, sélection un token à la fois, token de fin distinct du point. Les données sont calculées sur un corpus fictif de réponses ; aucun résultat ne doit être présenté comme une mesure de GPT-2. La suspension de production reste en vigueur.

Pour P22–P27, les calques sont dérivés de `science/attention_liee.py`. Ne pas inventer de valeurs ni assimiler cette mini-chaîne non entraînée à GPT-2. Les données P38–P40 sont une autre simulation. Les deux doivent être clairement distinguées. La production demeure suspendue.

P29–P36 : utiliser les calques de `science/entrainement_lie.py`, exécutables avec `python -m science.entrainement_lie`. Le poids initial alternatif n’est pas celui de la démonstration P27. Ne pas assimiler la descente de gradient du jouet à l’apprentissage de la simulation par fréquences P38. Aucun appel à ImageGen n’est autorisé pendant la suspension.

P41–P48 : utiliser `science/post_entrainement.py` pour les exemples SFT et la paire de préférences ; distinguer masque de perte, masque causal, contexte et mise à jour des paramètres. Aucun entraînement de modèle propriétaire revendiqué. La source ministérielle vérifiée figure dans le JSON. La production reste suspendue jusqu'à accord explicite après recette globale.

Recette globale : `python 08_audit/recette_globale.py` vérifie la cohérence des sources et inventorie les exports ; `production/REPRISE.md` définit les conditions de reprise sobre. Aucun passage de la CI ne lève automatiquement `production_paused`.
