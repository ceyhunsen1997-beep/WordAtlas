"""Build WordAtlas's static multilingual clue pack. Generated clues require editorial review."""
import json, pathlib, re, unicodedata, os
from difflib import SequenceMatcher
import nltk
from nltk.corpus import wordnet as wn
from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer
import torch

root=pathlib.Path(__file__).resolve().parents[1]
payload=json.loads((root/'localization-input.json').read_text())
seedtext=(root/'locales.js').read_text()
# Seed records are authored and take priority over generated entries.
seed=dict(payload['seed'])
for match in re.finditer(r'Object\.assign\(localeWordSeed,(\{[^\n]+\})\);',seedtext):
    seed.update(json.loads(match[1]))
rows=payload['rows']
langs=['en','fr','it','pt','ru','ar','ja']
def key(row): return json.dumps(row,ensure_ascii=False,separators=(',',':'))
def norm(s): return ''.join(c for c in unicodedata.normalize('NFKD',s.lower().replace('_',' ')) if not unicodedata.combining(c)).strip()
def valid(s,w,l):
    if not isinstance(s,str) or not s.strip(): return False
    if l=='en': return not re.search(r'(?<![A-Za-z])'+re.escape(w)+r'(?![A-Za-z])',s,re.I)
    if l=='ru': return bool(re.search('[А-Яа-яЁё]',s))
    if l=='ar': return bool(re.search('[\u0600-\u06ff]',s))
    if l=='ja': return bool(re.search('[\u3040-\u30ff\u3400-\u9fff]',s))
    return True
nltk.download('wordnet',quiet=True,raise_on_error=True)
nltk.download('omw-1.4',quiet=True,raise_on_error=True)
try:
    nltk.download('omw-2.0',quiet=True,raise_on_error=True)
except Exception:
    pass
wn.ensure_loaded()
# Keep the full original licence alongside the generated data.
(root/'WORDNET-LICENSE.txt').write_text(wn.open('LICENSE').read(),encoding='utf-8')
torch.set_num_threads(max(1,min(4,os.cpu_count() or 1)))
model_id='facebook/m2m100_418M'
tok=M2M100Tokenizer.from_pretrained(model_id)
model=M2M100ForConditionalGeneration.from_pretrained(model_id).eval()
def translate(texts,source,target):
    out=[];tok.src_lang=source
    for offset in range(0,len(texts),48):
        batch=texts[offset:offset+48]
        x=tok(batch,return_tensors='pt',padding=True,truncation=True,max_length=64)
        with torch.inference_mode():
            y=model.generate(**x,forced_bos_token_id=tok.get_lang_id(target),max_new_tokens=32,num_beams=2)
        out.extend(tok.batch_decode(y,skip_special_tokens=True))
    return out
pending=[r for r in rows if r[0] not in seed]
result={key(r):list(seed.get(r[0],[None]*7)) for r in rows}
audit={}
def english(row,guess):
    w=row[0].lower(); candidates=wn.synsets(w)
    es=norm(row[3]); en=norm(guess)
    def score(s):
        try:
            sp=[norm(l.name()) for l in s.lemmas('spa')]
        except (LookupError, ValueError, OSError):
            sp=[]
        eng=[norm(l.name()) for l in s.lemmas()]
        exact=any(x==es for x in sp)
        near=max([SequenceMatcher(None,x,es).ratio() for x in sp]+[0])
        synonym=max([SequenceMatcher(None,x,en).ratio() for x in eng if x!=w]+[0])
        return 4*exact+near+synonym
    candidates=sorted(candidates,key=score,reverse=True)
    for s in candidates:
        d=s.definition()
        if valid(d,w,'en'): return d
    return guess if valid(guess,w,'en') else None
for j,l in enumerate(langs):
    print('Generating',l,len(pending),flush=True)
    translated=translate([r[3] for r in pending],'es',l)
    for r,t in zip(pending,translated):
        t=t.strip()
        if l=='en': t=english(r,t)
        if valid(t,r[0],l): result[key(r)][j]=t
    manual=json.loads((root/'localization-manual.json').read_text()) if (root/'localization-manual.json').exists() else {}
    for r in rows:
        if r[0] in manual.get(l,{}): result[key(r)][j]=manual[l][r[0]]
    audit[l]={'rows':len(rows),'covered':sum(valid(v[j],json.loads(k)[0],l) for k,v in result.items()),'missing':[json.loads(k)[0] for k,v in result.items() if not valid(v[j],json.loads(k)[0],l)]}
    print(l,audit[l]['covered'],'/',len(rows),flush=True)
(root/'locales-generated.js').write_text('/* Generated from Spanish clue meanings using M2M100; English definitions from Princeton WordNet 3.0. Editorial review required. See WORDNET-LICENSE.txt. */\nconst generatedLocaleClues='+json.dumps(result,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
(root/'localization-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
print('Finished',json.dumps({l:v['covered'] for l,v in audit.items()}))
