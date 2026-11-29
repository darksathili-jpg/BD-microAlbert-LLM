# Guide enseignant V1
Séances proposées : 3 × 55 minutes (chapitres 1–4, 5–8, 9–12), lecture en binômes et défis. Adapter le rythme ; une séance unique nécessite une sélection. Pas de calcul différentiel obligatoire. Les réponses sont à réserver à l’enseignant.

## Chapitre 1 — Découverte
Défi : Expliquer la différence entre interface et modèle.

Correction : L’interface recueille et affiche ; le modèle calcule des prédictions.

## Chapitre 2 — Corpus
Défi : après « En NSI, on utilise principalement le langage », quatre extraits fictifs continuent par Python, Python, Python et Java. Donner les fréquences des deux continuations.

Correction : Python : 3/4 = 75 % ; Java : 1/4 = 25 %. Fréquences observées dans un corpus fictif, pas probabilités mesurées sur un LLM.

## Chapitre 3 — Tokens et fusions BPE

Défi : compter les paires du corpus fictif de P09, puis repérer où GPT-2 découpe « programmation » dans la question. Décoder les 21 identifiants en gardant les deux tirets.

Correction : a + b apparaît deux fois et a + c une fois. La mesure GPT-2 fournit ␠program | m | ation et deux occurrences du tiret d’identifiant 12. ␠ signale l’espace initial. Les octets, identifiants et positions sont dans `tokenisation_gpt2`.

## Chapitre 4 — Vecteurs

Défi : sur la grille fictive, « En » (1 ; 2), « ␠NS » (2 ; 2) et « , » (8 ; 1). Quel point est le plus proche de « En » ?

Correction : « ␠NS ». Les coordonnées illustratives ne sont pas des paramètres GPT-2.

## Chapitre 5 — Positions

Défi : échanger « ␠lang » et « ␠program » dans la liste déjà segmentée. Que change-t-on ?

Correction : les positions 6 et 9 s’échangent. Les identifiants des deux cartes restent les mêmes.

## Chapitre 6 — Attention
Défi : Position 1 peut-elle consulter 3 ? Exécuter `python science/attention_liee.py` et observer les deux poids calculés et le vecteur résultant de la somme pondérée.

Correction : non (futur). Pour la position 1, les scores sont 1 et 2, les poids environ 0,2689 et 0,7311 ; le vecteur résultat est environ (1,7311 ; 2,7311). Les paramètres sont fictifs.

## Chapitre 7 — Transformer
Défi : Ordonner représentation, blocs, scores, probabilités.

Correction : Représentation → blocs → scores → probabilités.

## Chapitre 8 — Perte
Défi : exécuter `python -m science.entrainement_lie`. Quelle est la cible après « En␠NS » ? Comment varie sa perte après le premier réglage ?

Correction : I (ID 40) ; la perte passe environ de 0,933 à 0,508. ␠ indique un espace.

## Chapitre 9 — Gradient
Défi : lire la trace de `python -m science.entrainement_lie`. Partir de w = −0,5, gradient ≈ −2,263, pas 0,1. Quel est le nouveau poids ?

Correction : environ −0,2737. Après cinq mises à jour, p(I) ≈ 86,57 %, perte ≈ 0,1442. Un seul poids de sortie est entraîné.

## Chapitre 10 — Génération
Défi : exécuter `python science/generation_complete.py`. Observer la réponse vide, les distributions, la sélection successive des tokens GPT-2 et l’arrêt par token de fin. Pourquoi un tirage pondéré pourrait-il donner un autre début ?

Correction : une stratégie de tirage pondéré peut sélectionner des tokens différents. Le jeu utilise cinq réponses fictives déjà écrites et leurs fréquences conditionnelles ; il ne constitue pas un Transformer.

## Chapitre 11 — Assistant
Défi : exécuter `python -m science.post_entrainement`. Distinguer instruction, réponse de référence et masque de perte. Pourquoi le masque de perte ne cache-t-il pas la consigne au modèle ? Une conversation modifie-t-elle nécessairement ses paramètres ?

Correction : la consigne reste dans le contexte ; sa contribution directe à la perte est ignorée dans cette variante. Une conversation peut changer le contexte sans modifier les paramètres. La paire de préférences A/B est fictive, pas une exécution RLHF ou DPO.

## Chapitre 12 — Esprit critique
Défi : Une référence officielle plausible est-elle une preuve ?

Correction : Non ; vérifier existence, origine, date et contenu auprès de la source. Pour la question NSI, consulter https://www.education.gouv.fr/reussir-au-lycee/la-specialite-numerique-et-sciences-informatiques-au-bac-325448.

## Évaluation de sortie (10 points)
2 pts : distinguer entraînement et génération ; 2 pts : expliquer token et identifiant ; 2 pts : décrire attention causale et position ; 2 pts : expliquer répétition de la génération ; 2 pts : expliquer pourquoi vérifier une réponse. Attribuer 1 pt par élément correct pour chaque paire de notions ; ne pas exiger vocabulaire mathématique avancé.

## Niveau SNT et ancrage dans les thèmes

Référentiel officiel : https://sti.eduscol.education.fr/textes/programme-denseignement-en-snt . Liens dans la BD : Internet (P02, client/serveur), Web (P44/P46, recherche et vérification), réseaux sociaux (P45), données structurées (P11, table de correspondance), localisation et cartographie (P14/P16, analogie de coordonnées, sans prétendre traiter de géolocalisation), informatique embarquée et objets connectés (P23, analogie de lissage des mesures), photographie numérique (P06, pixels et données personnelles). L’album est un enrichissement transversal, pas un cours exhaustif des sept thèmes. Les matrices, logarithmes, softmax et dérivées sont facultatifs en seconde : l’élève doit savoir lire les résultats et expliquer le mécanisme, pas démontrer les formules. Prolongements de programmation et de calcul pour la NSI à construire séparément.
