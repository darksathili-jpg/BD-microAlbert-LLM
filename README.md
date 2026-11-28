# MicroAlbert AI Comic Studio

Le pilote de seconde SNT, **L’usine à tokens**, réunit les planches 9 à 12. Les sources et le PDF sont dans `10_livraison/pilote`. Le scénario canonique, les données et les références sont dans les dossiers numérotés.

La remise du pilote attend une validation humaine avant la production des 44 autres planches de seconde. Les tomes de première et de terminale NSI sont à produire.

Pour tester et préparer une copie statique du lecteur :

```sh
python 08_audit/test_contract.py
python site/preparer.py dist
python -m http.server --directory dist
```

Consulter la [revue scientifique](docs/REVUE-SCIENTIFIQUE.md), la [recette indépendante](docs/RECETTE-INDEPENDANTE.md) et le [comparatif A/B/C](docs/comparatif-P09/COMPARATIF.md).

La question et la réponse de l’album sont contrôlées sur le storyboard, la planche de tokenisation et la trace calculée. Rejouer `python 08_audit/trace_scientifique.py` et exécuter `python 08_audit/test_mutations.py` pour contrôler les défauts injectés. Le [bilan des 48 pages](docs/AUDIT-48.md) précède leur mise en production.

Le pilote utilise les 21 unités mesurées avec GPT-2. Pour reproduire la mesure depuis Python 3.12 :

```sh
python -m pip install -r science/requirements.txt
python science/tokenisation_gpt2.py
python science/synchroniser_suite.py
python 08_audit/test_gpt2.py
```

Sur un premier lancement, tiktoken télécharge le vocabulaire et les fusions GPT-2.
