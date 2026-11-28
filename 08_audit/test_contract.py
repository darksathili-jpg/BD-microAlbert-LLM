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
  d=load("03_referentiel_scientifique/exemples.json")["toy_corpus_continuations"]; self.assertEqual(d.count("dort")/len(d),.75)
 def test_embeddings(self):
  d=load("03_referentiel_scientifique/exemples.json")["embeddings_2d"]; self.assertEqual(abs(d["chat"][0]-d["chien"][0]),1); self.assertLess(math.dist(d["chat"],d["chien"]),math.dist(d["chat"],d["voiture"]))
 def test_mask(self):
  d=load("03_referentiel_scientifique/exemples.json")["causal_mask"]; self.assertEqual(d,[[int(j<=i) for j in range(4)] for i in range(4)])
 def test_attention(self):
  d=load("03_referentiel_scientifique/exemples.json")["attention"]; self.assertAlmostEqual(sum(d["weights"]),1); self.assertAlmostEqual(sum(a*b for a,b in zip(d["weights"],d["values"])),d["result"])
 def test_loss(self):
  d=load("03_referentiel_scientifique/exemples.json"); self.assertAlmostEqual(sum(d["training_distribution"].values()),1)
  for x in d["loss_values"]: self.assertAlmostEqual(x["loss"],-math.log(x["p"]))
  self.assertGreater(d["loss_values"][0]["loss"],d["loss_values"][1]["loss"])
 def test_gradient(self):
  d=load("03_referentiel_scientifique/exemples.json")["gradient"]
  for i,x in enumerate(d["states"]):
   self.assertAlmostEqual(x["loss"],(x["w"]-3)**2); self.assertAlmostEqual(x["slope"],2*(x["w"]-3))
   if i: prev=d["states"][i-1]; self.assertAlmostEqual(x["w"],prev["w"]-d["eta"]*prev["slope"])
 def test_generation(self):
  d=load("03_referentiel_scientifique/exemples.json")["generation"]
  for i,x in enumerate(d):
   self.assertTrue(all(0<=p<=1 for p in x["distribution"].values())); self.assertAlmostEqual(sum(x["distribution"].values()),1); self.assertIn(x["selected"],x["distribution"])
   if i: self.assertEqual(x["prefix"],d[i-1]["prefix"]+d[i-1]["selected"])
  self.assertEqual(d[-1]["prefix"]+d[-1]["selected"],"En NSI, on utilise principalement le langage Python.")
if __name__=="__main__": unittest.main(verbosity=2)
