# Chapitre 10 — La bataille du prochain token

## Page 37 — La question revient
Objectif : Suivre la question initiale. Décor : Console de départ réactivée.

- **P37C1 — Lina :** En NSI, quel langage de programmation utilise-t-on principalement ?
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console de départ réactivée. Lina : présente la situation.

- **P37C2 — TOKEN :** Je code le contexte fourni, y compris les éventuelles instructions de l'application.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Console de départ réactivée. TOKEN : réagit ou montre le mécanisme décrit.

- **P37C3 — VECTOR :** Les identifiants deviennent des représentations numériques.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Console de départ réactivée. VECTOR : met en évidence le résultat décrit.

- **P37C4 — MicroAlbert :** Après les blocs, une couche de sortie calcule les scores du prochain token.
  - Plan moyen : conclusion et transition vers la suite. Console de départ réactivée. MicroAlbert : conclut ou amorce la scène suivante.

## Page 38 — Le choix
Objectif : Lire une distribution. Décor : Table de probabilités.

- **P38C1 — Max :** Le début de réponse déjà généré est « En NSI, on utilise principalement le langage » !
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Table de probabilités. Max : présente la situation.

- **P38C2 — MicroAlbert :** Notre exemple fictif propose « Python » à 75 %, « Java » à 15 % et « C » à 10 %.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Table de probabilités. MicroAlbert : réagit ou montre le mécanisme décrit.

- **P38C3 — Lina :** Le choix glouton prend « ␠Python », le token le plus probable dans cet exemple.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Table de probabilités. Lina : met en évidence le résultat décrit.
  - Calque : Exemple pédagogique fictif. Préfixe déjà généré « En NSI, on utilise principalement le langage ». Tokens : ␠Python 75 %, ␠Java 15 %, ␠C 10 %. ␠ représente un espace.

- **P38C4 — Max :** Avec un tirage pondéré, un autre token pourrait sortir.
  - Plan moyen : conclusion et transition vers la suite. Table de probabilités. Max : conclut ou amorce la scène suivante.

## Page 39 — Une boucle de plus
Objectif : Décrire la génération autorégressive. Décor : Anneau de cartes.

- **P39C1 — TOKEN :** On ajoute le token « ␠Python » au contexte. Le symbole ␠ représente son espace initial.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Anneau de cartes. TOKEN : présente la situation.

- **P39C2 — MicroAlbert :** Le modèle calcule une nouvelle distribution pour le token suivant.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Anneau de cartes. MicroAlbert : réagit ou montre le mécanisme décrit.

- **P39C3 — Lina :** Notre exemple propose un point à 80 % et « et » à 20 %.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Anneau de cartes. Lina : met en évidence le résultat décrit.
  - Calque : Exemple pédagogique fictif. Tokens : . (80 %), ␠et (20 %). ␠ représente un espace. Le point ne signifie pas forcément arrêt.

- **P39C4 — Max :** On ajoute le point. Notre simulation s’arrête après deux choix.
  - Plan moyen : conclusion et transition vers la suite. Anneau de cartes. Max : conclut ou amorce la scène suivante.

## Page 40 — La réponse complète
Objectif : Restituer la chaîne de traitement. Décor : Retour à l'écran de chat.

- **P40C1 — Lina :** La réponse affichée est « En NSI, on utilise principalement le langage Python. »
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Retour à l'écran de chat. Lina : présente la situation.

- **P40C2 — Max :** Notre démonstration a choisi des tokens successifs pour compléter la réponse, comme Max l’avait proposé.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Retour à l'écran de chat. Max : réagit ou montre le mécanisme décrit.

- **P40C3 — MicroAlbert :** Les systèmes réels peuvent aussi limiter la longueur, émettre un token de fin ou utiliser des outils.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Retour à l'écran de chat. MicroAlbert : met en évidence le résultat décrit.

- **P40C4 — Lina :** Je peux enfin raconter le voyage de ma question !
  - Plan moyen : conclusion et transition vers la suite. Retour à l'écran de chat. Lina : conclut ou amorce la scène suivante.
