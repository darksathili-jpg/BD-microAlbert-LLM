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

## Mini-chaîne numérique P22–P27

`science/attention_liee.py` reprend les deux premiers tokens mesurés de la question et la table d’embeddings fictifs de P13–P16. Elle ajoute deux vecteurs de position, calcule Q/K/V par projections linéaires, masque le futur, applique la softmax et combine les valeurs. Elle ajoute ensuite une connexion résiduelle et projette sur un vocabulaire de sortie jouet de deux tokens (`I`, `,`). Les paramètres sont inventés, non entraînés ; la normalisation, le réseau de neurones et les autres blocs ne sont pas simulés. La sortie concerne seulement le préfixe `En NS`, pas la question complète. Le calcul de P38–P40 est un autre modèle pédagogique, par fréquences, et ne réutilise pas ces logits. Le code et les tests dérivent les calques ; les nombres affichés sont arrondis pour la lecture.

## Entraînement lié P29–P36

`python -m science.entrainement_lie` reprend exactement le vecteur résiduel et les deux candidats de P27. Pour illustrer l’entraînement, le poids Wsortie[0][0] est réinitialisé à −0,5 ; les autres paramètres restent figés. La cible I est réellement le token de position 2 de la question. La perte est −ln(p(I)), le gradient analytique est h0 × (p(I) − 1). Cinq mises à jour de pas 0,1 sont effectuées ; le test compare aussi le gradient à une différence finie. Ce n’est pas un entraînement complet de GPT-2 ni la simulation de génération P38. Les anciens champs loss_values, gradient et training_distribution restent des exemples historiques autonomes, non utilisés dans les calques P29–P36.

## P41–P48 — Assistant et esprit critique

Référence complémentaire : https://github.com/rasbt/LLMs-from-scratch (chapitre 7 et complément DPO) ; https://www.manning.com/preview/build-a-large-language-model-from-scratch/chapter-7. `python -m science.post_entrainement` encode séparément consigne, séparateur et réponse à des fins pédagogiques ; ajoute le token de fin et décale entrées/cibles. Le masque de perte ignore les cibles de la consigne et du séparateur, variante possible du SFT, distincte du masque causal. Le sous-problème optimise un score pour le premier token de réponse, avec deux candidats seulement ; il ne simule ni un Transformer ni un SFT complet. La paire de préférences A/B est écrite à la main : aucun RLHF ni DPO n'est exécuté. Le contexte d'une conversation peut évoluer sans mise à jour des paramètres. Source de vérification de l'exemple NSI : https://www.education.gouv.fr/reussir-au-lycee/la-specialite-numerique-et-sciences-informatiques-au-bac-325448 (présentation ministérielle, consultée le 29 novembre 2026). Ne pas imiter une interface ou une source institutionnelle réelle dans la fiction.
