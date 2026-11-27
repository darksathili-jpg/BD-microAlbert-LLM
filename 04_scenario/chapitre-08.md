# Chapitre 08 — La machine qui se trompe

## Page 29 — La prédiction ratée
Objectif : Distinguer cible et prédiction. Décor : Banc d’entraînement, deux cartes de continuation et carte cible.

- **P29C1 — GRADIENT :** Reprenons un exemple fictif d’entraînement. Après « En NSI, on utilise principalement le langage », le token observé est « ␠Python ».
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Banc d’entraînement, deux cartes de continuation et carte cible. GRADIENT : présente la situation.

- **P29C2 — Max :** Dans cette distribution fictive d’entraînement, « ␠Python » reçoit 25 % et « ␠Java » 75 %.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Banc d’entraînement, deux cartes de continuation et carte cible. Max : réagit ou montre le mécanisme décrit.

- **P29C3 — Lina :** La cible observée reste « ␠Python », même si le modèle donne plus de chances à « ␠Java ».
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Banc d’entraînement, deux cartes de continuation et carte cible. Lina : met en évidence le résultat décrit.
  - Calque : Exemple fictif d’entraînement, distinct de la génération P38. Afficher training_question_example : préfixe, deux probabilités, cible observée et espace initial ␠.

- **P29C4 — GRADIENT :** Il faut une mesure de l'erreur, appelée perte.
  - Plan moyen : conclusion et transition vers la suite. Banc d’entraînement, deux cartes de continuation et carte cible. GRADIENT : conclut ou amorce la scène suivante.

## Page 30 — Le compteur de perte
Objectif : Relier probabilité cible et perte. Décor : Deux jauges.

- **P30C1 — GRADIENT :** Quand la probabilité du token cible augmente, la perte usuelle diminue.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux jauges. GRADIENT : présente la situation.

- **P30C2 — Lina :** Si la cible reçoit 0,25, la perte vaut environ 1,39. Si elle reçoit 0,75, la perte vaut environ 0,29.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux jauges. Lina : réagit ou montre le mécanisme décrit.

- **P30C3 — Max :** On ne pénalise pas simplement la longueur de la réponse !
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux jauges. Max : met en évidence le résultat décrit.
  - Calque : Pertes −ln(0,25) ≈ 1,39 ; −ln(0,75) ≈ 0,29.

- **P30C4 — MicroAlbert :** Ce sont des valeurs de l'opposé du logarithme naturel de la probabilité cible. Le calcul est facultatif en SNT.
  - Plan moyen : conclusion et transition vers la suite. Deux jauges. MicroAlbert : conclut ou amorce la scène suivante.

## Page 31 — Des milliers d'exemples
Objectif : Comprendre la moyenne des pertes. Décor : Convoyeur de cibles.

- **P31C1 — GRADIENT :** Nous mesurons la perte sur plusieurs positions et exemples.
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
