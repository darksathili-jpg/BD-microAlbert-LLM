# Recette du chapitre pilote · 27 novembre 2026

**Décision G4 : ATTENTE VALIDATION.** P09–P12 sont illustrées et lettrées au format de l’album. Les 44 autres planches restent au storyboard avant acceptation humaine du pilote.

| Contrôle | Statut | Preuve ou limite |
|---|---|---|
| G0 · Références et générateur | PASS | Quatre SHA-256 conformes au manifeste. ImageGen intégré a pris les quatre PNG et a produit des dessins intégrés au pilote. Aucun appel API externe ni clé fournie. |
| G1 · Structure | PASS pour la source narrative et le pilote | 48 pages et 192 cases au storyboard. Le pilote contient seize dessins. La couverture et les crédits de l’album restent à produire. |
| G2 · Exactitude | PASS pour les tests et la revue interne du pilote | Test contractuel 10/10, revue éditoriale, segmentation réversible et identifiants vérifiés. Expertise indépendante non réalisée. |
| G3 · Graphisme | PASS pour la revue interne des seize cases | Comparatifs avec R01–R04 et contrôle des locuteurs, silhouettes, accessoires, actions et cadrages. |
| G4 · Acceptation humaine | ATTENTE VALIDATION | PDF, 4 PNG, 4 SVG, transcription et comparatifs présents. |
| G5 · Écran et impression | PASS pour les rendus numériques. Impression physique NON TESTÉE. | Captures 96 ppp et simulations à taille réelle 300 ppp, toutes les pages à 240 × 180 mm. |
| G6 · Album complet | BLOQUÉ par G4 | Les sources, le PDF, la transcription et les licences du pilote sont présents. |
| G7 · Lecteur final | NON TESTÉ | L’aperçu local sert à relire le pilote. Le lecteur de l’album et les tests d’accessibilité contractuels restent à produire. |
| G8 · Publication | BLOQUÉ | Aucun dépôt GitHub désigné. |

## Revue page par page

- **P09.** Les quatre locuteurs sont identifiables. Le robot introduit le découpage, Lina questionne, TOKEN montre des fragments de tailles différentes, Max compare deux mécanismes. La légende précise que TOKEN représente le tokeniseur.
- **P10.** L’insertion de la carte, la démonstration de TOKEN, le relevé de Max et le rapprochement des deux cartes forment une suite. Vingt et une cartes sont affichées dans l’ordre. Le signe ␠ est extrait du PDF sans perte. La mesure GPT-2 est distincte du corpus fictif de P09.
- **P11.** Armoire, deux cartes, comparaison et étiquette se suivent. Max montre les cartes « En » et « ␠NS » avec leurs identifiants. La console présente les vingt et une correspondances de la question.
- **P12.** La console de Lina affiche les vingt et un identifiants dans l’ordre. Celle de Max restitue la question exacte à partir des mêmes identifiants GPT-2.

## Défauts et limites ouvertes

- **Résolution native.** Dix cases à 333 ppp et six à 165 ppp selon `pdfimages -list`. Les images les moins définies proviennent d’illustrations produites par groupes et séparées mécaniquement. L’export PNG à 300 ppp préserve la géométrie du composite. La résolution native mesurée figure case par case dans le dossier de preuves. Netteté physique non vérifiée.
- **Remise.** Le dossier de sortie prescrit n’est pas monté dans l’environnement. La création échoue car la racine est en lecture seule. Les fichiers restent dans l’espace de travail. L’aperçu local donne accès au PDF, au comparatif et à l’archive dans le navigateur du Cloud.
- **Imprimeur.** L’épreuve est hors fond perdu. Aucun tirage physique ni profil d’imprimeur n’a été vérifié.
- **Navigateur.** Les deux premiers essais Chromium en ligne de commande n’ont pas produit de capture. Les contrôles de rendu à l’échelle sont faits depuis le PDF via MuPDF. L’aperçu local a été ouvert dans Chrome du Cloud.

## Reprise V2

Les 17 sources V2 ont été importées. Le pilote reprend la question complète, distingue le découpage fictif, explicite la table d’identifiants et transforme la dernière page en exercice. Les trois cases portant les schémas des pages 10 à 12 ont été reprises individuellement. Les mutations scientifiques existantes et les nouveaux contrôles GPT-2 sont exécutés. La relecture des 44 autres pages est consignée dans `docs/AUDIT-48.md`.
