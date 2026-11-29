from pathlib import Path
import json, hashlib, math, unittest
R=Path(__file__).resolve().parents[1]
def load(p): return json.loads((R/p).read_text(encoding="utf-8"))
class Contract(unittest.TestCase):
 def test_refs(self):
  m=load("01_references_graphiques/manifest.json"); self.assertEqual(len(m),4)
  for x in m: self.assertEqual(hashlib.sha256((R/x["file"]).read_bytes()).hexdigest(),x["sha256"])
 def test_structure(self):
  p=load("05_storyboard/planches.json"); self.assertEqual([x["page"] for x in p],list(range(1,49)))
  ids=[]
  for x in p:
   self.assertEqual(x["chapter"],(x["page"]-1)//4+1); self.assertEqual(len(x["panels"]),4)
   self.assertTrue(x["objective"] and x["setting"])
   self.assertTrue((R/f"06_prompts_imagegen/briefs/P{x['page']:02d}.md").is_file())
   for k in x["panels"]: self.assertTrue(k["speaker"] and k["text"] and k["action"]); ids.append(k["id"])
  self.assertEqual(len(ids),192); self.assertEqual(len(set(ids)),192)
 def test_tokenization(self):
  d=load("03_referentiel_scientifique/exemples.json")["tokenisation_gpt2"]
  tokens=d["tokens"]; original=d["texte_original"]
  self.assertEqual(len(tokens),21); self.assertEqual(d["nombre_tokens"],len(tokens))
  self.assertEqual("".join(x["texte"] for x in tokens),original)
  self.assertEqual(b"".join(bytes(x["octets"]) for x in tokens),original.encode("utf-8"))
  self.assertEqual(d["texte_decode"],original)
  self.assertEqual(len({x["id"] for x in tokens}),20)
  for x in tokens: self.assertEqual(bytes(x["octets"]).decode("utf-8"),x["texte"])
 def test_corpus(self):
  d=load("03_referentiel_scientifique/exemples.json")
  c=d["corpus_pedagogique"]; cards=d["toy_corpus_continuations"]
  self.assertEqual(c["prefix"],d["training_question_example"]["prefix"])
  self.assertEqual((c["cible"],c["alternative"]),(" Python"," Java"))
  self.assertEqual(cards,[c["cible"]]*3+[c["alternative"]])
  self.assertEqual(cards.count(c["cible"])/len(cards),.75)
  self.assertEqual(cards.count(c["alternative"])/len(cards),.25)
 def test_narrative_and_chapter2_sources(self):
  import re, sys
  sys.path.insert(0,str(R/"07_moteur_assemblage"))
  from donnees_album import lignes_calque
  data=load("03_referentiel_scientifique/exemples.json")
  pages=load("05_storyboard/planches.json")
  forbidden=re.compile(r"\b(?:chien|dort|mange|lait|voiture)\b|\ble chat\b",re.I)
  # P02 emploie « le chat » au sens d’interface.
  for page in pages:
   if page["page"]==2: continue
   for panel in page["panels"]:
    self.assertIsNone(forbidden.search(panel["text"]+" "+panel["overlay"]+" "+panel["action"]),panel["id"])
  chapter=(R/"04_scenario/chapitre-02.md").read_text(encoding="utf-8")
  for page in pages[6:8]:
   brief=(R/f"06_prompts_imagegen/briefs/P{page['page']:02}.md").read_text(encoding="utf-8")
   for panel in page["panels"]:
    for field in ("text","action","overlay"):
     value=panel[field]
     if value:
      self.assertIn(value,chapter,panel["id"])
      self.assertIn(value,brief,panel["id"])
   self.assertIsNone(forbidden.search(brief))
  self.assertIsNone(forbidden.search(chapter))
  for case in ("P07C1","P07C4","P08C3"):
   rows=" ".join(lignes_calque(case,data))
   self.assertIn(data["corpus_pedagogique"]["prefix"],rows)
   self.assertIsNone(forbidden.search(rows))
  rows=" ".join(lignes_calque("P08C3",data))
  for expected in ("␠Python : 3/4 = 75 %","␠Java : 1/4 = 25 %"):
   self.assertIn(expected,rows)
  for n in (7,8):
   for ext in ("svg","md"):
    path=R/f"10_livraison/album/P{n:02}.{ext}"
    if path.is_file():
     self.assertIsNone(forbidden.search(path.read_text(encoding="utf-8")),str(path))
 def test_embeddings(self):
  d=load("03_referentiel_scientifique/exemples.json")["question_embeddings_2d"]; self.assertEqual(abs(d["En"][0]-d[" NS"][0]),1); self.assertLess(math.dist(d["En"],d[" NS"]),math.dist(d["En"],d[","]))
 def test_mask(self):
  d=load("03_referentiel_scientifique/exemples.json")["causal_mask"]; self.assertEqual(d,[[int(j<=i) for j in range(4)] for i in range(4)])
 def test_attention(self):
  d=load("03_referentiel_scientifique/exemples.json")["attention"]; self.assertAlmostEqual(sum(d["weights"]),1); self.assertAlmostEqual(sum(a*b for a,b in zip(d["weights"],d["values"])),d["result"])
 def test_linked_attention(self):
  import sys, copy
  sys.path.insert(0,str(R))
  from science.attention_liee import trace
  data=load("03_referentiel_scientifique/exemples.json")
  t=trace(data)
  self.assertEqual([x["id"] for x in t["tokens"]],[4834,10896])
  self.assertEqual(t["embeddings"],[[1,2],[2,2]])
  self.assertEqual(t["x"],[[1,2],[2,3]])
  self.assertEqual(t["q"],[[1],[2]])
  self.assertEqual(t["k"],[[.5],[1]])
  self.assertEqual(t["v"],t["x"])
  self.assertEqual(t["scores"],[[.5,None],[1,2]])
  self.assertEqual(t["poids"][0],[1,0])
  w=1/(1+math.exp(1))
  self.assertAlmostEqual(t["poids"][1][0],w)
  self.assertAlmostEqual(t["poids"][1][1],1-w)
  self.assertAlmostEqual(t["contexte"][1][0],2-w)
  self.assertAlmostEqual(t["contexte"][1][1],3-w)
  self.assertAlmostEqual(t["residu"][1][0],4-w)
  self.assertAlmostEqual(t["residu"][1][1],6-w)
  self.assertEqual([c["texte"] for c in t["candidats"]],["I",","])
  self.assertAlmostEqual(t["logits"][0],(4-w)/4)
  self.assertAlmostEqual(t["logits"][1],-(6-w)/4)
  self.assertAlmostEqual(sum(t["probabilites"]),1)
  self.assertAlmostEqual(t["probabilites"][0],1/(1+math.exp(t["logits"][1]-t["logits"][0])))
  changed=copy.deepcopy(data)
  changed["question_embeddings_2d"][" NS"]=[99,88]
  altered=trace(changed)
  self.assertEqual(altered["contexte"][0],t["contexte"][0])
  self.assertEqual(altered["residu"][0],t["residu"][0])
  self.assertNotEqual(altered["contexte"][1],t["contexte"][1])
  sys.path.insert(0,str(R/"07_moteur_assemblage"))
  from donnees_album import lignes_calque
  for case in ("P22C1","P22C3","P23C3","P26C4","P27C3"):
   self.assertTrue(lignes_calque(case,data),case)
 def test_loss(self):
  d=load("03_referentiel_scientifique/exemples.json"); self.assertAlmostEqual(sum(d["training_distribution"].values()),1)
  for x in d["loss_values"]: self.assertAlmostEqual(x["loss"],-math.log(x["p"]))
  self.assertGreater(d["loss_values"][0]["loss"],d["loss_values"][1]["loss"])
 def test_gradient(self):
  d=load("03_referentiel_scientifique/exemples.json")["gradient"]
  for i,x in enumerate(d["states"]):
   self.assertAlmostEqual(x["loss"],(x["w"]-3)**2); self.assertAlmostEqual(x["slope"],2*(x["w"]-3))
   if i: prev=d["states"][i-1]; self.assertAlmostEqual(x["w"],prev["w"]-d["eta"]*prev["slope"])
 def test_linked_training(self):
  import sys, copy
  sys.path.insert(0,str(R))
  from science.entrainement_lie import apprentissage, etat
  from science.attention_liee import trace
  d=load("03_referentiel_scientifique/exemples.json")
  original=copy.deepcopy(d)
  t=apprentissage(d); states=t["states"]
  self.assertEqual(t["prefix"],"En NS")
  self.assertEqual(t["cible"]["id"],40)
  self.assertEqual(t["representation"],trace(d)["residu"][-1])
  self.assertEqual(len(states),6)
  self.assertLess(states[0]["probabilites"][0],.5)
  self.assertGreater(states[-1]["probabilites"][0],.86)
  self.assertEqual(d,original)
  h=1e-5
  for i,s in enumerate(states):
   self.assertAlmostEqual(s["loss"],-math.log(s["probabilites"][0]))
   numeric=(etat(d,s["w"]+h)["loss"]-etat(d,s["w"]-h)["loss"])/(2*h)
   self.assertAlmostEqual(s["gradient"],numeric,places=7)
   self.assertAlmostEqual(s["logits"][1],states[0]["logits"][1])
   if i:
    prev=states[i-1]
    self.assertAlmostEqual(s["w"],prev["w"]-t["eta"]*prev["gradient"])
    self.assertLess(s["loss"],prev["loss"])
    self.assertGreater(s["probabilites"][0],prev["probabilites"][0])
  sys.path.insert(0,str(R/"07_moteur_assemblage"))
  from donnees_album import lignes_calque
  for case in ("P29C3","P30C3","P33C3","P34C3","P35C3"):
   self.assertTrue(lignes_calque(case,d),case)
 def test_instruction_data_and_preferences(self):
  import sys
  sys.path.insert(0,str(R))
  import tiktoken
  from science.post_entrainement import experience
  d=load("03_referentiel_scientifique/exemples.json")
  cfg=d["post_entrainement"]
  t=experience(d)
  enc=tiktoken.get_encoding("gpt2")
  self.assertEqual(cfg["instruction"],d["question"])
  self.assertEqual(cfg["reponse"],d["answer"])
  self.assertEqual(enc.decode(t["answer_ids"]),d["answer"])
  self.assertEqual(t["inputs"],t["ids"][:-1])
  self.assertEqual(t["targets"],t["ids"][1:])
  self.assertEqual(t["mask"],[0]*(len(t["prompt_ids"])-1)+[1]*(len(t["answer_ids"])+1))
  self.assertEqual([v for v,m in zip(t["targets"],t["mask"]) if m],t["answer_ids"]+[enc.eot_token])
  self.assertEqual(t["first_target_id"],t["answer_ids"][0])
  self.assertEqual(t["first_target"],"En")
  self.assertNotEqual(t["first_target_id"],t["alternative_id"])
  for prev,cur in zip(t["states"],t["states"][1:]):
   self.assertAlmostEqual(cur["w"],prev["w"]-cfg["eta"]*prev["gradient"])
   self.assertLess(cur["loss"],prev["loss"])
  self.assertEqual(t["preference"]["chosen"],d["answer"])
  self.assertNotEqual(t["preference"]["chosen"],t["preference"]["rejected"])
  self.assertIn("education.gouv.fr/",cfg["source_verification"])
  sys.path.insert(0,str(R/"07_moteur_assemblage"))
  from donnees_album import lignes_calque
  for case in ("P41C4","P42C1","P42C3","P43C1","P43C3","P44C3","P46C1","P47C3"):
   self.assertTrue(lignes_calque(case,d),case)
 def test_production_preflight(self):
  import sys
  sys.path.insert(0,str(R/"08_audit"))
  from recette_globale import inspect
  report=inspect(R)
  self.assertEqual(report["pages"],48)
  self.assertEqual(report["cases"],192)
  self.assertEqual(report["errors"],[])
 def test_generation(self):
  import sys
  sys.path.insert(0,str(R))
  from science.generation_complete import replay, FIN
  d=load("03_referentiel_scientifique/exemples.json")
  fixture=d["generation_fixture"]
  self.assertEqual(fixture["question"],d["question"])
  self.assertEqual(fixture["prefix"],"")
  self.assertEqual(len(fixture["corpus"]),5)
  steps,answer=replay(fixture)
  self.assertEqual(steps[0]["prefix"],"")
  self.assertEqual(steps[0]["selected"],"En")
  self.assertAlmostEqual(steps[0]["distribution"]["En"],.8)
  for i,x in enumerate(steps):
   self.assertAlmostEqual(sum(x["distribution"].values()),1)
   self.assertEqual(x["distribution"][x["selected"]],max(x["distribution"].values()))
   if i: self.assertEqual(x["prefix"],steps[i-1]["prefix"]+steps[i-1]["selected"])
  self.assertEqual(steps[-1]["selected"],FIN)
  self.assertEqual(steps[-1]["prefix"],answer)
  self.assertEqual(answer,d["answer"])
  self.assertGreater(len(steps),3)
  choice=next(x for x in steps if x["prefix"]==d["corpus_pedagogique"]["prefix"])
  self.assertEqual(choice["distribution"],{" Python":.75," Java":.25})
  import tiktoken
  self.assertEqual([x["selected_id"] for x in steps[:-1]],tiktoken.get_encoding("gpt2").encode_ordinary(answer))
if __name__=="__main__": unittest.main(verbosity=2)
