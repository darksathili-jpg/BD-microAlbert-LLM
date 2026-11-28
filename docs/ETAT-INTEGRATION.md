# Intégration · 27 novembre 2026

Cette intégration reprend les sources V1, les quatre originaux vérifiés, les études graphiques et le pilote lettré récupéré du même espace de travail. Le nouveau lecteur est construit depuis les données canoniques du pilote. Le référentiel des trois tomes et la livraison du SNT au complet font partie de l’objectif permanent.

Les trois ZIP fractionnés ont été contrôlés et intégrés. Les tests V2 vérifient les empreintes du manifeste et les ressources héritées. L’archive de référence historique est dans `heritage-v1` et les acquis éditables restent dans les répertoires de production. Le PDF commercial est conservé hors du dépôt.

## Recette du lecteur

Chrome du Cloud a affiché la planche 10 à 2 835 px de large et le lecteur a répondu aux boutons, à la flèche droite du clavier, au zoom à 150 %, aux modes sombre et vidéoprojecteur et à l’ouverture de la transcription de 16 dialogues. L’atelier a affiché les 10 tokens, reconstruit la question caractère par caractère et décodé « le chien » à partir de 1, 2, 4. La demande de plein écran natif a été rejetée par Chrome du Cloud. Le mode de repli ouvre la planche sur toute la fenêtre et sa fermeture avec Échap restitue le focus.

## Déploiement

Le workflow GitHub a réussi les tests contractuels et la construction lors du push initial. L’étape `configure-pages` a échoué car Pages n’est pas activé. L’API de création du site a refusé le jeton d’intégration avec HTTP 403. L’URL publique a répondu 404. Le lecteur pilote reste consultable dans l’aperçu Cloud.

La version GPT-2 affiche la séquence mesurée de 21 tokens et sa reconstruction. P09C3 a été redessinée pour montrer une presse de fusion. La trace, les mutations et la comparaison directe avec tiktoken sont vérifiées dans le workflow.
