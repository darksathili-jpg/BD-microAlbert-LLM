# Chapitre 09 — La quête du paramètre idéal

## Page 33 — Le paramètre mystérieux
Objectif : Introduire l'optimisation. Décor : Vallée parabolique.

- **P33C1 — GRADIENT :** Voici un mini-problème indépendant du vrai LLM : perte = (w − 3)².
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Vallée parabolique. GRADIENT : présente la situation.

- **P33C2 — Max :** Si w vaut 8, la perte vaut 25.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Vallée parabolique. Max : réagit ou montre le mécanisme décrit.

- **P33C3 — Lina :** Si w vaut 3, elle vaut 0.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Vallée parabolique. Lina : met en évidence le résultat décrit.
  - Calque : L(w) = (w − 3)² ; graphique avec minimum (3,0).

- **P33C4 — GRADIENT :** Notre but est de réduire la perte en modifiant le paramètre w.
  - Plan moyen : conclusion et transition vers la suite. Vallée parabolique. GRADIENT : conclut ou amorce la scène suivante.

## Page 34 — Chaud ou froid
Objectif : Comprendre le signe de pente. Décor : Robot sur la pente.

- **P34C1 — Max :** À w = 5, la perte vaut 4.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Robot sur la pente. Max : présente la situation.

- **P34C2 — Lina :** Aller vers 4 réduit la perte à 1.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Robot sur la pente. Lina : réagit ou montre le mécanisme décrit.

- **P34C3 — GRADIENT :** La pente locale est positive à droite du minimum et négative à gauche.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Robot sur la pente. GRADIENT : met en évidence le résultat décrit.
  - Calque : L(5)=4, L(4)=1 ; signe de pente.

- **P34C4 — MicroAlbert :** Le gradient généralise cette information à de nombreux paramètres.
  - Plan moyen : conclusion et transition vers la suite. Robot sur la pente. MicroAlbert : conclut ou amorce la scène suivante.

## Page 35 — Le pas de réglage
Objectif : Suivre une itération. Décor : Console de réglage.

- **P35C1 — GRADIENT :** Dans notre exemple, w = 8 et la pente vaut 10. Avec un pas de 0,1, on retranche 1.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console de réglage. GRADIENT : présente la situation.

- **P35C2 — Max :** Le nouveau w vaut 7 et la perte vaut 16.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Console de réglage. Max : réagit ou montre le mécanisme décrit.

- **P35C3 — Lina :** On recommence : la pente vaut 8, donc w devient 6,2.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Console de réglage. Lina : met en évidence le résultat décrit.
  - Calque : Colonnes w et perte, lignes (8 → 25), (7 → 16), (6,2 → 10,24). Pas : 0,1.

- **P35C4 — MicroAlbert :** La perte vaut alors 10,24. Un pas trop grand peut faire augmenter la perte.
  - Plan moyen : conclusion et transition vers la suite. Console de réglage. MicroAlbert : conclut ou amorce la scène suivante.

## Page 36 — L'entraînement terminé
Objectif : Comprendre le rôle du gradient. Décor : Grande salle de paramètres.

- **P36C1 — GRADIENT :** Dans un vrai modèle, la rétropropagation calcule des gradients et un optimiseur ajuste les paramètres.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Grande salle de paramètres. GRADIENT : présente la situation.

- **P36C2 — Max :** Les paramètres ne sont pas une liste de réponses enregistrées telles quelles.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Grande salle de paramètres. Max : réagit ou montre le mécanisme décrit.

- **P36C3 — MicroAlbert :** Ils encodent des régularités apprises ; une mémorisation de certains passages reste possible.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Grande salle de paramètres. MicroAlbert : met en évidence le résultat décrit.

- **P36C4 — Lina :** Pour générer notre réponse maintenant, nous gardons ces paramètres fixes.
  - Plan moyen : conclusion et transition vers la suite. Grande salle de paramètres. Lina : conclut ou amorce la scène suivante.
