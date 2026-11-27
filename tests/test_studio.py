import unittest, json, hashlib
from pathlib import Path
from science.experiences import build, tokens, encode, decode, causal, softmax, train
ROOT=Path(__file__).resolve().parents[1]
class Studio(unittest.TestCase):
 def test_assets(self):
    for path,sha in json.loads((ROOT/'assets/manifest.json').read_text()).items():
        self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),sha,path)
 def test_roundtrip(self):
    for s in ['En NSI, quel langage utilise-t-on ?', '  café\nIA ! ', '', 'é😀']:
        vocab={t:i for i,t in enumerate(dict.fromkeys(tokens(s)))}
        self.assertEqual(decode(encode(s,vocab),vocab),s)
 def test_causal(self):
    a=build()['attention']; w=a['weights']
    for i,row in enumerate(w):
        self.assertAlmostEqual(sum(row),1)
        self.assertTrue(all(x==0 for x in row[i+1:]))
 def test_future_invariance(self):
    a=build()['attention']; q,k,v=a['q'],a['k'],a['v']
    _,out=causal(q,k,v); _,changed=causal(q,k[:2]+[[999,999]],v[:2]+[[999,999]])
    self.assertEqual(out[:2],changed[:2])
 def test_softmax(self):
    self.assertAlmostEqual(sum(softmax([1000,999,998])),1)
 def test_gradient(self):
    l=[x['loss'] for x in train()]; self.assertTrue(all(b<a for a,b in zip(l,l[1:])))
 def test_bigram(self):
    self.assertEqual(build()['bigram']['probabilities'],{'Python':2/3,'algorithmique':1/3})
 def test_temperature(self):
    d=build()['temperature']; self.assertGreater(d['0.5'][0],d['1'][0]); self.assertGreater(d['1'][0],d['2'][0])
 def test_v1_preserved(self):
    self.assertEqual(len(list((ROOT/'heritage-v1/04_scenario').glob('chapitre-*.md'))),12)
