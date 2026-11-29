# Socle scientifique commun
Sebastian Raschka, Build a Large Language Model (From Scratch), Manning, 2025 (pagination imprimée). Ch. 1 §1.3, 1.6 : entraînement, GPT ; ch. 2 §2.2–2.8 : tokenisation, IDs, BPE, fenêtres, embeddings, positions ; ch. 3 §3.3–3.6 : Q/K/V, attention causale ; ch. 4 §4.5–4.7 : blocs GPT, logits et génération ; ch. 5 §5.1–5.3 : perte, validation, entraînement, température et top-k ; ch. 7 §7.1–7.8 : adaptation aux instructions et évaluation. Ch. 6 : classification (extension facultative). Figures 1.8, 2.19, 4.15, 5.15 : références conceptuelles, ne pas copier graphiquement.
Code amont https://github.com/rasbt/LLMs-from-scratch (Apache-2.0 : vérifier licence au commit retenu, conserver notices et signaler modifications). PDF protégé, exclu de Git. Les exemples de cette archive sont originaux et simplifiés, pas les résultats d'un GPT réel. L'architecture GPT-2 n'est pas universelle. Un modèle de langage n'est pas un moteur de recherche ; une application peut lui fournir des outils et un contexte externe.

## Invariants
- Vocabulaire stable, IDs entiers, espaces et accents conservés lors d'un aller-retour sur le domaine choisi. Les valeurs de tokeniseurs réels doivent venir d'un appel réel identifié (version, encodage).
- Embedding initial = table de vecteurs ; position selon architecture ; représentations contextualisées distinctes.
- Attention causale : aucun accès aux positions futures ; softmax des scores masqués, somme des poids = 1 hors dropout, somme pondérée des V. Ne pas assimiler poids à explication causale humaine.
- Sortie = logits, softmax = probabilités de tokens, non probabilités de vérité ; génération avec paramètres fixes et contexte étendu jusqu'à arrêt. Préentraînement par cibles décalées ; gradient modifie paramètres pendant entraînement uniquement dans l'expérience.
- SFT adapte le modèle à des exemples d'instructions/réponses, n'est pas à lui seul l'ensemble du post-entraînement. Pas de prétention sur les modèles propriétaires.

## Fil rouge exécutable

P09 montre l’apprentissage sur un corpus inventé. P10–P12 montrent une mesure GPT-2 avec `tiktoken` 0.12.0. Chaque enregistrement de `tokenisation_gpt2` relie position, octets et identifiant ; la question est exactement reconstruite à partir de ses 21 tokens. Le dernier rapprochement entre « ␠ut » et « il » est issu des règles apprises déjà fournies par GPT-2. L’entrée est pré-découpée avant les fusions, et « ise » reste un token distinct. Les vecteurs et les exemples d’attention ou de probabilités sont illustratifs.

Pour P38–P40, `science/generation_complete.py` tokenise cinq réponses fictives avec GPT-2, calcule les fréquences des continuations compatibles avec le préfixe généré et choisit un token à la fois. La réponse part d’une chaîne vide, puis le token de fin déclenche l’arrêt sans être affiché. Les cinq textes ont été écrits à l’avance ; il s’agit d’une démonstration de sélection autorégressive sur corpus conditionnel, ni d’un apprentissage Transformer ni d’une mesure des probabilités de GPT-2. La question est fixe pour ce corpus. Les calculs et les étapes sont utilisés directement par les calques.

```sh
python 08_audit/trace_scientifique.py
python 08_audit/test_mutations.py
```

Vérifications privées dans l’édition Manning 2025, ch. 2 §2.2–2.5 pour le découpage et l’aller-retour token/ID et ch. 3 pour le masque causal. Aucun texte ni fichier du livre ne figure dans la trace.
