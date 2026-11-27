# Chapitre 04 — La galaxie des vecteurs

## Page 13 — La galaxie VECTOR
Objectif : Définir un embedding. Décor : Salle des coordonnées lumineuses.

- **P13C1 — VECTOR :** Un identifiant me permet de récupérer une liste de nombres dans une table apprise.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Salle des coordonnées lumineuses. VECTOR : présente la situation.

- **P13C2 — Max :** Pour chat, deux nombres suffisent ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Salle des coordonnées lumineuses. Max : réagit ou montre le mécanisme décrit.

- **P13C3 — VECTOR :** Pour notre dessin, oui. Les vrais modèles utilisent des vecteurs beaucoup plus longs.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Salle des coordonnées lumineuses. VECTOR : met en évidence le résultat décrit.

- **P13C4 — Lina :** Chaque token possède donc une représentation numérique de départ.
  - Plan moyen : conclusion et transition vers la suite. Salle des coordonnées lumineuses. Lina : conclut ou amorce la scène suivante.

## Page 14 — Une carte approximative
Objectif : Interpréter des distances simples. Décor : Carte 2D au sol.

- **P14C1 — VECTOR :** Plaçons chat en (1 ; 2), chien en (2 ; 2), voiture en (8 ; 1).
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Carte 2D au sol. VECTOR : présente la situation.

- **P14C2 — Lina :** Chat et chien sont proches sur cette carte fictive.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Carte 2D au sol. Lina : réagit ou montre le mécanisme décrit.

- **P14C3 — Max :** La proximité reflète parfois des régularités apprises.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Carte 2D au sol. Max : met en évidence le résultat décrit.
  - Calque : Carte 2D : chat (1,2), chien (2,2), voiture (8,1).

- **P14C4 — MicroAlbert :** Mais les axes ne portent pas forcément un sens humain précis.
  - Plan moyen : conclusion et transition vers la suite. Carte 2D au sol. MicroAlbert : conclut ou amorce la scène suivante.

## Page 15 — Un même token, deux contextes
Objectif : Distinguer embedding initial et contexte. Décor : Deux scènes : rivière et établissement bancaire.

- **P15C1 — Lina :** « Pour stocker les fichiers, cette banque de données… » et « Pour emprunter, cette banque propose un prêt… »
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux scènes : rivière et établissement bancaire. Lina : présente la situation.

- **P15C2 — VECTOR :** Si banque est un même token dans notre exemple, son identifiant donne le même embedding initial.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux scènes : rivière et établissement bancaire. VECTOR : réagit ou montre le mécanisme décrit.

- **P15C3 — MicroAlbert :** À la position de « banque », les couches peuvent utiliser les tokens précédents. Ils diffèrent dans les deux exemples.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux scènes : rivière et établissement bancaire. MicroAlbert : met en évidence le résultat décrit.

- **P15C4 — Max :** Le vecteur initial n'est pas une définition de dictionnaire.
  - Plan moyen : conclusion et transition vers la suite. Deux scènes : rivière et établissement bancaire. Max : conclut ou amorce la scène suivante.

## Page 16 — Le défi des coordonnées
Objectif : Comparer des représentations. Décor : Grille, carnet.

- **P16C1 — VECTOR :** Quelle distance horizontale sépare chat et chien ?
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Grille, carnet. VECTOR : présente la situation.

- **P16C2 — Max :** Une unité.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Grille, carnet. Max : réagit ou montre le mécanisme décrit.

- **P16C3 — Lina :** Et voiture est plus loin de chat sur notre dessin.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Grille, carnet. Lina : met en évidence le résultat décrit.
  - Calque : Grille avec échelle uniforme ; distance horizontale = 1.

- **P16C4 — MicroAlbert :** Ce sont des coordonnées inventées, pas des embeddings extraits d'un LLM.
  - Plan moyen : conclusion et transition vers la suite. Grille, carnet. MicroAlbert : conclut ou amorce la scène suivante.
