# Chapitre 08 — La machine qui se trompe

## Page 29 — La prédiction ratée
Objectif : Distinguer cible et prédiction. Décor : Banc d’entraînement, deux cartes de continuation et carte cible.

- **P29C1 — GRADIENT :** Retour à l’entraînement ! Reprenons « En␠NS ». Dans notre texte, la cible suivante est « I ».
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Banc d’entraînement, deux cartes de continuation et carte cible. GRADIENT : présente la situation.

- **P29C2 — Max :** Essayons un poids de départ différent : −0,5. La virgule devient plus probable que I.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Banc d’entraînement, deux cartes de continuation et carte cible. Max : réagit ou montre le mécanisme décrit.

- **P29C3 — Lina :** La cible reste I, même quand notre machine préfère la virgule.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Banc d’entraînement, deux cartes de continuation et carte cible. Lina : met en évidence le résultat décrit.
  - Calque : Calculer avec entrainement_lie.apprentissage : préfixe, cible GPT-2, deux probabilités initiales. Départ alternatif explicite, autres poids figés.

- **P29C4 — GRADIENT :** Il faut mesurer l’erreur pour pouvoir régler ce poids.
  - Plan moyen : conclusion et transition vers la suite. Banc d’entraînement, deux cartes de continuation et carte cible. GRADIENT : conclut ou amorce la scène suivante.

## Page 30 — Le compteur de perte
Objectif : Relier probabilité cible et perte. Décor : Deux jauges.

- **P30C1 — GRADIENT :** La perte diminue quand la probabilité de la cible augmente.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux jauges. GRADIENT : présente la situation.

- **P30C2 — Lina :** Au départ, la probabilité de I vaut environ 39 %. La perte vaut environ 0,93.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux jauges. Lina : réagit ou montre le mécanisme décrit.

- **P30C3 — Max :** Si nous améliorons la probabilité de I, la perte baissera.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux jauges. Max : met en évidence le résultat décrit.
  - Calque : Calculer la perte initiale −ln(p de I) avec entrainement_lie.apprentissage ; comparer les états 0 et 1.

- **P30C4 — MicroAlbert :** Le logarithme est facultatif en SNT. Retenons : une cible plus probable donne une perte plus faible.
  - Plan moyen : conclusion et transition vers la suite. Deux jauges. MicroAlbert : conclut ou amorce la scène suivante.

## Page 31 — Des milliers d'exemples
Objectif : Comprendre la moyenne des pertes. Décor : Convoyeur de cibles.

- **P31C1 — GRADIENT :** Dans un vrai entraînement, on calcule la perte sur de nombreuses positions.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Convoyeur de cibles. GRADIENT : présente la situation.

- **P31C2 — Max :** Si deux pertes valent 1 et 3, leur moyenne vaut 2.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Convoyeur de cibles. Max : réagit ou montre le mécanisme décrit.

- **P31C3 — Lina :** Une seule bonne prédiction ne prouve pas que le modèle est bon partout.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Convoyeur de cibles. Lina : met en évidence le résultat décrit.
  - Calque : (1+3)/2 = 2.

- **P31C4 — MicroAlbert :** L'objectif d'entraînement concerne beaucoup de données.
  - Plan moyen : conclusion et transition vers la suite. Convoyeur de cibles. MicroAlbert : conclut ou amorce la scène suivante.

## Page 32 — La salle de contrôle
Objectif : Distinguer entraînement et évaluation. Décor : Deux coffres train/test.

- **P32C1 — Lina :** Utilisons les mêmes phrases pour vérifier les progrès !
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux coffres train/test. Lina : présente la situation.

- **P32C2 — MicroAlbert :** Gardons aussi des données séparées, non utilisées pour les mises à jour.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux coffres train/test. MicroAlbert : réagit ou montre le mécanisme décrit.

- **P32C3 — Max :** Sinon, le modèle pourrait bien réussir les exemples déjà rencontrés.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux coffres train/test. Max : met en évidence le résultat décrit.

- **P32C4 — GRADIENT :** Une baisse de perte ne garantit ni vérité ni absence de biais.
  - Plan moyen : conclusion et transition vers la suite. Deux coffres train/test. GRADIENT : conclut ou amorce la scène suivante.
