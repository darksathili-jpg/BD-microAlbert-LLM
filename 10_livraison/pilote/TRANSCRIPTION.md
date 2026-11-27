# L’usine à tokens — transcription

Le petit robot TOKEN représente le tokeniseur dans cette histoire.

## 09 — L'usine TOKEN

- **TOKEN** — Bienvenue ! Je découpe le texte selon les règles de mon tokeniseur.
- **Lina** — Un token est-il toujours un mot ?
- **TOKEN** — Non, il peut correspondre à un mot, à une partie de mot ou à d'autres unités, dont des espaces.
- **Max** — Alors deux tokeniseurs peuvent découper différemment !

## 10 — La phrase démontée

- **Lina** — Voici « En NSI, quel langage utilise-t-on principalement ? »
- **TOKEN** — Voici un découpage pédagogique. Le symbole ␠ représente un espace.
- **Max** — Chaque carte doit conserver tous les caractères, y compris les espaces.
  - Exemple pédagogique fictif. Cartes dans l’ordre : En | ␠NSI | , | ␠quel | ␠langage | ␠utilise | -t | -on | ␠principalement | ␠?. ␠ représente un espace.
- **MicroAlbert** — En recollant les cartes, on doit retrouver exactement le texte.

## 11 — Le dictionnaire des numéros

- **TOKEN** — Chaque token du vocabulaire reçoit un identifiant entier.
- **Max** — Dans notre mini-vocabulaire, « chat » a l’identifiant 3 et « chien » l’identifiant 4.
- **Lina** — 4 n'est pas plus chien que 3 n'est chat !
  - Exemple pédagogique fictif. « le » → 1, espace → 2, « chat » → 3, « chien » → 4.
- **MicroAlbert** — Exact. Un identifiant est une étiquette, pas une mesure du sens.

## 12 — Le défi de reconstruction

- **TOKEN** — Avec notre vocabulaire, encode « le chat » : le, espace, chat.
- **Lina** — 1, 2, 3 !
- **Max** — Je décode 1, 2, 4 : « le chien ».
  - Exemple pédagogique fictif. 1, 2, 3 → « le chat ». 1, 2, 4 → « le chien ».
- **MicroAlbert** — Les identifiants sont prêts à entrer dans le modèle.
