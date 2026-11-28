# L’usine à tokens — transcription

Le petit robot TOKEN représente le tokeniseur dans cette histoire.

## 09 — L'usine TOKEN

- **TOKEN** — Bienvenue ! Je découpe le texte avec des règles de fusion. Cette méthode s’appelle BPE.
- **Lina** — Comment choisit-on les morceaux à réunir ?
- **TOKEN** — Pendant l’apprentissage, BPE fusionne une paire fréquente. Ici, a et b gagnent !
  - Corpus fictif d’apprentissage : a + b : 2, a + c : 1. a + b → ab.
- **Max** — On répète l’opération pour apprendre des règles. En usage, GPT-2 les applique sans les réapprendre.

## 10 — La phrase démontée

- **Lina** — Voici « En NSI, quel langage de programmation utilise-t-on principalement ? »
- **TOKEN** — GPT-2 pré-découpe le texte, puis fusionne des octets dans chaque morceau. ␠ indique un espace.
- **Max** — Regarde : des mots se retrouvent en plusieurs morceaux sur le convoyeur !
  - 21 tokens GPT-2 mesurés : En | ␠NS | I | , | ␠qu | el | ␠lang | age | ␠de | ␠program | m | ation | ␠util | ise | - | t | - | on | ␠principal | ement | ␠?. ␠ représente un espace.
- **MicroAlbert** — Ici, « ␠ut » et « il » fusionnent. « ise » reste un autre token.
  - Fusion mesurée : ␠ut + il → ␠util. Puis restent ␠util | ise.

## 11 — Le dictionnaire des numéros

- **TOKEN** — GPT-2 retrouve chaque morceau dans son vocabulaire. Chaque token a son propre identifiant.
- **Max** — « En » porte le numéro 4834. « ␠NS » porte le numéro 10896. Le I a sa propre carte !
- **Lina** — Le tiret revient deux fois. Même identifiant, deux positions.
  - Couples GPT-2 : En → 4834 | ␠NS → 10896 | I → 40 | , → 11 | ␠qu → 627 | el → 417 | ␠lang → 42392 | age → 496 | ␠de → 390 | ␠program → 1430 | m → 76 | ation → 341 | ␠util → 7736 | ise → 786 | - → 12 | t → 83 | - → 12 | on → 261 | ␠principal → 10033 | ement → 972 | ␠? → 5633.
- **MicroAlbert** — Un identifiant désigne un token. Il ne donne ni sa place ni son sens.

## 12 — Le défi de reconstruction

- **TOKEN** — Entre les identifiants des cartes de Lina dans l’ordre.
- **Lina** — De la position zéro à la dernière, je garde tous les identifiants dans l’ordre !
- **Max** — Je décode toute la suite. La console a retrouvé la question, espaces compris !
  - 4834, 10896, 40, 11, 627, 417, 42392, 496, 390, 1430, 76, 341, 7736, 786, 12, 83, 12, 261, 10033, 972, 5633 → « En NSI, quel langage de programmation utilise-t-on principalement ? ».
- **MicroAlbert** — Voilà les identifiants que le modèle peut transformer en vecteurs. En route !
