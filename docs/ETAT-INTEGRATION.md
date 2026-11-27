# Intégration · 27 novembre 2026

Cette intégration reprend les sources V1, les quatre originaux vérifiés, les études graphiques et le pilote lettré récupéré du même espace de travail. Le nouveau lecteur est construit depuis les données canoniques du pilote. Le référentiel des trois tomes et la livraison du SNT au complet font partie de l’objectif permanent.

Le transfert de l’archive V2 a échoué à la limite de 32 Mio. Les fichiers propres à cette archive, notamment ses documents et ses quatre Skills, n’ont pas pu être lus ni rapprochés des acquis récupérés. Ce contenu reste à intégrer à partir d’une copie accessible.

## Recette du lecteur

Chrome du Cloud a affiché la planche 10 à 2 835 px de large et le lecteur a répondu aux boutons, à la flèche droite du clavier, au zoom à 150 %, aux modes sombre et vidéoprojecteur et à l’ouverture de la transcription de 16 dialogues. L’atelier a affiché les 10 tokens, reconstruit la question caractère par caractère et décodé « le chien » à partir de 1, 2, 4. La demande de plein écran natif a été rejetée par Chrome du Cloud. Le mode de repli ouvre la planche sur toute la fenêtre et sa fermeture avec Échap restitue le focus.

## Déploiement

Le workflow GitHub a réussi les tests contractuels et la construction lors du push initial. L’étape `configure-pages` a échoué car Pages n’est pas activé. L’API de création du site a refusé le jeton d’intégration avec HTTP 403. L’URL publique a répondu 404. Le lecteur pilote reste consultable dans l’aperçu Cloud.
