# Chapitre 07 — La citadelle Transformer

## Page 25 — La citadelle Transformer
Objectif : Assembler les mécanismes. Décor : Tour à étages.

- **P25C1 — MicroAlbert :** Voici un Transformer de type décodeur causal.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Tour à étages. MicroAlbert : présente la situation.

- **P25C2 — Max :** Un étage contient-il seulement de l'attention ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Tour à étages. Max : réagit ou montre le mécanisme décrit.

- **P25C3 — MicroAlbert :** Non. Il comporte aussi d'autres transformations, notamment un réseau de neurones appliqué à chaque position.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Tour à étages. MicroAlbert : met en évidence le résultat décrit.

- **P25C4 — Lina :** Plusieurs blocs transforment les représentations successivement.
  - Plan moyen : conclusion et transition vers la suite. Tour à étages. Lina : conclut ou amorce la scène suivante.

## Page 26 — Les ateliers successifs
Objectif : Comprendre les couches. Décor : Deux ateliers de traitement.

- **P26C1 — VECTOR :** Les vecteurs traversent plusieurs blocs et évoluent.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux ateliers de traitement. VECTOR : présente la situation.

- **P26C2 — ATTENTION :** Chaque bloc utilise ses propres paramètres appris.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux ateliers de traitement. ATTENTION : réagit ou montre le mécanisme décrit.

- **P26C3 — MicroAlbert :** Des connexions résiduelles et des normalisations contribuent aussi au fonctionnement.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux ateliers de traitement. MicroAlbert : met en évidence le résultat décrit.

- **P26C4 — Max :** Notre mini-chaîne illustre seulement l’attention et un ajout résiduel, pas un bloc complet.
  - Plan moyen : conclusion et transition vers la suite. Deux ateliers de traitement. Max : conclut ou amorce la scène suivante.
  - Calque : Afficher la représentation de ␠NS avant et après l’ajout résiduel de attention_liee.trace. Normalisation et réseau de neurones omis dans le jouet.

## Page 27 — Les scores de sortie
Objectif : Distinguer scores et probabilités. Décor : Console du vocabulaire.

- **P27C1 — MicroAlbert :** À la sortie, le modèle calcule des scores pour les tokens du vocabulaire.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Console du vocabulaire. MicroAlbert : présente la situation.

- **P27C2 — Lina :** Ces scores peuvent être négatifs ?
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Console du vocabulaire. Lina : réagit ou montre le mécanisme décrit.

- **P27C3 — MicroAlbert :** Dans notre mini-chaîne, deux scores suffisent pour illustrer la softmax.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Console du vocabulaire. MicroAlbert : met en évidence le résultat décrit.
  - Calque : Afficher les deux scores et probabilités calculés par attention_liee.trace. Vocabulaire de sortie limité à I et virgule, continuation de En␠NS uniquement ; pas la réponse à la question complète.

- **P27C4 — Max :** Le vrai modèle calcule des scores sur tout son vocabulaire. La somme des probabilités vaut 1.
  - Plan moyen : conclusion et transition vers la suite. Console du vocabulaire. Max : conclut ou amorce la scène suivante.

## Page 28 — Retour en arrière
Objectif : Identifier les paramètres. Décor : Alarme, porte atelier entraînement.

- **P28C1 — Lina :** Qui a réglé tous les nombres des tables et des blocs ?
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Alarme, porte atelier entraînement. Lina : présente la situation.

- **P28C2 — MicroAlbert :** L'entraînement ajuste les paramètres à partir de nombreux exemples.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Alarme, porte atelier entraînement. MicroAlbert : réagit ou montre le mécanisme décrit.

- **P28C3 — Max :** Donc il faut visiter l’atelier GRADIENT pour savoir comment ils ont été réglés !
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Alarme, porte atelier entraînement. Max : met en évidence le résultat décrit.

- **P28C4 — GRADIENT :** Préparez vos carnets, nous allons mesurer des erreurs.
  - Plan moyen : conclusion et transition vers la suite. Alarme, porte atelier entraînement. GRADIENT : conclut ou amorce la scène suivante.
