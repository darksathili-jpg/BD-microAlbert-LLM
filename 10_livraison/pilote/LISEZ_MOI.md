# MicroAlbert — Voyage au cœur d’un LLM

Ce dossier regroupe le pilote « L’usine à tokens », pages 9 à 12, pour la seconde SNT.

- Les SVG conservent le lettrage et les schémas éditables. Maintenir le dossier `assets` à côté des SVG pour conserver les liens vers les images.
- Les PNG de page sont échantillonnés à 300 ppp. Le tableau `preuves/resolutions-images.txt` donne la résolution native effective par case au format imprimé.
- Les captures d’écran à 96 ppp et les simulations d’impression à 300 ppp sont rendues depuis le PDF avec MuPDF. Format d’impression à 100 % : 240 × 180 mm. L’épreuve est sans fond perdu.
- La transcription restitue les dialogues et la lecture des diagrammes. Le storyboard et les exemples JSON sont les sources éditoriales. La bible et le comparatif documentent les décisions visuelles.
- Reproduction depuis la racine du dossier de production avec Python 3, Pillow, Inkscape, Poppler, ImageMagick, PyMuPDF, DejaVu Sans et Noto Sans Symbols 2.

```sh
bash 07_moteur_assemblage/export_pilote.sh 10_livraison/pilote
python 07_moteur_assemblage/verifier_pilote.py 10_livraison/pilote
python 07_moteur_assemblage/rendu_preuves.py 10_livraison/pilote
```

Les exemples chiffrés du chapitre décrivent un vocabulaire fictif. Les références PNG originales sont conservées dans `01_references_graphiques`. Le dossier `archives-imagegen` préserve les images produites ensemble avant extraction des cases.
