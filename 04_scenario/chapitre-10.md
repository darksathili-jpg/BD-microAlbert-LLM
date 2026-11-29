# Chapitre 10 — La bataille du prochain token

## Page 37 — La question revient
Objectif : Suivre la question initiale. Décor : Console de départ réactivée.

- **P37C1 — Lina :** En NSI, quel langage de programmation utilise-t-on principalement ?
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console de départ réactivée. Lina : présente la situation.

- **P37C2 — TOKEN :** Je code le contexte fourni, y compris les éventuelles instructions de l'application.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Console de départ réactivée. TOKEN : réagit ou montre le mécanisme décrit.

- **P37C3 — VECTOR :** Les identifiants deviennent des représentations numériques.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Console de départ réactivée. VECTOR : met en évidence le résultat décrit.

- **P37C4 — MicroAlbert :** Après les blocs, on lit les scores de la dernière position pour choisir le premier token de la réponse.
  - Plan moyen : conclusion et transition vers la suite. Console de départ réactivée. MicroAlbert : conclut ou amorce la scène suivante.

## Page 38 — Le choix
Objectif : Lire une distribution. Décor : Table de probabilités.

- **P38C1 — Max :** La réponse est encore vide ! Nous allons simuler ses choix à partir de cinq réponses fictives.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Table de probabilités. Max : présente la situation.

- **P38C2 — MicroAlbert :** Dans ce jeu de fréquences, quatre réponses sur cinq commencent par le token « En ».
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Table de probabilités. MicroAlbert : réagit ou montre le mécanisme décrit.

- **P38C3 — Lina :** Avec le choix glouton, on retient le token le plus probable : « En ».
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Table de probabilités. Lina : met en évidence le résultat décrit.
  - Calque : Calculer la première distribution de generation_complete.replay : réponse vide, effectifs, probabilités, sélection et identifiant GPT-2.

- **P38C4 — Max :** Un tirage pondéré pourrait choisir un autre début. Ce jeu n’est pas un Transformer.
  - Plan moyen : conclusion et transition vers la suite. Table de probabilités. Max : conclut ou amorce la scène suivante.

## Page 39 — Une boucle de plus
Objectif : Décrire la génération autorégressive. Décor : Anneau de cartes.

- **P39C1 — TOKEN :** On ajoute « En » au contexte. La réponse n’a encore qu’un token.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Anneau de cartes. TOKEN : présente la situation.

- **P39C2 — MicroAlbert :** À chaque tour, on recalcule une distribution puis on ajoute un seul token.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Anneau de cartes. MicroAlbert : réagit ou montre le mécanisme décrit.

- **P39C3 — Lina :** Voici toutes les cartes produites, y compris le choix entre Python et Java.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Anneau de cartes. Lina : met en évidence le résultat décrit.
  - Calque : Dériver la séquence complète de tokens sélectionnés par generation_complete.replay. Afficher les candidats Python et Java et leurs fréquences à ce préfixe ; ne pas présenter les fréquences comme celles de GPT-2.

- **P39C4 — Max :** Même après le point, on effectue une nouvelle sélection. Notre jeu choisit alors le token de fin.
  - Plan moyen : conclusion et transition vers la suite. Anneau de cartes. Max : conclut ou amorce la scène suivante.

## Page 40 — La réponse complète
Objectif : Restituer la chaîne de traitement. Décor : Retour à l'écran de chat.

- **P40C1 — Lina :** La réponse affichée est « En NSI, on utilise principalement le langage Python. »
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Retour à l'écran de chat. Lina : présente la situation.

- **P40C2 — Max :** La réponse est partie de zéro token. Elle s’est construite un token après l’autre.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Retour à l'écran de chat. Max : réagit ou montre le mécanisme décrit.

- **P40C3 — MicroAlbert :** Le token de fin arrête notre simulation ; les systèmes réels peuvent aussi limiter la longueur.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Retour à l'écran de chat. MicroAlbert : met en évidence le résultat décrit.
  - Calque : Dériver la dernière étape de generation_complete.replay : préfixe complet, token de fin et absence d’ajout au texte affiché.

- **P40C4 — Lina :** Je peux enfin raconter le voyage de ma question !
  - Plan moyen : conclusion et transition vers la suite. Retour à l'écran de chat. Lina : conclut ou amorce la scène suivante.

