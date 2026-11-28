# Chapitre 04 — La galaxie des vecteurs

## Page 13 — La galaxie VECTOR
Objectif : Définir un embedding. Décor : Salle des coordonnées lumineuses.

- **P13C1 — VECTOR :** Notre carte « En » porte l’identifiant GPT-2 4834. Dans un modèle, cet identifiant permet de trouver son vecteur.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Salle des coordonnées lumineuses. VECTOR : présente la situation.

- **P13C2 — Max :** Notre dessin n’utilise que deux nombres par vecteur ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Salle des coordonnées lumineuses. Max : réagit ou montre le mécanisme décrit.

- **P13C3 — VECTOR :** On dessine ici un vecteur fictif pour « En » : (1 ; 2). En pratique, les vecteurs ont souvent bien plus de composantes.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Salle des coordonnées lumineuses. VECTOR : met en évidence le résultat décrit.
  - Calque : Extrait d’une table fictive. Identifiant du token tiré de tokenisation_gpt2.tokens et coordonnées de question_embeddings_2d. Préciser que les coordonnées ne sont pas des poids de GPT-2.

- **P13C4 — Lina :** Le vecteur de départ s’appelle un embedding. Il donne une liste de nombres au modèle.
  - Plan moyen : conclusion et transition vers la suite. Salle des coordonnées lumineuses. Lina : conclut ou amorce la scène suivante.

## Page 14 — Une carte approximative
Objectif : Interpréter des distances simples. Décor : Carte 2D au sol.

- **P14C1 — VECTOR :** Plaçons trois tokens de la question : « En » en (1 ; 2), « ␠NS » en (2 ; 2), « , » en (8 ; 1).
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Carte 2D au sol. VECTOR : présente la situation.

- **P14C2 — Lina :** Sur cette grille, « En » est près de « ␠NS ». C’est comme lire les coordonnées d’un point sur une carte.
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

- **P15C2 — VECTOR :** Dans notre exemple, la virgule porte l’identifiant GPT-2 11 dans les deux débuts. Le vecteur de départ est le même.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux bandes de cartes, préfixes distincts et même token virgule. VECTOR : réagit ou montre le mécanisme décrit.

- **P15C3 — MicroAlbert :** À la position de la virgule, les couches peuvent utiliser les tokens précédents. Ils diffèrent dans les deux exemples.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux bandes de cartes, préfixes distincts et même token virgule. MicroAlbert : met en évidence le résultat décrit.
  - Calque : Comparer les préfixes « En NSI, » et « En seconde, ». Marquer le même identifiant GPT-2 pour la virgule (lu dans tokenisation_gpt2.tokens). Mettre en évidence les contextes antérieurs différents. Aucun vecteur contextualisé calculé.

- **P15C4 — Max :** Donc le même token peut finir avec des représentations différentes selon ce qui précède.
  - Plan moyen : conclusion et transition vers la suite. Deux bandes de cartes, préfixes distincts et même token virgule. Max : conclut ou amorce la scène suivante.

## Page 16 — Le défi des coordonnées
Objectif : Comparer des représentations. Décor : Grille, carnet.

- **P16C1 — VECTOR :** Quel écart horizontal sépare « En » et « ␠NS » sur notre carte ?
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Grille, carnet. VECTOR : présente la situation.

- **P16C2 — Max :** Une unité.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Grille, carnet. Max : réagit ou montre le mécanisme décrit.

- **P16C3 — Lina :** Et la virgule est plus loin de « En » sur notre carte.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Grille, carnet. Lina : met en évidence le résultat décrit.
  - Calque : Réutiliser la carte question_embeddings_2d. Calculer l’écart horizontal entre « En » et « ␠NS » en soustrayant les abscisses.

- **P16C4 — MicroAlbert :** Ces distances comparent nos vecteurs fictifs. Les coordonnées d’un vrai modèle sont apprises.
  - Plan moyen : conclusion et transition vers la suite. Grille, carnet. MicroAlbert : conclut ou amorce la scène suivante.
