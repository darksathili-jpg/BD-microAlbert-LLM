"""Expériences originales et miniatures ; pas un LLM entraîné."""
from collections import Counter
import json, math, re
from pathlib import Path

def tokens(texte):
    return re.findall(r"\s+|\w+|[^\w\s]", texte, flags=re.UNICODE)

def encode(texte, vocab):
    return [vocab[t] for t in tokens(texte)]

def decode(ids, vocab):
    inv = {v:k for k,v in vocab.items()}
    return ''.join(inv[i] for i in ids)

def softmax(scores):
    m=max(scores); e=[math.exp(x-m) for x in scores]; return [x/sum(e) for x in e]

def causal(q,k,v):
    weights=[]; outputs=[]
    for i,query in enumerate(q):
        scores=[sum(a*b for a,b in zip(query,key))/math.sqrt(len(query)) if j<=i else -math.inf for j,key in enumerate(k)]
        w=softmax(scores); weights.append(w)
        outputs.append([sum(wj*row[d] for wj,row in zip(w,v)) for d in range(len(v[0]))])
    return weights,outputs

def bigram(corpus, prefix):
    c=Counter(b for a,b in zip(corpus,corpus[1:]) if a==prefix)
    return {k:n/sum(c.values()) for k,n in sorted(c.items())}

def train(w=8.0, eta=.1, steps=8):
    trace=[]
    for _ in range(steps+1):
        trace.append({'w':w,'loss':(w-3)**2}); w-=eta*2*(w-3)
    return trace

def build():
    texte='En NSI, quel langage de programmation utilise-t-on principalement ?'
    vocab={t:i for i,t in enumerate(dict.fromkeys(tokens(texte)))}
    ids=encode(texte,vocab)
    # Vecteurs Q/K/V choisis pour illustrer une tête ; pas des poids d'un modèle entraîné.
    q=[[1,0],[0,1],[1,1]]; k=[[1,0],[0,1],[1,1]]; v=[[2,0],[0,2],[1,1]]
    a,o=causal(q,k,v)
    c='en NSI Python en SNT Python en NSI Python en NSI algorithmique'.split()
    return {'provenance':'expériences pédagogiques originales, pas GPT réel','tokenisation':{'text':texte,'tokens':tokens(texte),'vocab':vocab,'ids':ids,'decoded':decode(ids,vocab)},'attention':{'q':q,'k':k,'v':v,'weights':a,'outputs':o},'bigram':{'corpus':c,'prefix':'NSI','probabilities':bigram(c,'NSI')},'gradient':train(),'temperature':{str(t):softmax([x/t for x in [2,1,0]]) for t in [.5,1,2]}}

if __name__=='__main__':
    f=Path(__file__).with_name('examples.json'); f.write_text(json.dumps(build(),ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print(f)
