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
