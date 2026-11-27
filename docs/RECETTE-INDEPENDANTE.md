# Recette critique indépendante des acquis du pilote

Audit par exécution et examen visuel le 27 novembre 2026. Périmètre contrôlé : pilote V1 récupéré dans `10_livraison/pilote`, planches 09 à 12, et aperçu servi localement. Cette recette ne vaut pas validation humaine du pilote.

## Vérifications exécutées

| Vérification | Résultat observé |
|---|---|
| `python 08_audit/test_contract.py` | 10/10. Intégrité des quatre références, structure du scénario, tokenisation et autres exemples scientifiques. |
| `python 07_moteur_assemblage/verifier_pilote.py 10_livraison/pilote` | Quatre planches conformes aux critères contrôlés : 240 × 180 mm, PNG 2835 × 2126, dialogues et calques contrôlés, texte extrait du PDF, polices incorporées. |
| Calcul indépendant d’après `03_referentiel_scientifique/exemples.json` | La concaténation des dix tokens restitue la question à l’identique. Le dictionnaire attribue 1 à « le », 2 à l’espace, 3 à « chat » et 4 à « chien ». « le chat » s’encode en 1, 2, 3 et 1, 2, 4 se décode en « le chien ». |
| `pdftotext -f 2 -l 2 -layout` | Les dix cartes et le signe Unicode ␠ sont présents dans le texte extrait. |
| `pdfimages -list` | 16 images. Sept cases à 333 ppp natifs dans le PDF et neuf à 165 ppp. |
| Archive locale et aperçu HTTP | `unzip -tq` valide l’archive de validation. L’accueil et tous ses liens ont répondu 200, dont PDF, ZIP, transcription, comparatif et quatre images. Cela ne constitue aucune preuve de publication GitHub Pages. |

## Revue des planches

| Planche | Observation |
|---|---|
| P09 | La question de Lina, l’explication du robot et la comparaison de deux machines forment une séquence suivie. Le rappel que TOKEN représente un tokeniseur est présent dans l’en-tête. Les locuteurs et les personnages sont reconnaissables. |
| P10 | L’insertion de la carte, le découpage, la conservation des espaces et la reconstruction matérialisent une seule action. Le bandeau distingue clairement l’exemple fictif. Le symbole ␠ est petit dans certaines prévisualisations et mérite un contrôle à l’échelle de projection. |
| P11 | Les tiroirs et l’étiquette soutiennent la notion de correspondance. L’encart associe les quatre unités aux identifiants attendus. Le dialogue distingue explicitement l’identifiant de la signification. |
| P12 | L’encodage et le décodage précèdent une transition narrative. Les deux résultats concordent avec le dictionnaire. Les bulles restent distinctes de l’encart. |

Aucune erreur scientifique bloquante et aucune bulle manifestement coupée observées dans le pilote récupéré. Les personnages, la palette et la scénographie restent reconnaissables au fil des planches. Les neuf cases à 165 ppp sont à évaluer si une impression plus exigeante est envisagée. Aucun tirage physique ni contrôle WCAG ou navigateur du lecteur V2 n’a été effectué dans cette recette.

## Empreintes des exports récupérés

- P09.png · `0d521332888b1912540adb54d57c67c57ce930706975d5991bfc56343b91a714`
- P10.png · `edb315f5a088e97539db1f0584ac12aae4207f55303f472c51a04cfd51996747`
- P11.png · `29cb296ad89704073b88ddda72f12fc9d2b93898d73152718bb219773ba477e2`
- P12.png · `bb3ee36bb71db690404a54aadac9cb013b18a14cb6cc636f14576c918acaf358`
- MicroAlbert-Chapitre-03.pdf · `d980ff9467cbe86999eced6892588273e6c46140e9cc65f474884ee0ffb7497c`
