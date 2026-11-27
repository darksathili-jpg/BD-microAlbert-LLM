# Recette contractuelle
Statuts : PASS avec preuve, FAIL, NON TESTÉ, BLOQUÉ, ATTENTE VALIDATION. Interdiction de compter non testé comme pass.

| Gate | Critère | Preuve exigée |
|---|---|---|
| G0 | quatre références intactes, accès générateur réel et budget autorisé | SHA-256, journal préflight, sortie test si autorisée |
| G1 | 48 pages, 192 cases, couverture, crédits, dialogues complets | manifeste et test de structure |
| G2 | aucune erreur scientifique connue, exemples réversibles et exacts, masque causal | tests numériques + revue manuelle 48 pages |
| G3 | cohérence de chaque personnage, décor, action et expression | planche comparative, revue de chaque case |
| G4 | pilote 4 planches fini et accepté | PDF, PNG, captures à 100 %, décision explicite |
| G5 | bulles lisibles sans débordements, orthographe, impression réelle ou rendu taille réelle | journal page par page, captures ; distinguer impression physique et simulation |
| G6 | PDF complet, sources éditables, transcriptions et licences | inventaire, contrôle rendu toutes pages |
| G7 | lecteur et modules interactifs, accessibilité | tests unitaires/E2E Chromium, scans axe, revue clavier et mobile |
| G8 | destination autorisée, GitHub Pages accessible | URL, commit, réponse HTTP et visite navigateur |

Seuils : zéro défaut bloquant ou majeur ouvert. Bloquant = contenu absent, texte incorrect, schéma trompeur, référence altérée, site inutilisable. Majeur = incohérence visible de personnage, illisibilité, défaut fonctionnel ou accessibilité. Mineur = détail non bloquant consigné ; ne pas masquer. Une similarité d'image ne vaut pas validation humaine. G4 seul exige une nouvelle décision artistique si direction déjà validée ; toute modification de la direction exige arbitrage. G8 reste bloqué sans dépôt désigné.

Revue scientifique : cocher par page objectif, dialogue, exactitude, statut fictif, continuité et diagramme. Revue graphique : vérifier chaque case et chaque planche, puis impression/écran. Tenir un registre CSV ou JSON avec identifiant, test, résultat, preuve, date, correctif. Ne pas affirmer qu'une IA a remplacé une expertise indépendante.
