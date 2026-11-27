# L’usine à tokens — transcription

Le petit robot TOKEN représente le tokeniseur dans cette histoire.

## 09 — L'usine TOKEN

- **TOKEN** — Bienvenue ! Je découpe le texte selon les règles de mon tokeniseur.
- **Lina** — Un token est-il toujours un mot ?
- **TOKEN** — Non. Il peut contenir un mot, un morceau de mot, un signe ou un espace.
- **Max** — Alors deux tokeniseurs peuvent découper différemment !

## 10 — La phrase démontée

- **Lina** — Voici « En NSI, quel langage de programmation utilise-t-on principalement ? »
- **TOKEN** — Dans notre découpage fictif, ␠ représente un espace.
- **Max** — Chaque carte doit conserver tous les caractères, y compris les espaces.
  - Exemple pédagogique fictif. Cartes dans l’ordre : En | ␠NSI | , | ␠quel | ␠langage | ␠de | ␠programmation | ␠utilise | -t | -on | ␠principalement | ␠?. ␠ représente un espace.
- **MicroAlbert** — En recollant nos cartes dans l’ordre, on retrouve le texte à l’identique.

## 11 — Le dictionnaire des numéros

- **TOKEN** — Chaque carte de notre question reçoit un identifiant entier, tiré du vocabulaire.
- **Max** — Regarde : « En » porte le numéro 12 et « ␠NSI » le numéro 47 !
- **Lina** — On fait pareil pour les douze cartes, sans changer leur ordre.
  - Exemple pédagogique fictif. En → 12 | ␠NSI → 47 | , → 8 | ␠quel → 21 | ␠langage → 36 | ␠de → 5 | ␠programmation → 73 | ␠utilise → 29 | -t → 51 | -on → 52 | ␠principalement → 84 | ␠? → 9.
- **MicroAlbert** — Un identifiant est une étiquette, pas une mesure du sens.

## 12 — Le défi de reconstruction

- **TOKEN** — Encode la question de Lina avec les identifiants de la page précédente.
- **Lina** — Voilà les douze identifiants, dans le bon ordre !
- **Max** — Je décode les douze numéros : je retrouve exactement ta question !
  - Exemple pédagogique fictif. [12, 47, 8, 21, 36, 5, 73, 29, 51, 52, 84, 9] → « En NSI, quel langage de programmation utilise-t-on principalement ? ».
- **MicroAlbert** — Notre question est maintenant une suite d’entiers, prête à entrer dans le modèle.
