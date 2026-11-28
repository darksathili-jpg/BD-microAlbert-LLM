# Chapitre 05 — Le secret de l’ordre

## Page 17 — Le train des tokens
Objectif : Comprendre l'ordre. Décor : Deux trains de cartes, question canonique et permutation.

- **P17C1 — Max :** Dans ta question, « ␠lang » passe avant « ␠program ». Ce sont deux fragments de mots.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux trains de cartes, question canonique et permutation. Max : présente la situation.

- **P17C2 — Lina :** Si on échange ces deux cartes, on lit « quel programage de langmation… ». L’ordre compte !
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux trains de cartes, question canonique et permutation. Lina : réagit ou montre le mécanisme décrit.
  - Calque : Afficher tokenisation_gpt2.tokens dans l’ordre puis la permutation de question_permutation. Montrer les deux fragments qui changent de place. ␠ rend les espaces visibles. La permutation manipule les cartes déjà tokenisées.

- **P17C3 — MicroAlbert :** L'ordre est essentiel. Le modèle reçoit une information de position.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux trains de cartes, question canonique et permutation. MicroAlbert : met en évidence le résultat décrit.

- **P17C4 — VECTOR :** Numérotons les places sur notre train.
  - Plan moyen : conclusion et transition vers la suite. Deux trains de cartes, question canonique et permutation. VECTOR : conclut ou amorce la scène suivante.

## Page 18 — Les places numérotées
Objectif : Représenter des positions. Décor : Train des 21 positions GPT-2 numérotées de 0 à 20.

- **P18C1 — VECTOR :** « En » occupe la place 0. « ␠NS » la place 1, « I » la place 2 et « , » la place 3.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Train des 21 positions GPT-2 numérotées de 0 à 20. VECTOR : présente la situation.

- **P18C2 — Max :** La place de « En » est 0, mais son identifiant est 4834.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Train des 21 positions GPT-2 numérotées de 0 à 20. Max : réagit ou montre le mécanisme décrit.

- **P18C3 — MicroAlbert :** Les architectures utilisent divers mécanismes pour représenter les positions.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Train des 21 positions GPT-2 numérotées de 0 à 20. MicroAlbert : met en évidence le résultat décrit.
  - Calque : Dériver les deux lignes des champs position et id de tokenisation_gpt2.tokens. La dernière position est 20. Un identifiant peut se répéter à des positions distinctes.

- **P18C4 — Lina :** Ce train montre les 21 positions de notre question.
  - Plan moyen : conclusion et transition vers la suite. Train des 21 positions GPT-2 numérotées de 0 à 20. Lina : conclut ou amorce la scène suivante.

## Page 19 — Le mélange impossible
Objectif : Tester une permutation. Décor : Rails bifurqués.

- **P19C1 — Lina :** Dans notre jeu, « ␠lang » et « ␠program » gardent leurs identifiants quand on échange les cartes.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Rails bifurqués. Lina : présente la situation.

- **P19C2 — Max :** Leurs positions 6 et 9 s’échangent. Remettons les cartes en ordre pour la suite.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Rails bifurqués. Max : réagit ou montre le mécanisme décrit.
  - Calque : Comparer les deux cases source de question_permutation. Montrer leurs identifiants GPT-2 aux positions initiales, après échange et après restauration. Ne pas retokeniser le texte permuté pour illustrer ce jeu.

- **P19C3 — MicroAlbert :** Le contexte et les positions influencent les calculs dans les couches.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Rails bifurqués. MicroAlbert : met en évidence le résultat décrit.

- **P19C4 — VECTOR :** Les cartes ont retrouvé leur place. Direction la salle de l’attention !
  - Plan moyen : conclusion et transition vers la suite. Rails bifurqués. VECTOR : conclut ou amorce la scène suivante.

## Page 20 — Le plan du trajet
Objectif : Relier encodage et positions. Décor : Carte de l'usine.

- **P20C1 — Max :** Texte, découpage, identifiants, vecteurs, positions.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Carte de l'usine. Max : présente la situation.

- **P20C2 — Lina :** Dans cette reconstitution, nous préparons encore la question. La génération vient ensuite.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Carte de l'usine. Lina : réagit ou montre le mécanisme décrit.

- **P20C3 — MicroAlbert :** Bien vu. Nous préparons les données que les couches vont transformer.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Carte de l'usine. MicroAlbert : met en évidence le résultat décrit.

- **P20C4 — ATTENTION :** Entrez, les liens sont prêts !
  - Plan moyen : conclusion et transition vers la suite. Carte de l'usine. ATTENTION : conclut ou amorce la scène suivante.
