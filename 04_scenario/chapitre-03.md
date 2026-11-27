# Chapitre 03 — L’usine à tokens

## Page 09 — L'usine TOKEN
Objectif : Distinguer caractères et tokens. Décor : Hall de découpage.

- **P09C1 — TOKEN :** Bienvenue ! Je découpe le texte selon les règles de mon tokeniseur.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Hall de découpage. TOKEN : présente la situation.

- **P09C2 — Lina :** Un token est-il toujours un mot ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Hall de découpage. Lina : réagit ou montre le mécanisme décrit.

- **P09C3 — TOKEN :** Non. Il peut contenir un mot, un morceau de mot, un signe ou un espace.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Hall de découpage. TOKEN : met en évidence le résultat décrit.

- **P09C4 — Max :** Alors deux tokeniseurs peuvent découper différemment !
  - Plan moyen : conclusion et transition vers la suite. Hall de découpage. Max : conclut ou amorce la scène suivante.

## Page 10 — La phrase démontée
Objectif : Lire une segmentation réversible. Décor : Convoyeur de cartes.

- **P10C1 — Lina :** Voici « En NSI, quel langage de programmation utilise-t-on principalement ? »
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Convoyeur de cartes. Lina : présente la situation.

- **P10C2 — TOKEN :** Dans notre découpage fictif, ␠ représente un espace.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Convoyeur de cartes. TOKEN : réagit ou montre le mécanisme décrit.

- **P10C3 — Max :** Chaque carte doit conserver tous les caractères, y compris les espaces.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Convoyeur de cartes. Max : met en évidence le résultat décrit.
  - Calque : Afficher la segmentation canonique de question_tokens dans exemples.json ; rendre les espaces visibles.

- **P10C4 — MicroAlbert :** En recollant nos cartes dans l’ordre, on retrouve le texte à l’identique.
  - Plan moyen : conclusion et transition vers la suite. Convoyeur de cartes. MicroAlbert : conclut ou amorce la scène suivante.

## Page 11 — Le dictionnaire des numéros
Objectif : Associer identifiants et tokens. Décor : Armoire de cases numérotées.

- **P11C1 — TOKEN :** Chaque carte de notre question reçoit un identifiant entier, tiré du vocabulaire.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Armoire de cases numérotées. TOKEN : présente la situation.

- **P11C2 — Max :** Regarde : « En » porte le numéro 12 et « ␠NSI » le numéro 47 !
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Max montre les deux cartes En (12) et ␠NSI (47) ; inscrire les deux associations sur les cartes ou dans leur proximité immédiate.

- **P11C3 — Lina :** On fait pareil pour les douze cartes, sans changer leur ordre.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Armoire de cases numérotées. Lina : met en évidence le résultat décrit.
  - Calque : Afficher les 12 couples token-identifiant de question_vocab, dans l’ordre de question_tokens ; ␠ représente un espace.

- **P11C4 — MicroAlbert :** Un identifiant est une étiquette, pas une mesure du sens.
  - Plan moyen : conclusion et transition vers la suite. Armoire de cases numérotées. MicroAlbert : conclut ou amorce la scène suivante.

## Page 12 — Le défi de reconstruction
Objectif : Encoder et décoder. Décor : Console et cartes détachables.

- **P12C1 — TOKEN :** Encode la question de Lina avec les identifiants de la page précédente.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console et cartes détachables. TOKEN : présente la situation.

- **P12C2 — Lina :** Voilà les douze identifiants, dans le bon ordre !
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Lina valide la séquence d’identifiants de la question, dans son ordre initial.

- **P12C3 — Max :** Je décode les douze numéros : je retrouve exactement ta question !
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Max actionne la console : afficher la séquence d’entiers puis le texte original reconstruit.
  - Calque : Afficher question_ids dans l’ordre, puis reconstruire exactement question en utilisant question_vocab.

- **P12C4 — MicroAlbert :** Notre question est maintenant une suite d’entiers, prête à entrer dans le modèle.
  - Plan moyen : conclusion et transition vers la suite. Console et cartes détachables. MicroAlbert : conclut ou amorce la scène suivante.
