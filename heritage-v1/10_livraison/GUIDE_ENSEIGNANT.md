# Guide enseignant V1
Séances proposées : 3 × 55 minutes (chapitres 1–4, 5–8, 9–12), lecture en binômes et défis. Adapter le rythme ; une séance unique nécessite une sélection. Pas de calcul différentiel obligatoire. Les réponses sont à réserver à l’enseignant.

## Chapitre 1 — Découverte
Défi : Expliquer la différence entre interface et modèle.

Correction : L’interface recueille et affiche ; le modèle calcule des prédictions.

## Chapitre 2 — Corpus
Défi : 4 cartes : dort, dort, dort, mange. Donner la fréquence de dort.

Correction : 3/4 = 75 %, fréquence observée et non probabilité universelle.

## Chapitre 3 — Tokens
Défi : Encoder le chat et décoder 1,2,4 avec le vocabulaire V1.

Correction : 1,2,3 ; le chien. Le découpage dépend du tokeniseur.

## Chapitre 4 — Vecteurs
Défi : Sur la carte fictive, chat (1,2), chien (2,2), voiture (8,1). Qui est le plus proche de chat ?

Correction : chien ; ces coordonnées sont fictives.

## Chapitre 5 — Positions
Défi : Échanger chat et chien dans Le chien suit le chat. Que change-t-on ?

Correction : Les positions changent ; la phrase change de sens.

## Chapitre 6 — Attention
Défi : Position 1 peut-elle consulter 3 ? Calculer 0,25×2+0,75×6.

Correction : Non (futur) ; 5.

## Chapitre 7 — Transformer
Défi : Ordonner représentation, blocs, scores, probabilités.

Correction : Représentation → blocs → scores → probabilités.

## Chapitre 8 — Perte
Défi : La cible est dort. La perte diminue-t-elle quand sa probabilité passe de 0,25 à 0,75 ?

Correction : Oui : environ 1,39 à 0,29.

## Chapitre 9 — Gradient
Défi : Partir de w=8, perte=(w−3)², pas 0,1, pente 10. Nouveau w et perte ?

Correction : w=7, perte=16.

## Chapitre 10 — Génération
Défi : Pourquoi peut-on obtenir des textes différents avec le même contexte ?

Correction : Une stratégie de tirage pondéré peut sélectionner des tokens différents.

## Chapitre 11 — Assistant
Défi : Une conversation modifie-t-elle nécessairement les paramètres ?

Correction : Non ; les messages peuvent être transmis comme contexte.

## Chapitre 12 — Esprit critique
Défi : Une référence officielle plausible est-elle une preuve ?

Correction : Non ; vérifier existence, origine, date et contenu auprès de la source.

## Évaluation de sortie (10 points)
2 pts : distinguer entraînement et génération ; 2 pts : expliquer token et identifiant ; 2 pts : décrire attention causale et position ; 2 pts : expliquer répétition de la génération ; 2 pts : expliquer pourquoi vérifier une réponse. Attribuer 1 pt par élément correct pour chaque paire de notions ; ne pas exiger vocabulaire mathématique avancé.
