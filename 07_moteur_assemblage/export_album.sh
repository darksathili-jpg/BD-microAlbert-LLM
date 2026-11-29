#!/usr/bin/env bash
# Assembler un chapitre complet uniquement lorsque ses quatre dessins sont présents.
set -euo pipefail
base=$(cd -- "$(dirname -- "$0")/.." && pwd)
dest=$(realpath -- "$1")
chapter=$((10#$2))
if ((chapter < 1 || chapter > 12 || chapter == 3)); then
    echo "Chapitre non exportable par ce script." >&2
    exit 2
fi
first=$((4*(chapter-1)+1))
pages=("$first" "$((first+1))" "$((first+2))" "$((first+3))")
mkdir -p "$dest/preuves"
python "$base/07_moteur_assemblage/album.py" "$dest" "${pages[@]}"
temp=$(mktemp -d)
trap 'rm -rf -- "$temp"' EXIT
pdfs=()
for page in "${pages[@]}"; do
    printf -v n 'P%02d' "$page"
    inkscape "$dest/$n.svg" --export-dpi=300 -o "$dest/$n.png"
    inkscape "$dest/$n.svg" -o "$temp/$n.pdf"
    pdfs+=("$temp/$n.pdf")
    pdftoppm -r 96 -singlefile -png "$temp/$n.pdf" "$dest/preuves/ecran-$n"
done
printf -v basename 'MicroAlbert-Chapitre-%02d.pdf' "$chapter"
pdfunite "${pdfs[@]}" "$temp/chapitre.pdf"
# Optimiser les rasters sans sous-échantillonner, en préservant le texte vectoriel.
python - "$temp/chapitre.pdf" "$temp/$basename" <<'PY'
import sys
import fitz

with fitz.open(sys.argv[1]) as pdf:
    pdf.rewrite_images(dpi_threshold=0, dpi_target=0, quality=94)
    pdf.save(sys.argv[2], garbage=4, deflate=True)
PY
python "$base/07_moteur_assemblage/verifier_album.py" "$dest" "$temp/$basename" "$chapter"
mv -- "$temp/$basename" "$dest/$basename"
