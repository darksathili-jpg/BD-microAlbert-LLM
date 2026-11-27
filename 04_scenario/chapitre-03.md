# Chapitre 03 — L’usine à tokens

## Page 09 — L'usine TOKEN
Objectif : Distinguer caractères et tokens. Décor : Hall de découpage.

- **P09C1 — TOKEN :** Bienvenue ! Je découpe le texte selon les règles de mon tokeniseur.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Hall de découpage. TOKEN : présente la situation.

- **P09C2 — Lina :** Un token est-il toujours un mot ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Hall de découpage. Lina : réagit ou montre le mécanisme décrit.

- **P09C3 — TOKEN :** Non, il peut correspondre à un mot, à une partie de mot ou à d'autres unités, dont des espaces.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Hall de découpage. TOKEN : met en évidence le résultat décrit.

- **P09C4 — Max :** Alors deux tokeniseurs peuvent découper différemment !
  - Plan moyen : conclusion et transition vers la suite. Hall de découpage. Max : conclut ou amorce la scène suivante.

## Page 10 — La phrase démontée
Objectif : Lire une segmentation réversible. Décor : Convoyeur de cartes.

- **P10C1 — Lina :** Voici « En NSI, quel langage utilise-t-on principalement ? »
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Convoyeur de cartes. Lina : présente la situation.

- **P10C2 — TOKEN :** Voici un découpage pédagogique. Le symbole ␠ représente un espace.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Convoyeur de cartes. TOKEN : réagit ou montre le mécanisme décrit.

- **P10C3 — Max :** Chaque carte doit conserver tous les caractères, y compris les espaces.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Convoyeur de cartes. Max : met en évidence le résultat décrit.
  - Calque : Afficher la segmentation canonique de question_tokens dans exemples.json ; rendre les espaces visibles.

- **P10C4 — MicroAlbert :** En recollant les cartes, on doit retrouver exactement le texte.
  - Plan moyen : conclusion et transition vers la suite. Convoyeur de cartes. MicroAlbert : conclut ou amorce la scène suivante.

## Page 11 — Le dictionnaire des numéros
Objectif : Associer identifiants et tokens. Décor : Armoire de cases numérotées.

- **P11C1 — TOKEN :** Chaque token du vocabulaire reçoit un identifiant entier.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Armoire de cases numérotées. TOKEN : présente la situation.

- **P11C2 — Max :** Dans notre mini-vocabulaire, « chat » a l’identifiant 3 et « chien » l’identifiant 4.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Armoire de cases numérotées. Max : réagit ou montre le mécanisme décrit.

- **P11C3 — Lina :** 4 n'est pas plus chien que 3 n'est chat !
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Armoire de cases numérotées. Lina : met en évidence le résultat décrit.
  - Calque : Mini-vocabulaire le=1, espace=2, chat=3, chien=4.

- **P11C4 — MicroAlbert :** Exact. Un identifiant est une étiquette, pas une mesure du sens.
  - Plan moyen : conclusion et transition vers la suite. Armoire de cases numérotées. MicroAlbert : conclut ou amorce la scène suivante.

## Page 12 — Le défi de reconstruction
Objectif : Encoder et décoder. Décor : Console et cartes détachables.

- **P12C1 — TOKEN :** Avec notre vocabulaire, encode « le chat » : le, espace, chat.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console et cartes détachables. TOKEN : présente la situation.

- **P12C2 — Lina :** 1, 2, 3 !
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Console et cartes détachables. Lina : réagit ou montre le mécanisme décrit.

- **P12C3 — Max :** Je décode 1, 2, 4 : « le chien ».
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Console et cartes détachables. Max : met en évidence le résultat décrit.
  - Calque : [1,2,3] → le chat ; [1,2,4] → le chien.

- **P12C4 — MicroAlbert :** Les identifiants sont prêts à entrer dans le modèle.
  - Plan moyen : conclusion et transition vers la suite. Console et cartes détachables. MicroAlbert : conclut ou amorce la scène suivante.
