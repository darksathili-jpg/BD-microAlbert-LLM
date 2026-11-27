# Référentiel scientifique et pédagogique
Public SNT : distinguer données, algorithmes et représentation ; lire des nombres, des proportions, des graphiques et une boucle de répétition. Le contenu IA est un enrichissement du programme en vigueur, pas une affirmation que Q/K/V ou gradient sont exigibles. La révision SNT annoncée vise la rentrée 2027 (consultation 27/11/2026).

Modèle étudié : Transformer décodeur causal autorégressif. Un tokeniseur encode du texte en IDs ; embedding via table de paramètres ; position selon architecture ; blocs avec attention causale et autres transformations ; projection en logits ; softmax ; sélection ; ajout au contexte et répétition. Entraînement : prédiction du token cible, perte de type entropie croisée, gradient calculé par rétropropagation et mise à jour par optimiseur. Inférence standard sans modification des poids. Le post-entraînement peut utiliser exemples supervisés, préférences ou autres méthodes. Un assistant peut ajouter contexte et outils ; ne pas les confondre avec les poids. Aucun lien nécessaire entre probabilité et vérité.

Exemples JSON : fictifs, sauf opérations arithmétiques vérifiables. La segmentation pédagogique doit rester réversible ; un véritable tokeniseur local (si intégré) doit être nommé, versionné, licencié et ses sorties calculées réellement. L'attention illustrative se limite à des positions antérieures ou égales à la position requête. Le poids d'attention seul n'explique pas une décision. Aucun calcul de gradient d'un vrai LLM n'est revendiqué dans la parabole.

Sources à consulter pour la revue de production (liens de référence, pas de reproduction) :
- Ministère, révision SNT : https://www.education.gouv.fr/le-conseil-superieur-des-programmes/revision-du-programme-de-sciences-numeriques-et-technologie-snt-de-seconde-505738
- Éduscol, programmes et ressources SNT : https://eduscol.education.gouv.fr/5841/programmes-et-ressources-en-sciences-numeriques-et-technologie-voie-gt
- Vaswani et al., Attention Is All You Need (2017) : https://arxiv.org/abs/1706.03762 (architecture historique, pas description de tous les GPT modernes).
- Hugging Face, causal language modeling : https://huggingface.co/docs/transformers/v4.40.0/tasks/language_modeling
- Hugging Face, génération : https://huggingface.co/docs/transformers/v4.37.2/llm_tutorial
- Ouyang et al., Training language models to follow instructions with human feedback (2022) : https://arxiv.org/abs/2203.02155
- OpenAI, génération d'images : https://developers.openai.com/api/docs/guides/tools-image-generation (vérifier capacité réelle de l'environnement).
