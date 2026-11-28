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
