#!/usr/bin/env bash
set -euo pipefail
base=$(cd -- "$(dirname -- "$0")/.." && pwd)
pilot=$(realpath -- "$1")
mkdir -p "$pilot/preuves"
python "$base/07_moteur_assemblage/pilote.py" "$pilot" "${@:2}"
for n in 09 10 11 12; do
    inkscape "$pilot/P$n.svg" -o "$pilot/preuves/P$n.pdf"
    inkscape "$pilot/P$n.svg" --export-dpi=300 -o "$pilot/P$n.png"
done
name=MicroAlbert-Chapitre-03
if [[ "${2:-}" == --epreuve ]]; then
    name=Epreuve-NON-LIVRABLE
fi
merged=$(mktemp --tmpdir="$pilot" --suffix=.pdf)
trap 'rm -f -- "$merged"' EXIT
pdfunite "$pilot"/preuves/P{09,10,11,12}.pdf "$merged"
mv -f -- "$merged" "$pilot/$name.pdf"
pdfinfo "$pilot/$name.pdf" > "$pilot/preuves/pdfinfo.txt"
pdffonts "$pilot/$name.pdf" > "$pilot/preuves/polices-incorporees.txt"
pdftotext -layout "$pilot/$name.pdf" "$pilot/preuves/texte-extrait.txt"
pdfimages -list "$pilot/$name.pdf" > "$pilot/preuves/resolutions-images.txt"
identify "$pilot"/P{09,10,11,12}.png > "$pilot/preuves/resolutions-planches.txt"
