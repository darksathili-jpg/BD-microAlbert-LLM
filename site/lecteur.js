"use strict";
const page = document.querySelector("#page");
const lecture = document.querySelector("#lecteur");
const planche = document.querySelector("#planche");
const prev = document.querySelector("#prev");
const next = document.querySelector("#next");
const plein = document.querySelector("#plein");
function afficher() {
  const choix = page.selectedOptions[0];
  planche.src = MICROALBERT.pages[page.selectedIndex].image || `pilote/P${page.value}.png`;
  document.querySelector("#png").href = planche.src;
  planche.alt = `Planche ${choix.textContent}. Transcription ci-dessous.`;
  prev.disabled = page.selectedIndex === 0;
  next.disabled = page.selectedIndex === page.length - 1;
  document.querySelector("#etat").textContent = `Planche ${page.selectedIndex + 1} sur ${page.length}`;
}
function tourner(sens) {
  const cible = page.selectedIndex + sens;
  if (cible < 0 || cible >= page.length) return;
  page.selectedIndex = cible;
  afficher();
}
page.addEventListener("change", afficher);
prev.addEventListener("click", () => tourner(-1));
next.addEventListener("click", () => tourner(1));
document.addEventListener("keydown", event => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.target.closest("select,input,textarea,[contenteditable]")) return;
  if (event.key === "ArrowLeft") tourner(-1);
  if (event.key === "ArrowRight") tourner(1);
});
document.querySelector("#zoom").addEventListener("change", event => planche.style.setProperty("--zoom", `${event.target.value}%`));
document.querySelector("#mode").addEventListener("change", event => document.body.dataset.mode = event.target.value);
function actualiserPleinEcran() {
  const ouvert = Boolean(document.fullscreenElement) || lecture.classList.contains("plein-cadre");
  plein.textContent = ouvert ? "Quitter le plein écran" : "Plein écran";
  plein.setAttribute("aria-pressed", String(ouvert));
}
function basculerPleinCadre(ouvert) {
  lecture.classList.toggle("plein-cadre", ouvert);
  for (const section of document.querySelectorAll("body > header, main > :not(#lecteur)")) {
    section.inert = ouvert;
  }
  actualiserPleinEcran();
}
plein.hidden = false;
plein.addEventListener("click", async () => {
  if (document.fullscreenElement) {
    await document.exitFullscreen();
  } else if (lecture.classList.contains("plein-cadre")) {
    basculerPleinCadre(false);
  } else {
    try {
      await lecture.requestFullscreen();
    } catch {
      basculerPleinCadre(true);
    }
    actualiserPleinEcran();
  }
});
document.addEventListener("fullscreenchange", actualiserPleinEcran);
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && lecture.classList.contains("plein-cadre")) {
    basculerPleinCadre(false);
    plein.focus();
  }
});
document.querySelector('a[href="#transcription"]').addEventListener("click", () => document.querySelector("#transcription").open = true);
function charger(data) {
  const texte = document.querySelector("#texte");
  for (const plan of data.pages) {
    const titre = document.createElement("h3");
    titre.textContent = `${plan.page} — ${plan.title}`;
    const dialogues = document.createElement("ol");
    for (const cas of plan.panels) {
      const ligne = document.createElement("li");
      ligne.textContent = `${cas.speaker} — ${cas.text}`;
      if (cas.description) {
        const note = document.createElement("p");
        note.textContent = cas.description;
        ligne.append(note);
      }
      dialogues.append(ligne);
    }
    texte.append(titre, dialogues);
  }
  const tokens = data.examples.tokenisation_gpt2.tokens;
  document.querySelector("#cartes").addEventListener("click", () => {
    const cartes = tokens.map(token => {
      const carte = document.createElement("li");
      carte.textContent = `${token.position} · ${token.texte.replaceAll(" ", "␠")} · ID ${token.id}`;
      carte.title = `Octets : ${token.octets.join(", ")}`;
      return carte;
    });
    document.querySelector("#tokens").replaceChildren(...cartes);
    document.querySelector("#phrase").textContent = tokens.map(token => token.texte).join("");
  });
  const vocabulaire = new Map(tokens.map(token => [String(token.id), token.octets]));
  document.querySelector("#ids").value = tokens.map(token => token.id).join(", ");
  document.querySelector("#decode").addEventListener("submit", event => {
    event.preventDefault();
    const ids = document.querySelector("#ids").value.split(",").map(id => id.trim());
    document.querySelector("#resultat").textContent = ids.every(id => vocabulaire.has(id))
      ? `Texte reconstruit : « ${new TextDecoder().decode(Uint8Array.from(ids.flatMap(id => vocabulaire.get(id))))} »`
      : "Utilise les identifiants du vocabulaire de la question, séparés par des virgules.";
  });
}
afficher();
charger(MICROALBERT);
