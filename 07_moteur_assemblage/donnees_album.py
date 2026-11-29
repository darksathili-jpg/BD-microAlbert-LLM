"""Contenu éditable des calques scientifiques du tome SNT hors pilote."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from science.generation_complete import replay, FIN
from science.attention_liee import trace as trace_attention
from science.entrainement_lie import apprentissage
from science.post_entrainement import experience as experience_sft

PHOTO_FICTIVE = [
    [(180, 201, 218), (167, 195, 215), (149, 180, 207)],
    [(178, 190, 191), (222, 220, 208), (211, 213, 204)],
    [(158, 153, 132), (195, 180, 158), (235, 219, 195)],
]


def nombre(value, precision=8):
    """Écrire un nombre en notation décimale française sans zéros superflus."""
    return format(value, f".{precision}g").replace(".", ",")


def symbole(texte):
    return texte.replace(" ", "␠")


def groupes(valeurs, taille=7):
    return ["  |  ".join(valeurs[i:i + taille]) for i in range(0, len(valeurs), taille)]


def etiquettes_probabilites(distribution):
    return [
        f"{symbole(token)} : {nombre(probabilite * 100)} %"
        for token, probabilite in distribution.items()
    ]


def lignes_calque(case_id, exemples):
    """Retourner les lignes d’un calque, dans l’ordre de lecture."""
    if case_id == "P02C2":
        return [
            "Client → requête par Internet → serveur",
            "Le serveur prépare le contexte et lance le modèle",
            "Paquets réseau ≠ tokens du texte",
        ]

    if case_id == "P06C2":
        rgb = ", ".join(map(str, PHOTO_FICTIVE[1][1]))
        return [
            "Photo fictive · zone agrandie",
            f"Pixel central : rouge, vert, bleu = ({rgb})",
            "Une photo est une grille de pixels.",
        ]

    if case_id in {"P07C1", "P07C4", "P08C3"}:
        corpus = exemples["corpus_pedagogique"]
        prefix = corpus["prefix"]
        cible = corpus["cible"]
        if case_id == "P07C1":
            return ["Extrait fictif du corpus", prefix + " [ ? ]"]
        if case_id == "P07C4":
            return ["Cible observée dans cet extrait fictif",
                    prefix + " → " + symbole(cible), "␠ représente un espace."]
        cartes = exemples["toy_corpus_continuations"]
        total = len(cartes)
        return [
            "Petit corpus fictif",
            prefix + " …",
            "  |  ".join(symbole(carte) for carte in cartes),
            "  |  ".join(
                f"{symbole(token)} : {cartes.count(token)}/{total} = {nombre(100 * cartes.count(token) / total)} %"
                for token in (cible, corpus["alternative"])
            ),
        ]

    if case_id in {"P13C3", "P14C3", "P15C3", "P16C3", "P17C2", "P18C3", "P19C2", "P21C3", "P24C3"}:
        return _cartes_gpt2(case_id, exemples)

    if case_id in {"P22C1", "P22C3", "P23C3", "P26C4", "P27C3"}:
        t = trace_attention(exemples)
        def vect(row):
            return "(" + " ; ".join(nombre(round(value, 4)) for value in row) + ")"
        if case_id == "P22C1":
            return ["Mini-chaîne fictive · positions 0 et 1",
                    *[f"{symbole(token['texte'])} : {vect(t['embeddings'][i])} + {vect(t['positions'][i])} = {vect(t['x'][i])}"
                      for i, token in enumerate(t["tokens"])]]
        if case_id == "P22C3":
            return ["Paramètres fictifs · Q, K, V",
                    *[f"{symbole(token['texte'])} : Q {vect(t['q'][i])} K {vect(t['k'][i])} V {vect(t['v'][i])}"
                      for i, token in enumerate(t["tokens"])],
                    "Scores de ␠NS : " + vect(t["scores"][1])]
        if case_id == "P23C3":
            return ["Poids de ␠NS (arrondis) : " + vect(t["poids"][1]),
                    "Somme des V pondérés",
                    " + ".join(f"{nombre(round(w,4))} × {vect(v)}" for w,v in zip(t["poids"][1],t["v"])),
                    "≈ " + vect(t["contexte"][1])]
        if case_id == "P26C4":
            return ["Mini-chaîne : ajout résiduel",
                    vect(t["x"][1]) + " + " + vect(t["contexte"][1]) + " ≈ " + vect(t["residu"][1]),
                    "Norm. et réseau de neurones non simulés"]
        return ["Suite de « En␠NS » · vocabulaire jouet",
                *[f"{symbole(c['texte'])} : score {nombre(round(l,4))} ; {nombre(round(100*pr,2))} %"
                  for c,l,pr in zip(t["candidats"],t["logits"],t["probabilites"])],
                "Pas une prédiction de GPT-2"]

    if case_id in {"P29C3", "P30C3", "P33C3", "P34C3", "P35C3"}:
        t = apprentissage(exemples)
        states = t["states"]
        first = states[0]
        def fmt(x):
            return nombre(round(x, 4))
        if case_id == "P29C3":
            return ["Mini-chaîne · départ alternatif w = " + fmt(first["w"]),
                    "Préfixe : " + symbole(t["prefix"]) + " · cible : I",
                    " | ".join(etiquettes_probabilites({
                        c["texte"]: round(pr, 4) for c, pr in zip(t["candidats"], first["probabilites"])}))]
        if case_id == "P30C3":
            return ["Perte = −ln(probabilité de I)",
                    *[f"−ln({fmt(s['probabilites'][0])}) ≈ {fmt(s['loss'])}"
                      for s in states[:2]]]
        if case_id == "P33C3":
            return ["Un seul poids entraînable",
                    f"Score de I = {fmt(t['representation'][0])} × w (arrondi)",
                    "Score de la virgule fixe : " + fmt(first["logits"][1])]
        if case_id == "P34C3":
            return ["Gradient initial de la perte",
                    f"≈ {fmt(first['gradient'])} ; négatif",
                    "Augmenter légèrement w pour réduire la perte"]
        return ["Pas : " + fmt(t["eta"]) + " · valeurs arrondies",
                "Tour | w | p(I) | perte",
                *[f"{s['iteration']} | {fmt(s['w'])} | {fmt(100*s['probabilites'][0])} % | {fmt(s['loss'])}"
                  for s in (states[0], states[1], states[2], states[-1])]]

    if case_id == "P31C3":
        pertes = exemples["mean_loss_example"]
        somme = " + ".join(nombre(p) for p in pertes["values"])
        return ["Moyenne de pertes fictives",
                f"({somme}) / {len(pertes['values'])} = {nombre(pertes['mean'])}"]

    if case_id in {"P38C3", "P39C3", "P40C3"}:
        steps, answer = replay(exemples["generation_fixture"])
        if case_id == "P38C3":
            step = steps[0]
            return ["Jeu de fréquences · réponse vide",
                    " | ".join(etiquettes_probabilites(step["distribution"])),
                    f"Choix : {symbole(step['selected'])} (ID {step['selected_id']})"]
        if case_id == "P39C3":
            step = next(x for x in steps if x["prefix"] == exemples["corpus_pedagogique"]["prefix"])
            labels = [symbole(x["selected"]) for x in steps if x["selected"] != FIN]
            return ["Tous les tokens choisis · dans l’ordre",
                    *groupes(labels, 6),
                    "Choix après le préfixe NSI :",
                    " | ".join(etiquettes_probabilites(step["distribution"])),
                    "␠ = espace"]
        return ["Arrêt de la simulation après la sélection de [FIN]",
                f"Token de fin GPT-2 : {steps[-1]['selected_id']}",
                "Le token de fin n’est pas affiché dans la réponse."]

    if case_id == "P41C4":
        return ["Préentraînement : prédire les tokens suivants",
                "SFT : exemples consigne-réponse",
                "Génération : paramètres fixes"]

    if case_id in {"P42C1", "P42C3", "P43C1", "P43C3", "P44C3", "P46C1"}:
        cfg = exemples["post_entrainement"]
        if case_id == "P42C1":
            return ["Consigne : " + cfg["instruction"], "Réponse de référence : " + cfg["reponse"]]
        if case_id == "P42C3":
            t = experience_sft(exemples)
            return ["Masque de perte : consigne 0 · réponse 1",
                    "La consigne reste dans le contexte",
                    f"Premier token cible : {t['first_target']} (ID {t['first_target_id']})",
                    f"Mini-calcul à deux candidats : {nombre(round(100*t['states'][0]['p'],2))} → {nombre(round(100*t['states'][-1]['p'],2))} %",
                    "Un seul score ajusté, pas un LLM entraîné"]
        if case_id == "P43C1":
            return ["A : " + cfg["reponse"], "B (exemple erroné) : " + cfg["alternative"]]
        if case_id == "P43C3":
            return ["Même question · deux réponses", "A préférée à B",
                    "Signal d’apprentissage, pas garantie de vérité"]
        if case_id == "P44C3":
            return ["Historique + nouvelle question + outil éventuel",
                    "→ contexte → modèle → réponse",
                    "Les paramètres restent fixes pendant la génération"]
        return ["Source : education.gouv.fr",
                "La spécialité Numérique et sciences informatiques au bac",
                "Python est généralement utilisé en NSI"]

    if case_id == "P45C3":
        return [
            "Publication fictive · certificat inventé",
            "« Le langage Zorblang est obligatoire en NSI. »",
            "Exemple inventé",
        ]

    if case_id == "P47C3":
        return [
            "Texte → tokens et identifiants → vecteurs et positions",
            "Blocs → scores → softmax → sélection",
            "Ajouter le token choisi au contexte → recommencer",
            "Condition d’arrêt → décodage du texte",
        ]

    return []


def _cartes_gpt2(case_id, exemples):
    tokens = exemples["tokenisation_gpt2"]["tokens"]
    etiquettes = [symbole(token["texte"]) for token in tokens]

    if case_id == "P13C3":
        premier = tokens[0]
        x, y = exemples["question_embeddings_2d"][premier["texte"]]
        return [
            "Identifiant GPT-2 → vecteur d’illustration",
            f"« {etiquettes[0]} » → {premier['id']} → ({nombre(x)} ; {nombre(y)})",
            "Coordonnées fictives",
        ]

    if case_id in {"P14C3", "P16C3"}:
        points = exemples["question_embeddings_2d"]
        legendes = [
            f"« {symbole(token)} » : ({nombre(x)} ; {nombre(y)})"
            for token, (x, y) in points.items()
        ]
        if case_id == "P14C3":
            return ["Carte de vecteurs fictifs · ␠ = espace", "   ".join(legendes)]
        x1 = points[tokens[0]["texte"]][0]
        x2 = points[tokens[1]["texte"]][0]
        return [
            f"Écart horizontal « {etiquettes[0]} » → « {etiquettes[1]} »",
            f"{nombre(x2)} − {nombre(x1)} = {nombre(x2 - x1)} unité",
        ]

    if case_id == "P15C3":
        virgule = next(token for token in tokens if token["texte"] == ",")
        return [
            "Deux contextes précédant la même virgule",
            f"« En NSI » + « , » → virgule : {virgule['id']}",
            f"« En seconde » + « , » → virgule : {virgule['id']}",
            "Même vecteur de départ.",
        ]

    if case_id in {"P17C2", "P19C2"}:
        permutation = exemples["question_permutation"]
        gauche, droite = permutation["positions_echangees"]
        if case_id == "P17C2":
            etiquettes_apres = etiquettes.copy()
            etiquettes_apres[gauche], etiquettes_apres[droite] = etiquettes[droite], etiquettes[gauche]
            return [
                "Ordre GPT-2 · ␠ = espace",
                *groupes(etiquettes),
                f"Après échange des unités {gauche} et {droite}",
                *groupes(etiquettes_apres),
            ]
        identifiants_apres = permutation["ids_permutes"]
        return [
            f"Positions comparées : {gauche} puis {droite}",
            f"Avant et après remise en place : {tokens[gauche]['id']} | {tokens[droite]['id']}",
            f"Après échange : {identifiants_apres[gauche]} | {identifiants_apres[droite]}",
        ]

    if case_id == "P18C3":
        lignes = ["Positions du train et identifiants GPT-2"]
        for debut in range(0, len(tokens), 7):
            groupe = tokens[debut:debut + 7]
            lignes.extend([
                "Pos. : " + "  |  ".join(str(token["position"]).rjust(5) for token in groupe),
                "ID    : " + "  |  ".join(str(token["id"]).rjust(5) for token in groupe),
            ])
        return lignes

    if case_id == "P21C3":
        relation = exemples["question_liens_causaux"]
        requete = relation["requete"]
        cle = relation["cle_precedente"]
        a, b = f"{requete} « {etiquettes[requete]} »", f"{cle} « {etiquettes[cle]} »"
        return [
            "Exemples de liens permis ou masqués",
            f"{a} → {b} : permis",
            f"{requete} → {requete} : permis",
            f"{b} → {a} : masqué",
        ]

    matrice = exemples["causal_mask"]
    return [
        "Lignes : requêtes · colonnes : clés",
        "Colonnes : " + "  |  ".join(f"{i} « {etiquette} »" for i, etiquette in enumerate(etiquettes[:len(matrice)])),
        *[f"{i} : " + "  |  ".join(map(str, rang)) for i, rang in enumerate(matrice)],
        "1 = permis · 0 = masqué",
    ]


def geometrie_calque(case_id, exemples):
    """Retourner les données à tracer en SVG, lorsque le schéma en a besoin."""
    if case_id == "P06C2":
        return {"type": "pixels_rvb", "pixels": PHOTO_FICTIVE, "pixel_central": (1, 1)}

    if case_id in {"P14C3", "P16C3"}:
        return {
            "type": "carte_xy",
            "points": [
                (symbole(token), x, y)
                for token, (x, y) in exemples["question_embeddings_2d"].items()
            ],
        }

    if case_id == "P33C3":
        cible = exemples["gradient"]["target"]
        return {
            "type": "parabole",
            "points": [(cible + i / 4, (i / 4)**2) for i in range(-12, 13)],
            "minimum": (cible, 0),
        }

    return None
