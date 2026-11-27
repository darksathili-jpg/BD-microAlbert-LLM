# Revue scientifique et pédagogique du pilote V2

Vérification du 27 novembre 2026 sur les planches et la transcription du pilote récupéré. Le contrôle scientifique automatisé de la V1 donne 10/10. Il vérifie également l’intégrité des quatre images originales et la structure des 48 planches. Les données de référence sont dans `03_referentiel_scientifique/exemples.json`.

| Page | Contrôle et résultat |
| --- | --- |
| 9 | La distinction entre caractère, mot et token est juste. Le choix de segmentation dépend du tokeniseur. Le robot représente le programme. |
| 10 | Les dix éléments du JSON reconstruisent exactement la chaîne, caractères et espaces compris. Le signe ␠ représente U+0020. Le découpage est explicitement présenté comme pédagogique et fictif. |
| 11 | Le vocabulaire de démonstration est injectif. Chaque identifiant est une étiquette et sa grandeur ne mesure pas la similarité des tokens. |
| 12 | Les chaînes et identifiants correspondent dans les deux sens pour les exemples proposés. Le découpage et l’entrée dans le modèle sont deux étapes distinctes. |

Les formulations sur la restitution exacte et la conservation des espaces valent pour cette simulation et pour les tokeniseurs effectivement réversibles sur l’entrée traitée. Des tokeniseurs réels normalisent ou filtrent des caractères. Dans les activités, demander de recoller les dix cartes, puis d’encoder et décoder un nouvel exemple à partir du même dictionnaire. Cette activité fait manipuler une représentation discrète et fournit un résultat contrôlable.

## Sources

- SNT. Éduscol présente le programme en vigueur et les sept thèmes. Pour le tome 1, l’activité pilote s’ancre dans « les données structurées et leur traitement ». La tokenisation des LLM constitue un enrichissement. Les autres contextes à placer dans l’album sont Internet, le Web, les réseaux sociaux, la localisation/cartographie/mobilité, l’informatique embarquée et les objets connectés, et la photographie numérique. [Programme et ressources Éduscol](https://eduscol.education.gouv.fr/5841/programmes-et-ressources-en-sciences-numeriques-et-technologie-voie-gt)
- La saisine ministérielle vise une évolution de la SNT à la rentrée 2027. Le statut de ce chantier est distinct du programme présenté comme en vigueur. [Révision du programme SNT](https://www.education.gouv.fr/le-conseil-superieur-des-programmes/revision-du-programme-de-sciences-numeriques-et-technologie-snt-de-seconde-505738)
- Première NSI. Les chaînes, tableaux, dictionnaires, fonctions et boucles se prêtent à une mise en œuvre du vocabulaire et d’un modèle probabiliste simple. Terminale NSI. Modularité, structures de données, programmation objet et graphes peuvent structurer le mini-Transformer. L’attention, l’apprentissage et le Transformer restent des approfondissements. Éduscol identifie les BO spéciaux du 22 janvier 2019 et du 25 juillet 2019 comme programmes en vigueur. [Programmes de NSI, Éduscol](https://eduscol.education.gouv.fr/5823/programmes-et-ressources-en-numerique-et-sciences-informatiques-voie-g)
- Sebastian Raschka, *Build a Large Language Model (From Scratch)*, chapitre 2. Le carnet distingue découpage du texte, dictionnaire d’identifiants, encodage, décodage et BPE de GPT-2. Les exemples du pilote utilisent leurs propres données fictives et aucun texte ou code du livre n’est reproduit. La licence du dépôt d’accompagnement est Apache 2.0. Aucun PDF commercial n’a été identifié parmi les fichiers accessibles. [Carnet du chapitre 2](https://github.com/rasbt/LLMs-from-scratch/blob/main/ch02/01_main-chapter-code/ch02.ipynb) [Licence du dépôt](https://github.com/rasbt/LLMs-from-scratch/blob/main/LICENSE.txt)
