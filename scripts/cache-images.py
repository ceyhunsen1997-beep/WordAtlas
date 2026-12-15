"""Build a local, audited image cache from Commons. Unreviewed candidates are never published."""
import json, pathlib, urllib.request, urllib.parse, time, hashlib, re, html, io
from PIL import Image
ROOT=pathlib.Path(__file__).resolve().parents[1]
cfg=json.loads((ROOT/'image-sources.json').read_text())
folder=ROOT/'images'; folder.mkdir(exist_ok=True)
headers={'User-Agent':'WordAtlas image audit/1.0 (https://github.com/ceyhunsen1997-beep/WordAtlas)'}
def get(url):
    if urllib.parse.urlparse(url).hostname not in ('en.wikipedia.org','commons.wikimedia.org','upload.wikimedia.org','thumb.wikimedia.org'):
        raise ValueError('unexpected host')
    for n in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=25) as res:
                if urllib.parse.urlparse(res.geturl()).hostname not in ('en.wikipedia.org','commons.wikimedia.org','upload.wikimedia.org','thumb.wikimedia.org'): raise ValueError('unexpected redirect')
                body=res.read(25*1024*1024+1)
                if len(body)>25*1024*1024: raise ValueError('file too large')
                return body
        except Exception:
            if n==2: raise
            time.sleep(2**n)
def api(host,**params):
    return json.loads(get('https://'+host+'/w/api.php?'+urllib.parse.urlencode(dict(params,format='json',formatversion=2))))
def plain(x): return html.unescape(re.sub('<[^>]*>','',x or '')).strip()
def info(file):
    p=api('commons.wikimedia.org',action='query',titles='File:'+file,redirects=1,prop='imageinfo',iiprop='url|mime|extmetadata',iiurlwidth=960)['query']['pages'][0]
    return p['imageinfo'][0]
def metadata(i):
    m=i.get('extmetadata',{}); val=lambda k:plain(m.get(k,{}).get('value',''))
    short=val('LicenseShortName'); url=val('LicenseUrl').replace('http:','https:')
    if re.fullmatch(r'CC BY(?:-SA)? (?:2\.0|2\.5|3\.0|4\.0)',short):
        expect='https://creativecommons.org/licenses/'+('by-sa' if '-SA' in short else 'by')+'/'+short.split()[-1]+'/'
        if url.rstrip('/')!=expect.rstrip('/'): raise ValueError('license mismatch')
        url=expect
    elif short in ('CC0','CC0 1.0'): url='https://creativecommons.org/publicdomain/zero/1.0/'
    elif short=='Public domain' and val('Copyrighted').lower()=='false': url='https://creativecommons.org/publicdomain/mark/1.0/'
    else: raise ValueError('license not accepted: '+short)
    if val('Restrictions'): raise ValueError('additional restrictions: '+val('Restrictions'))
    artist=val('Attribution') or val('Artist')
    if not artist: raise ValueError('missing attribution')
    return dict(artist=artist,credit=val('Credit'),license=dict(name=short,url=url),source=i['descriptionurl'])
manifest={}; audit={}
for key,article in cfg['articles'].items():
    try:
        if key in cfg['blocked']: raise ValueError('requires manual rights review')
        pinned=cfg['pinned'].get(key)
        if pinned: file=pinned['file']
        else:
            p=api('en.wikipedia.org',action='query',titles=article,redirects=1,prop='pageimages',piprop='name',pilicense='free')['query']['pages'][0]
            file=p['pageimage']
        i=info(file); m=metadata(i)
        if i.get('mime') not in ('image/jpeg','image/png','image/webp'): raise ValueError('not a raster image')
        url=i.get('thumburl',i['url'])
        if not pinned:
            audit[key]=dict(status='candidate-needs-human-review',file=file,url=url,**m)
            continue
        if pinned['license']['name']!=m['license']['name']: raise ValueError('reviewed license changed')
        raw=get(url)
        im=Image.open(io.BytesIO(raw)); im.verify()
        im=Image.open(io.BytesIO(raw)).convert('RGB'); im.thumbnail((960,960))
        name=hashlib.sha256(key.encode()).hexdigest()[:16]+'.jpg'
        im.save(folder/name,'JPEG',quality=86,optimize=True)
        manifest[key]=dict(file=file,url='images/'+name,remote=url,**m,changes='Resized and JPEG encoded')
        audit[key]=dict(status='local-image-verified',**manifest[key])
    except Exception as e:
        audit[key]=dict(status='unavailable',reason=str(e))
    time.sleep(.4)
(ROOT/'image-manifest.js').write_text('const localDiscoveryImages='+json.dumps(manifest,ensure_ascii=False)+';\n')
(ROOT/'image-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
print('Local images:',len(manifest),'of',len(cfg['articles']))
