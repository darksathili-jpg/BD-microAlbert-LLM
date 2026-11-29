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

- **P22C1 — ATTENTION :** Reprenons les cartes « En » et « ␠NS ». On ajoute les vecteurs de position à leurs embeddings.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Trois pupitres Q K V. ATTENTION : présente la situation.
  - Calque : Mini-chaîne fictive : afficher embeddings, positions et sommes x calculés par attention_liee.trace.

- **P22C2 — Max :** Les mêmes vecteurs entrent dans trois transformations : Q, K et V ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Trois pupitres Q K V. Max : réagit ou montre le mécanisme décrit.

- **P22C3 — ATTENTION :** Oui ! Q et K donnent les scores ; V apporte les valeurs à combiner.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Trois pupitres Q K V. ATTENTION : met en évidence le résultat décrit.
  - Calque : Mini-chaîne fictive : afficher Q, K et V calculés par attention_liee.trace ; scores masqués pour la position 1.

- **P22C4 — Lina :** Nos paramètres sont inventés pour le calcul. Dans un vrai modèle, ils sont appris.
  - Plan moyen : conclusion et transition vers la suite. Trois pupitres Q K V. Lina : conclut ou amorce la scène suivante.

## Page 23 — Le mélange des valeurs
Objectif : Calculer une somme pondérée. Décor : Balance numérique.

- **P23C1 — ATTENTION :** Pour « ␠NS », la softmax des deux scores donne les poids d’attention.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Balance numérique. ATTENTION : présente la situation.

- **P23C2 — Lina :** Je multiplie chaque vecteur V par son poids, puis j’additionne les résultats.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Balance numérique. Lina : réagit ou montre le mécanisme décrit.

- **P23C3 — Max :** Voilà un nouveau vecteur, calculé à partir des deux cartes !
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Balance numérique. Max : met en évidence le résultat décrit.
  - Calque : Afficher les deux poids et la somme pondérée des deux valeurs de attention_liee.trace, arrondis pour lecture ; le calcul conserve sa précision.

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
