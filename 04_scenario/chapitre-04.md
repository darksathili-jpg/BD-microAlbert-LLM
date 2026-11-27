# Chapitre 04 — La galaxie des vecteurs

## Page 13 — La galaxie VECTOR
Objectif : Définir un embedding. Décor : Salle des coordonnées lumineuses.

- **P13C1 — VECTOR :** Notre carte « En » porte l’identifiant 12. Je prends son vecteur dans la table du modèle.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Salle des coordonnées lumineuses. VECTOR : présente la situation.

- **P13C2 — Max :** Notre dessin n’utilise que deux nombres par vecteur ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Salle des coordonnées lumineuses. Max : réagit ou montre le mécanisme décrit.

- **P13C3 — VECTOR :** Oui. Dans cette démonstration, la carte « En » a pour vecteur (1 ; 2). En pratique, on utilise souvent bien plus de nombres.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Salle des coordonnées lumineuses. VECTOR : met en évidence le résultat décrit.
  - Calque : Table d’embeddings fictifs. Utiliser question_vocab pour l’identifiant du token En et question_embeddings_2d pour son vecteur. La table ne montre qu’un extrait.

- **P13C4 — Lina :** Le vecteur de départ s’appelle un embedding. Il donne une liste de nombres au modèle.
  - Plan moyen : conclusion et transition vers la suite. Salle des coordonnées lumineuses. Lina : conclut ou amorce la scène suivante.

## Page 14 — Une carte approximative
Objectif : Interpréter des distances simples. Décor : Carte 2D au sol.

- **P14C1 — VECTOR :** Plaçons trois cartes de ta question : « En » en (1 ; 2), « ␠NSI » en (2 ; 2) et « , » en (8 ; 1).
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Carte 2D au sol. VECTOR : présente la situation.

- **P14C2 — Lina :** Sur cette grille, « En » est près de « ␠NSI ». C’est comme lire les coordonnées d’un point sur une carte.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Carte 2D au sol. Lina : réagit ou montre le mécanisme décrit.

- **P14C3 — Max :** Les coordonnées sont inventées ici. Dans un modèle, une proximité peut refléter des régularités apprises.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Carte 2D au sol. Max : met en évidence le résultat décrit.
  - Calque : Carte fictive à échelle uniforme des vecteurs de question_embeddings_2d. Afficher les tokens exacts, remplacer les espaces initiaux par ␠ et ajouter la légende.

- **P14C4 — MicroAlbert :** Les axes d’un embedding représentent des dimensions numériques. Ici, ils ne désignent ni latitude ni longitude.
  - Plan moyen : conclusion et transition vers la suite. Carte 2D au sol. MicroAlbert : conclut ou amorce la scène suivante.

## Page 15 — Un même token, deux contextes
Objectif : Distinguer embedding initial et contexte. Décor : Deux bandes de cartes, préfixes distincts et même token virgule.

- **P15C1 — Lina :** Pour la même virgule, prenons deux débuts : « En NSI, » et « En seconde, ».
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux bandes de cartes, préfixes distincts et même token virgule. Lina : présente la situation.

- **P15C2 — VECTOR :** Si notre tokeniseur donne le même identifiant à la virgule, son embedding de départ est le même.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux bandes de cartes, préfixes distincts et même token virgule. VECTOR : réagit ou montre le mécanisme décrit.

- **P15C3 — MicroAlbert :** À la position de la virgule, les couches peuvent utiliser les tokens précédents. Ils diffèrent dans les deux exemples.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux bandes de cartes, préfixes distincts et même token virgule. MicroAlbert : met en évidence le résultat décrit.
  - Calque : Comparer les préfixes « En NSI, » et « En seconde, ». Montrer la même carte virgule et son identifiant canonique sur les deux rails. Mettre en évidence les tokens qui précèdent la virgule, sans en faire des sorties calculées.

- **P15C4 — Max :** Donc le même token peut finir avec des représentations différentes selon ce qui précède.
  - Plan moyen : conclusion et transition vers la suite. Deux bandes de cartes, préfixes distincts et même token virgule. Max : conclut ou amorce la scène suivante.

## Page 16 — Le défi des coordonnées
Objectif : Comparer des représentations. Décor : Grille, carnet.

- **P16C1 — VECTOR :** Quel écart horizontal sépare « En » et « ␠NSI » sur notre carte ?
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Grille, carnet. VECTOR : présente la situation.

- **P16C2 — Max :** Une unité.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Grille, carnet. Max : réagit ou montre le mécanisme décrit.

- **P16C3 — Lina :** Et la virgule est plus loin de « En » sur notre carte.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Grille, carnet. Lina : met en évidence le résultat décrit.
  - Calque : Réutiliser la carte question_embeddings_2d. Calculer l’écart horizontal entre En et ␠NSI en soustrayant les abscisses.

- **P16C4 — MicroAlbert :** Ces distances comparent nos vecteurs fictifs. Les coordonnées d’un vrai modèle sont apprises.
  - Plan moyen : conclusion et transition vers la suite. Grille, carnet. MicroAlbert : conclut ou amorce la scène suivante.
