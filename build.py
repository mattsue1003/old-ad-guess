import json,random,sys
sys.path.insert(0,'work');from content import C
rev={}
for f in ['aa','ab','ac']:
    for r in json.load(open(f'work/rev_{f}.json')):rev[r['id']]=r
vi=json.load(open('work/vinfo.json'))
meta={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open('work/meta.tsv')}
KEEP=[l.split('\t')[0] for l in open('work/meta.tsv')]
import os
Q=json.load(open('work/quiet.json')) if os.path.exists('work/quiet.json') else {}
LK={}
for f in ['leak_a','leak_b']:
    if os.path.exists(f'work/{f}_ok.json'):
        for r in json.load(open(f'work/{f}_ok.json')):LK[r['id']]=r
random.seed(7);ads=[]
for id in KEEP:
    r=rev[id];n,co,era,cat,opts,fact,talk=C[id];v=vi[id]
    w,h=v['w'],v['h']
    if v['dar']:a,b=map(int,v['dar'].split(':'));ar=a/b
    else:ar=w/h
    o=opts[:];random.shuffle(o)
    st,en=r['st'],r['en'];mk=list(r['masks'])
    if id in LK:
        L=LK[id];st=L.get('st') if L.get('st') is not None else st;en=L.get('en') if L.get('en') is not None else en;mk+=L['add']
    en=round(en-1.0,2)  # stop 1 s before the pack shot (pause lag)
    ads.append(dict(yt=id,ar=round(ar,4),st=st,en=en,q=[[round(a-0.3,2),b] for a,b in Q.get(id,[])],
      m=[[m['t0'],m['t1'],m['x'],m['y'],m['w'],m['h']] for m in mk],
      name=n,co=co,era=era,cat=cat,o=o,a=o.index(opts[0]),fact=fact,talk=talk,ttl=meta[id][1],ch=meta[id][2]))
s=open('src.html').read().replace('__DATA__',json.dumps({'ads':ads},ensure_ascii=False))
open('index.html','w').write(s);print(len(ads),'ads')
