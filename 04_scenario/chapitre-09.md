# Chapitre 09 — La quête du paramètre idéal

## Page 33 — Le paramètre mystérieux
Objectif : Introduire l'optimisation. Décor : Console du poids de sortie.

- **P33C1 — GRADIENT :** Gardons les vecteurs et tous les autres poids fixes. Nous allons régler un seul poids w de la sortie.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console du poids de sortie. GRADIENT : présente la situation.

- **P33C2 — Max :** Ce poids multiplie la première composante du vecteur de notre mini-chaîne.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Console du poids de sortie. Max : réagit ou montre le mécanisme décrit.

- **P33C3 — Lina :** Si je change w, je change le score de I, sa probabilité et donc la perte.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Console du poids de sortie. Lina : met en évidence le résultat décrit.
  - Calque : Afficher la représentation résiduelle et la formule du score de I : h0 × w, issus de entrainement_lie.apprentissage. L’autre score reste fixe.

- **P33C4 — GRADIENT :** Cherchons dans quel sens modifier w pour réduire la perte.
  - Plan moyen : conclusion et transition vers la suite. Console du poids de sortie. GRADIENT : conclut ou amorce la scène suivante.

## Page 34 — Chaud ou froid
Objectif : Comprendre le signe de pente. Décor : Courbe de perte et robot.

- **P34C1 — Max :** Au départ, w vaut −0,5. La pente de la perte est négative.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Courbe de perte et robot. Max : présente la situation.

- **P34C2 — Lina :** Alors, augmenter légèrement w doit faire diminuer la perte !
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Courbe de perte et robot. Lina : réagit ou montre le mécanisme décrit.

- **P34C3 — GRADIENT :** Le gradient nous indique le sens et l’intensité de la variation locale.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Courbe de perte et robot. GRADIENT : met en évidence le résultat décrit.
  - Calque : Calculer le gradient initial h0 × (p de I − 1) et montrer le déplacement vers une perte plus faible ; entrainement_lie.apprentissage.

- **P34C4 — MicroAlbert :** Dans un vrai modèle, il y a un gradient pour chaque paramètre entraînable.
  - Plan moyen : conclusion et transition vers la suite. Courbe de perte et robot. MicroAlbert : conclut ou amorce la scène suivante.

## Page 35 — Le pas de réglage
Objectif : Suivre une itération. Décor : Console de réglage.

- **P35C1 — GRADIENT :** Avec un pas de 0,1, on soustrait 0,1 fois le gradient. Comme il est négatif, w augmente.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console de réglage. GRADIENT : présente la situation.

- **P35C2 — Max :** Après le premier réglage, I dépasse 60 % et la perte baisse.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Console de réglage. Max : réagit ou montre le mécanisme décrit.

- **P35C3 — Lina :** Recommençons : à chaque tour, nous recalculons prédiction, perte et gradient.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Console de réglage. Lina : met en évidence le résultat décrit.
  - Calque : Table de entrainement_lie.apprentissage : itération, w, probabilité I et perte ; afficher états 0, 1, 2, 5 et pas 0,1. Arrondir uniquement l’affichage.

- **P35C4 — MicroAlbert :** Après cinq réglages, I dépasse 86 %. Un pas trop grand peut être dangereux dans d’autres problèmes.
  - Plan moyen : conclusion et transition vers la suite. Console de réglage. MicroAlbert : conclut ou amorce la scène suivante.

## Page 36 — L'entraînement terminé
Objectif : Comprendre le rôle du gradient. Décor : Grande salle de paramètres.

- **P36C1 — GRADIENT :** Ici, nous avons entraîné un seul poids. Un vrai Transformer utilise la rétropropagation pour calculer de nombreux gradients.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Grande salle de paramètres. GRADIENT : présente la situation.

- **P36C2 — Max :** Les paramètres ne sont pas une liste de réponses enregistrées telles quelles.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Grande salle de paramètres. Max : réagit ou montre le mécanisme décrit.

- **P36C3 — MicroAlbert :** Ils encodent des régularités apprises ; une mémorisation de certains passages reste possible.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Grande salle de paramètres. MicroAlbert : met en évidence le résultat décrit.

- **P36C4 — Lina :** Pour la suite, nous allons illustrer la génération par un autre jeu, sans modifier ses paramètres.
  - Plan moyen : conclusion et transition vers la suite. Grande salle de paramètres. Lina : conclut ou amorce la scène suivante.
