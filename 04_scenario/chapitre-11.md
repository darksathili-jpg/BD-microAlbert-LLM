# Chapitre 11 — La naissance de l’assistant

## Page 41 — Le modèle et l'assistant
Objectif : Distinguer préentraînement et adaptation. Décor : Deux robots, modèle et interface.

- **P41C1 — Max :** Notre modèle de base apprend à continuer du texte. Suit-il forcément les consignes ?
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux robots, modèle et interface. Max : présente la situation.

- **P41C2 — MicroAlbert :** Non. On peut ensuite adapter ses paramètres : c’est le post-entraînement.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux robots, modèle et interface. MicroAlbert : réagit ou montre le mécanisme décrit.

- **P41C3 — Lina :** Avec des exemples de questions et de réponses attendues ?
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux robots, modèle et interface. Lina : met en évidence le résultat décrit.

- **P41C4 — MicroAlbert :** Oui ! C’est l’ajustement supervisé, ou SFT.
  - Plan moyen : conclusion et transition vers la suite. Deux robots, modèle et interface. MicroAlbert : conclut ou amorce la scène suivante.
  - Calque : Préentraînement : prédire des tokens dans des textes. SFT : apprendre sur des exemples consigne-réponse. Génération : paramètres fixes.

## Page 42 — Des exemples de dialogue
Objectif : Comprendre l'adaptation supervisée. Décor : Table de fiches.

- **P42C1 — MicroAlbert :** Reprenons ta question sur la NSI, avec une réponse de référence.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Table de fiches. MicroAlbert : présente la situation.
  - Calque : Afficher post_entrainement.instruction et post_entrainement.reponse exactement, en deux zones distinctes.

- **P42C2 — Max :** Dans notre variante, on mesure la perte sur les tokens de la réponse, pas sur ceux de la consigne.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Table de fiches. Max : réagit ou montre le mécanisme décrit.

- **P42C3 — Lina :** Le contexte reste visible ! On ajuste les paramètres pour mieux prédire les tokens attendus.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Table de fiches. Lina : met en évidence le résultat décrit.
  - Calque : Calculer avec post_entrainement.experience : cibles décalées, masque de perte, premier token cible et exemple de variation de sa probabilité. Ne pas confondre masque de perte et masque causal.

- **P42C4 — MicroAlbert :** Notre calcul ne règle qu’un score pour illustrer le principe. Un vrai SFT ajuste de nombreux paramètres.
  - Plan moyen : conclusion et transition vers la suite. Table de fiches. MicroAlbert : conclut ou amorce la scène suivante.

## Page 43 — Les préférences
Objectif : Comprendre l'évaluation de réponses. Décor : Deux réponses fictives A et B.

- **P43C1 — Lina :** Comparons deux réponses à la même question. La B prétend que seul Java est utilisé.
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Deux réponses fictives A et B. Lina : présente la situation.
  - Calque : Afficher intégralement la réponse de référence A et l’alternative fictive B, identifiées comme exemples écrits pour la BD.

- **P43C2 — Max :** Je préfère A : elle est plus exacte. La source du ministère confirme l’usage principal de Python.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Deux réponses fictives A et B. Max : réagit ou montre le mécanisme décrit.

- **P43C3 — MicroAlbert :** Des méthodes peuvent apprendre à favoriser les réponses préférées, à partir de nombreuses comparaisons.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Deux réponses fictives A et B. MicroAlbert : met en évidence le résultat décrit.
  - Calque : Paire de préférence fictive : A préférée à B. Aucun calcul de RLHF ou DPO n’est réalisé dans cet exemple.

- **P43C4 — Lina :** Une préférence ne garantit pas que toutes les futures réponses seront vraies.
  - Plan moyen : conclusion et transition vers la suite. Deux réponses fictives A et B. Lina : conclut ou amorce la scène suivante.

## Page 44 — Le contexte de conversation
Objectif : Distinguer contexte, outils et mémoire. Décor : Chat, carnet et loupe.

- **P44C1 — Max :** Si je demande ensuite « Et en seconde ? », comment l’assistant comprend-il de quoi je parle ?
  - Plan large ou demi-ensemble : situer l’action et le locuteur. Chat, carnet et loupe. Max : présente la situation.

- **P44C2 — MicroAlbert :** L’application peut lui transmettre la question NSI et la réponse précédentes, avec ton nouveau message.
  - Plan rapproché : réaction ou manipulation concrète du locuteur. Chat, carnet et loupe. MicroAlbert : réagit ou montre le mécanisme décrit.

- **P44C3 — Lina :** Et elle peut lui fournir les résultats d’une recherche sur le Web, si un outil est disponible.
  - Insert sur la démonstration, avec locuteur visible si nécessaire. Chat, carnet et loupe. Lina : met en évidence le résultat décrit.
  - Calque : Montrer historique + nouvelle question + éventuel résultat d’outil → contexte → modèle → réponse. Les résultats d’outil sont des données à vérifier.

- **P44C4 — MicroAlbert :** Ce contexte change ; les paramètres du modèle n’ont pas besoin de changer à chaque échange.
  - Plan moyen : conclusion et transition vers la suite. Chat, carnet et loupe. MicroAlbert : conclut ou amorce la scène suivante.
