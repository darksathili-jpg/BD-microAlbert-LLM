# Chapitre 06 — Le réseau de l’attention

## Page 21 — Le réseau de l'attention
Objectif : Comprendre la limite causale. Décor : Ponts lumineux entre cartes.

- **P21C1 — ATTENTION :** Pour un modèle causal, chaque position peut consulter sa propre position et les précédentes.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Ponts lumineux entre cartes. ATTENTION : présente la situation.

- **P21C2 — Lina :** Dans ma question, « ␠lang » vient après « ␠NS ». Cette position peut donc consulter celle de « ␠NS ».
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Ponts lumineux entre cartes. Lina : réagit ou montre le mécanisme décrit.

- **P21C3 — Max :** « ␠NS » arrive plus tôt. Sa position ne peut pas consulter celle de « ␠lang ».
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Ponts lumineux entre cartes. Max : met en évidence le résultat décrit.
  - Calque : Utiliser tokenisation_gpt2.tokens et question_liens_causaux. Montrer les liens autorisés de la requête vers la clé précédente choisie et vers elle-même, ainsi que le lien inverse masqué. Le schéma ne montre pas des poids d’attention mesurés.

- **P21C4 — MicroAlbert :** Exact ! Les futurs tokens sont masqués.
  - Plan moyen : conclusion et transition vers la suite. Ponts lumineux entre cartes. MicroAlbert : conclut ou amorce la scène suivante.

## Page 22 — Q, K et V
Objectif : Comprendre intuitivement trois transformations. Décor : Trois pupitres Q K V.

- **P22C1 — ATTENTION :** Q est une requête numérique, K une clé numérique, V une valeur numérique.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Trois pupitres Q K V. ATTENTION : présente la situation.

- **P22C2 — Max :** Q et K servent à calculer des scores de compatibilité ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Trois pupitres Q K V. Max : réagit ou montre le mécanisme décrit.

- **P22C3 — ATTENTION :** Oui. Les poids issus de ces scores servent à combiner les valeurs V autorisées.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Trois pupitres Q K V. ATTENTION : met en évidence le résultat décrit.
  - Calque : Vecteurs Q et K → scores → masque causal → softmax → poids. Combiner les valeurs V autorisées avec ces poids.

- **P22C4 — Lina :** Ces nombres viennent de transformations apprises, pas de questions formulées en français.
  - Plan moyen : conclusion et transition vers la suite. Trois pupitres Q K V. Lina : conclut ou amorce la scène suivante.

## Page 23 — Le mélange des valeurs
Objectif : Calculer une somme pondérée. Décor : Balance numérique.

- **P23C1 — ATTENTION :** Deux valeurs simplifiées : 2 et 6. Leurs poids sont 0,25 et 0,75.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Balance numérique. ATTENTION : présente la situation.

- **P23C2 — Lina :** 0,25 × 2 + 0,75 × 6 = 5.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Balance numérique. Lina : réagit ou montre le mécanisme décrit.

- **P23C3 — Max :** La valeur de poids 0,75 contribue davantage.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Balance numérique. Max : met en évidence le résultat décrit.
  - Calque : 0,25 × 2 + 0,75 × 6 = 5.

- **P23C4 — MicroAlbert :** On retrouve des moyennes pondérées en informatique embarquée, par exemple pour lisser des mesures de capteur. Ici, le modèle combine des vecteurs.
  - Plan moyen : conclusion et transition vers la suite. Balance numérique. MicroAlbert : conclut ou amorce la scène suivante.

## Page 24 — La porte interdite
Objectif : Vérifier le masque. Décor : Grille triangulaire de quatre positions.

- **P24C1 — Max :** Sur les quatre premières cartes de ta question, j’essaie un pont de la position 1 vers la position 3.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Grille triangulaire de quatre positions. Max : présente la situation.

- **P24C2 — ATTENTION :** Refus : 3 est dans le futur de 1.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Grille triangulaire de quatre positions. ATTENTION : réagit ou montre le mécanisme décrit.

- **P24C3 — Lina :** « , » est en position 3. Sa requête peut consulter 0, 1, 2 et 3.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Grille triangulaire de quatre positions. Lina : met en évidence le résultat décrit.
  - Calque : Extrait des quatre premières cartes de tokenisation_gpt2.tokens. Matrice causale 4×4 tirée de causal_mask : lignes = positions des requêtes, colonnes = positions des clés, 1 autorisé, 0 masqué.

- **P24C4 — MicroAlbert :** Un poids d'attention n'est ni une preuve de vérité ni une explication complète du modèle.
  - Plan moyen : conclusion et transition vers la suite. Grille triangulaire de quatre positions. MicroAlbert : conclut ou amorce la scène suivante.
