"""Dériver les exemples de l’album des unités et identifiants GPT-2 exécutés."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def json_text(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def label(token):
    return token["texte"].replace(" ", "␠")


def derive(examples, pages):
    source = examples["tokenisation_gpt2"]
    tokens = source["tokens"]
    if source["nombre_tokens"] != len(tokens) or list(range(len(tokens))) != [
        token["position"] for token in tokens
    ]:
        raise ValueError("Positions et nombre de tokens GPT-2 incohérents.")
    if source["texte_original"] != "".join(token["texte"] for token in tokens):
        raise ValueError("Les textes des unités ne reconstituent pas la question.")

    first, second, third, fourth = tokens[:4]
    anchors = [first, second, fourth]
    coords = [(1, 2), (2, 2), (8, 1)]
    examples["question_embeddings_2d"] = {
        token["texte"]: list(vector) for token, vector in zip(anchors, coords)
    }
    # Scène P17, échanger les premiers fragments de « langage » et
    # « programmation » pour montrer le rôle de l’ordre des unités.
    later = next(token for token in tokens if token["texte"] == " lang")
    swap = next(token for token in tokens if token["texte"] == " program")
    left, right = later["position"], swap["position"]
    permuted = tokens.copy()
    permuted[left], permuted[right] = permuted[right], permuted[left]
    shown_excerpt = "".join(
        token["texte"] for token in permuted[left - 2:right + 3]
    ).strip()
    examples["question_permutation"] = {
        "positions_echangees": [left, right],
        "ids_permutes": [token["id"] for token in permuted],
        "texte_permute": "".join(token["texte"] for token in permuted),
    }
    examples["question_liens_causaux"] = {
        "requete": left,
        "cle_precedente": second["position"],
        "requete_inverse_masquee": True,
    }

    a, b, c, d = map(label, (first, second, third, fourth))
    t, u = map(label, (later, swap))
    first_id = first["id"]
    last = tokens[-1]["position"]
    count = len(tokens)
    points = ", ".join(
        f"« {label(token)} » en ({x} ; {y})"
        for token, (x, y) in zip(anchors, coords)
    )
    settings = {18: f"Train des {count} positions GPT-2 numérotées de 0 à {last}"}
    edits = {
        "P13C1": {"text": f"Notre carte « {a} » porte l’identifiant GPT-2 {first_id}. Dans un modèle, cet identifiant permet de trouver son vecteur."},
        "P13C3": {
            "text": f"On dessine ici un vecteur fictif pour « {a} » : (1 ; 2). En pratique, les vecteurs ont souvent bien plus de composantes.",
            "overlay": "Extrait d’une table fictive. Identifiant du token tiré de tokenisation_gpt2.tokens et coordonnées de question_embeddings_2d. Préciser que les coordonnées ne sont pas des poids de GPT-2.",
        },
        "P14C1": {"text": f"Plaçons trois tokens de la question : {points}."},
        "P14C2": {"text": f"Sur cette grille, « {a} » est près de « {b} ». C’est comme lire les coordonnées d’un point sur une carte."},
        "P15C2": {
            "text": f"Dans notre exemple, la virgule porte l’identifiant GPT-2 {fourth['id']} dans les deux débuts. Le vecteur de départ est le même.",
        },
        "P15C3": {
            "overlay": "Comparer les préfixes « En NSI, » et « En seconde, ». Marquer le même identifiant GPT-2 pour la virgule (lu dans tokenisation_gpt2.tokens). Mettre en évidence les contextes antérieurs différents. Aucun vecteur contextualisé calculé.",
        },
        "P16C1": {"text": f"Quel écart horizontal sépare « {a} » et « {b} » sur notre carte ?"},
        "P16C3": {
            "text": f"Et la virgule est plus loin de « {a} » sur notre carte.",
            "overlay": f"Réutiliser la carte question_embeddings_2d. Calculer l’écart horizontal entre « {a} » et « {b} » en soustrayant les abscisses.",
        },
        "P17C1": {"text": f"Dans ta question, « {t} » passe avant « {u} ». Ce sont deux fragments de mots."},
        "P17C2": {
            "text": f"Si on échange ces deux cartes, on lit « {shown_excerpt}… ». L’ordre compte !",
            "overlay": "Afficher tokenisation_gpt2.tokens dans l’ordre puis la permutation de question_permutation. Montrer les deux fragments qui changent de place. ␠ rend les espaces visibles. La permutation manipule les cartes déjà tokenisées.",
        },
        "P18C1": {"text": f"« {a} » occupe la place 0. « {b} » la place 1, « {c} » la place 2 et « {d} » la place 3."},
        "P18C2": {"text": f"La place de « {a} » est 0, mais son identifiant est {first_id}."},
        "P18C3": {
            "overlay": f"Dériver les deux lignes des champs position et id de tokenisation_gpt2.tokens. La dernière position est {last}. Un identifiant peut se répéter à des positions distinctes.",
        },
        "P18C4": {"text": f"Ce train montre les {count} positions de notre question."},
        "P19C1": {"text": f"Dans notre jeu, « {t} » et « {u} » gardent leurs identifiants quand on échange les cartes."},
        "P19C2": {
            "text": f"Leurs positions {left} et {right} s’échangent. Remettons les cartes en ordre pour la suite.",
            "overlay": "Comparer les deux cases source de question_permutation. Montrer leurs identifiants GPT-2 aux positions initiales, après échange et après restauration. Ne pas retokeniser le texte permuté pour illustrer ce jeu.",
        },
        "P21C2": {"text": f"Dans ma question, « {t} » vient après « {b} ». Cette position peut donc consulter celle de « {b} »."},
        "P21C3": {
            "text": f"« {b} » arrive plus tôt. Sa position ne peut pas consulter celle de « {t} ».",
            "overlay": "Utiliser tokenisation_gpt2.tokens et question_liens_causaux. Montrer les liens autorisés de la requête vers la clé précédente choisie et vers elle-même, ainsi que le lien inverse masqué. Le schéma ne montre pas des poids d’attention mesurés.",
        },
        "P24C3": {
            "text": f"« {d} » est en position 3. Sa requête peut consulter 0, 1, 2 et 3.",
            "overlay": "Extrait des quatre premières cartes de tokenisation_gpt2.tokens. Matrice causale 4×4 tirée de causal_mask : lignes = positions des requêtes, colonnes = positions des clés, 1 autorisé, 0 masqué.",
        },
    }
    for page in pages[12:]:
        if page["page"] in settings:
            old = page["setting"]
            page["setting"] = settings[page["page"]]
            for panel in page["panels"]:
                panel["action"] = panel["action"].replace(old, page["setting"])
        for panel in page["panels"]:
            panel.update(edits.get(panel["id"], {}))


def views(pages):
    for chapter in (4, 5, 6, 7, 8, 9, 11, 12):
        subset = [page for page in pages if page["chapter"] == chapter]
        lines = [f"# Chapitre {chapter:02d} — {subset[0]['chapter_title']}", ""]
        for page in subset:
            number = page["page"]
            heading = f"Objectif : {page['objective']}. Décor : {page['setting']}."
            lines.extend([f"## Page {number:02d} — {page['title']}", heading, ""])
            brief = [
                f"# Brief P{number:02d} — {page['title']}",
                heading,
                "Références : R01 + R02–R04 selon la notion ; model sheets validées.",
                "",
            ]
            for panel in page["panels"]:
                case, speaker, text = panel["id"], panel["speaker"], panel["text"]
                action = f"{panel['shot']} {panel['action']}"
                overlay = panel["overlay"]
                lines.extend([f"- **{case} — {speaker} :** {text}", f"  - {action}"])
                if overlay:
                    lines.append(f"  - Calque : {overlay}")
                lines.append("")
                brief.extend([
                    f"## {case}",
                    "Illustration de BD moderne franco-belge, trait net, laboratoire cohérent, personnages identiques aux références. " + action,
                    f"Intention narrative (ne pas écrire dans l'image) : {speaker} — {text}",
                    "Prévoir une zone dégagée pour bulle et, si nécessaire, écran sans texte." + (f" Calque séparé : {overlay}" if overlay else ""),
                    "",
                ])
            yield ROOT / f"06_prompts_imagegen/briefs/P{number:02d}.md", "\n".join(brief)
        yield ROOT / f"04_scenario/chapitre-{chapter:02d}.md", "\n".join(lines)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--apply", action="store_true", help="Écrire les données dérivées et les vues. Le défaut ne fait que vérifier.")
    args = cli.parse_args()
    examples_path = ROOT / "03_referentiel_scientifique/exemples.json"
    boards_path = ROOT / "05_storyboard/planches.json"
    examples = json.loads(examples_path.read_text())
    pages = json.loads(boards_path.read_text())
    derive(examples, pages)
    artifacts = [
        (examples_path, json_text(examples)),
        (boards_path, json_text(pages)),
        *views(pages),
    ]
    drift = []
    for path, content in artifacts:
        previous = path.read_text()
        if [line.rstrip() for line in previous.splitlines()] == content.splitlines():
            continue
        drift.append(path.relative_to(ROOT))
        if args.apply:
            path.write_text(content)
    if drift and not args.apply:
        cli.exit(1, f"Vues ou données GPT-2 à synchroniser : {', '.join(map(str, drift))}.\n")
    print(f"Suite GPT-2 synchronisée, {len(drift)} fichiers modifiés.")


if __name__ == "__main__":
    main()
