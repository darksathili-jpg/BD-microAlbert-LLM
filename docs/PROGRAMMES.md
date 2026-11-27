# Matrice de transposition (propositions, audit BO détaillé à effectuer)
Références : https://sti.eduscol.education.fr/textes/programme-denseignement-en-snt ; https://sti.eduscol.education.fr/textes-de-reference ; https://sti.eduscol.education.fr/textes/programme-de-la-specialite-numerique-et-sciences-informatiques-de-la-classe-de-premiere . Vérifier version applicable à la classe avant publication. LLM, BPE, attention et gradient sont des enrichissements, pas des attendus obligatoires de ces programmes.

| Niveau | Contexte de classe | Expérience et lien disciplinaire |
|---|---|---|
| SNT | Internet | question envoyée au serveur, distinguer paquets réseau et tokens |
| SNT | Web | comparer recherche documentaire et génération, vérifier une source |
| SNT | Réseaux sociaux | texte inventé mais plausible, biais, protection des données |
| SNT | Données structurées | table CSV token/ID, retrouver et reconstituer une phrase |
| SNT | Localisation, cartographie, mobilité | vérifier un itinéraire fictif sur une carte, distinguer LLM et calcul de trajet |
| SNT | Informatique embarquée et objets connectés | capteur simulé, mesure numérique vs texte généré |
| SNT | Photographie numérique | pixel RVB vs token textuel, image générée non preuve d'un événement |
| Première NSI | Types construits | listes et dictionnaires : encode/decode, fréquences |
| Première NSI | Algorithmique | parcours séquentiel, recherche de maximum, bigrammes |
| Première NSI | Interactions Web | requête simulée, JSON, aucune clé côté navigateur |
| Première NSI | Données en tables | corpus CSV synthétique, filtrage et séparation entraînement/validation |
| Terminale NSI | POO | classes Tokeniseur et MiniModele, tests |
| Terminale NSI | Structures de données | file pour tâches de génération, pile pour annulation UI (pas mécanisme interne du LLM) |
| Terminale NSI | Graphes | graphe de cooccurrences vs attention dirigée pondérée, distinctions explicites |
| Terminale NSI | Bases de données | SQLite : expériences, requêtes et provenance |
| Terminale NSI | Algorithmique | coût de l'attention dense quadratique en longueur, sans le présenter comme universel |

Tome 1 : Voyage au cœur d'un LLM (48 pages V1 à adapter, les sept thèmes SNT servent de décors et problèmes réels). Tome 2 : MicroAlbert construit un modèle de langage (listes, dictionnaires, bigrammes, tests, puis embeddings en ouverture). Tome 3 : MicroAlbert construit un mini-Transformer (attention, POO, architecture, entraînement et évaluation). Pas de nombre de pages imposé pour NSI avant plan éditorial. Fil rouge : « En NSI, quel langage de programmation utilise-t-on principalement ? » et missions variées ; ne pas forcer toutes les notions à utiliser la même phrase.
