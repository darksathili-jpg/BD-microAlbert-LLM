# Chapitre 03 — L’usine à tokens

## Page 09 — L'usine TOKEN

Objectif : Distinguer caractères et tokens. Décor : Hall de découpage.

- **P09C1 — TOKEN :** Bienvenue ! Je découpe le texte avec des règles de fusion. Cette méthode s’appelle BPE.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Hall de découpage. TOKEN : présente la situation.

- **P09C2 — Lina :** Comment choisit-on les morceaux à réunir ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Hall de découpage. Lina : réagit ou montre le mécanisme décrit.

- **P09C3 — TOKEN :** Pendant l’apprentissage, BPE fusionne une paire fréquente. Ici, a et b gagnent !
  - Insert sur la démonstration, avec locuteur visible si nécessaire. TOKEN actionne une presse. Deux tuiles entrent par la gauche et en ressortent jointes.
  - Calque : Montrer la presse, a et b en entrée et ab en sortie. Afficher les effectifs du corpus fictif.

- **P09C4 — Max :** On répète l’opération pour apprendre des règles. En usage, GPT-2 les applique sans les réapprendre.
  - Plan moyen : conclusion et transition vers la suite. Hall de découpage. Max : conclut ou amorce la scène suivante.

## Page 10 — La phrase démontée

Objectif : Lire une segmentation réversible. Décor : Convoyeur de cartes.

- **P10C1 — Lina :** Voici « En NSI, quel langage de programmation utilise-t-on principalement ? »
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Convoyeur de cartes. Lina : présente la situation.

- **P10C2 — TOKEN :** GPT-2 pré-découpe le texte, puis fusionne des octets dans chaque morceau. ␠ indique un espace.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Convoyeur de cartes. TOKEN : réagit ou montre le mécanisme décrit.

- **P10C3 — Max :** Regarde : des mots se retrouvent en plusieurs morceaux sur le convoyeur !
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Convoyeur de cartes. Max : met en évidence le résultat décrit.
  - Calque : Afficher dans l’ordre tous les tokens mesurés avec tiktoken (GPT-2).

- **P10C4 — MicroAlbert :** Ici, « ␠ut » et « il » fusionnent. « ise » reste un autre token.
  - Plan moyen : conclusion et transition vers la suite. Convoyeur de cartes. MicroAlbert : conclut ou amorce la scène suivante.
  - Calque : Montrer la dernière fusion mesurée sur « ␠utilise » et les deux tokens obtenus.

## Page 11 — Le dictionnaire des numéros

Objectif : Associer identifiants et tokens. Décor : Armoire de cases numérotées.

- **P11C1 — TOKEN :** GPT-2 retrouve chaque morceau dans son vocabulaire. Chaque token a son propre identifiant.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Armoire de cases numérotées. TOKEN : présente la situation.

- **P11C2 — Max :** « En » porte le numéro 4834. « ␠NS » porte le numéro 10896. Le I a sa propre carte !
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Max tient deux cartes blanches avec les tokens mesurés En et ␠NS et leurs identifiants GPT-2.

- **P11C3 — Lina :** Le tiret revient deux fois. Même identifiant, deux positions.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Armoire de cases numérotées. Lina : met en évidence le résultat décrit.
  - Calque : Afficher les 21 couples ordonnés avec leurs valeurs GPT-2 réelles.

- **P11C4 — MicroAlbert :** Un identifiant désigne un token. Il ne donne ni sa place ni son sens.
  - Plan moyen : conclusion et transition vers la suite. Armoire de cases numérotées. MicroAlbert : conclut ou amorce la scène suivante.

## Page 12 — Le défi de reconstruction

Objectif : Encoder et décoder. Décor : Console et cartes détachables.

- **P12C1 — TOKEN :** Entre les identifiants des cartes de Lina dans l’ordre.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console et cartes détachables. TOKEN : présente la situation.

- **P12C2 — Lina :** De la position zéro à la dernière, je garde tous les identifiants dans l’ordre !
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Lina vérifie les plages de positions 0–6, 7–13 et 14–20 sur les trois touches de la console.

- **P12C3 — Max :** Je décode toute la suite. La console a retrouvé la question, espaces compris !
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Max actionne la console : afficher la séquence d’entiers puis le texte original reconstruit.
  - Calque : Afficher les identifiants GPT-2 dans l’ordre, puis le texte exact décodé.

- **P12C4 — MicroAlbert :** Voilà les identifiants que le modèle peut transformer en vecteurs. En route !
  - Plan moyen : conclusion et transition vers la suite. Console et cartes détachables. MicroAlbert : conclut ou amorce la scène suivante.
