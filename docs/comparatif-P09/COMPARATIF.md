# Essai de production sur la planche 09 — L’usine TOKEN

## Protocole

Même ouverture du chapitre, quatre cases et quatre dialogues du storyboard. A et C ont été générées le même jour avec ImageGen, en un appel chacune sur les mêmes quatre références originales et le modèle de rotations. B réutilise la planche déjà achevée avec quatre dessins individuels du pilote. Les consignes spécifiques à chaque méthode sont consignées dans `generation.json`. Le bandeau original de A et la légende éditoriale de B/C diffèrent. La notation porte sur les quatre cases narratives communes.

Relecture des trois PNG à échelle commune. Les transcriptions de B et C restent éditables, et celle de C a été comparée au storyboard et au texte extrait du PDF. La version A a été relue manuellement à 100 % dans son PNG. Les notes de 0 à 10 reflètent une revue interne de ce seul essai, avec conversion par les poids demandés. Une erreur scientifique bloquante écarterait la planche avant le classement. Aucun tirage papier n’a été évalué.

## Résultats

| Critère | Poids | A · lettrage généré | B · cases séparées | C · planche entière et lettrage éditable |
|---|---:|---:|---:|---:|
| Qualité artistique | 25 % | 9,1 | 9,6 | 8,5 |
| Qualité pédagogique | 25 % | 9,3 | 8,5 | 9,5 |
| Exactitude scientifique | 20 % | 10 | 10 | 10 |
| Cohérence des personnages | 15 % | 9,4 | 9,0 | 9,5 |
| Lisibilité | 10 % | 8,9 | 8,7 | 9,2 |
| Efficacité de production | 5 % | 6,5 | 6,0 | 9,0 |
| **Score pondéré sur 100** | | **92,25** | **90,45** | **92,95** |

### A — Génération directe avec dialogues

- Les quatre répliques sont exactes après relecture manuelle. Les variations de taille sur les deux convoyeurs sont intelligibles. Les bulles ovales, leurs queues et le bandeau sont intégrés avec fluidité.
- La résolution du PNG complet est de 1 448 × 1 086 px, soit environ 153 ppp à 240 × 180 mm. À 100 %, le trait typographique est moins net que le texte vectoriel de B/C. Les bulles et les dialogues sont peints dans l’image. Une correction de formulation demande une intervention sur l’illustration.
- Un appel a pris 240 secondes, avec la latence de l’outil. Aucun assemblage pour la première épreuve.

### B — Cases séparées, puis assemblage

- Quatre images individuelles de 1 448 × 1 086 px. Résolution de l’illustration dans le PDF à 240 × 180 mm de 333 ppp pour les quatre cases. Export composite de 2 835 × 2 126 px. Les quatre dialogues sont éditables dans le SVG du pilote.
- Le cadrage varie du plan d’ensemble au détail et permet de suivre la circulation des fragments. En C3, le gros ballon sur six lignes laisse les fragments visibles et sa queue oblique peut demander un bref repérage. En C4, les machines de forme différente et les deux suites distinctes portent le message.
- Les costumes et silhouettes sont conservés. Le convoyeur change davantage d’aspect d’une case à l’autre que dans C.

### C — Composition complète et lettrage éditable

- Une image brute de 1 448 × 1 086 px avec les quatre cases. Les lignes de cadre ont été écartées par quatre recadrages locaux documentés dans `C-placements.json` et le lettrage ajusté distinctement pour chaque locuteur. Art, texte et bulles restent séparés. Aucune retouche générative supplémentaire n’a été nécessaire.
- Les deux machines de même famille avec des tailles de fragments différentes se lisent immédiatement en C4. Le châssis de la machine et le convoyeur cyan relient C1, C3 et C4. La bulle longue tombe à quatre lignes en C3, sans masquer les fragments qui circulent.
- La résolution effective de l’art est de 162 à 163 ppp sur les quatre cases à l’échelle de la planche. Le PNG de 2 835 × 2 126 px et le lettrage vectoriel ne changent pas ce niveau de détail natif. La finesse visible de B est supérieure, surtout au niveau des petits objets et de l’arrière-plan.

## Choix

**C est retenue pour la prochaine expérimentation de production.** Le gain mesuré est modeste sur cet essai. Le convoyeur se reconnaît d’une case à l’autre, l’expérience de segmentation se lit directement, et les dialogues peuvent être corrigés sans retoucher le dessin. L’appel a pris 73 secondes, auxquelles s’ajoutent le recadrage et le lettrage. Les quatre appels d’illustration de B rendent son coût de production structurellement plus élevé. Leurs durées cumulées n’ont pas été enregistrées sur un périmètre comparable.

Le pilote complet conserve sa planche 09 B. À dimensions égales, ses quatre dessins ont plus de deux fois la densité de pixels de C sur la largeur d’une case. Une future production C destinée à l’impression doit garder une preuve de sa résolution native à la taille de la planche et être revue sur plusieurs compositions. L’écart de score entre A et C ne permet pas de conclure à une supériorité visuelle générale.
