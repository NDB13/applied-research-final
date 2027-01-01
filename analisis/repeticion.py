"""H5. Python 3.9+, sin paquetes. Desde la raíz:
python3 analisis/repeticion.py data/raw/chatgpt_reviews.csv
También admite el ZIP de Kaggle v814. Solo imprime agregados JSON.
"""
import csv, io, json, math, re, sys, zipfile
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1]
folder = root / 'analisis/clasificacion'
cut = '2026-02-09'
fields = 'ads pays complaint emotion action'.split()

def read(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))

def indexed(path):
    rows = read(path)
    result = {int(r['id']): r for r in rows}
    assert len(result) == len(rows), path
    return result

key = indexed(root/'data/clave.csv')
left, right, third = [indexed(folder/(name+'.csv')) for name in ('mark','nessim','tercer_ai')]
assert set(key) == set(left) == set(right) == set(range(1,1106))
assert set(third) == {i for i in key if any(left[i][f]!=right[i][f] for f in fields)}
random_ids = set(range(552,952))
hits = set(key)-random_ids
final = {i:{} for i in key}
out = {}
votes = Counter()
agreement = {}
for f in fields:
    a,b = Counter(),Counter()
    diff = ties = 0
    for i in key:
        x,y = left[i][f],right[i][f]
        a[x]+=1
        b[y]+=1
        result=x
        if x!=y:
            diff+=1
            z=third[i][f]
            votes['Claude' if z==x else 'ChatGPT' if z==y else 'sin mayoría']+=1
            if z not in (x,y):
                ties+=1
            result=z if z in (x,y) else 'cant_tell'
        final[i][f]=result
    n=len(key)
    expected=sum(a[k]*b[k] for k in a)/n**2
    agreement[f]=[round(100*(n-diff)/n,1),round(1-diff/n/(1-expected),2),diff,ties]
out['acuerdo']=agreement
out['votos']=[len(third),sum(votes.values()),dict(votes)]
out['indescifrables']=sum(v['ads']=='cant_tell' for v in final.values())
relevant={'complains','praises_none','would_accept'}
out['omitidas']=[[i,final[i]['ads']] for i in sorted(random_ids) if final[i]['ads'] in relevant]
phrases=read(folder/'frases-agosto.csv')
assert all(r['claude']==r['gemini']=='complains' for r in phrases)
templates={r['frase'].lower() for r in phrases}

# Reconstruir los denominadores sin usar resultados ni archivos del piloto.
path=Path(sys.argv[1]) if len(sys.argv)>1 else root/'data/raw/chatgpt_reviews.csv'
def stream_rows():
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z, z.open('chatgpt_reviews.csv') as src:
            yield from csv.DictReader(io.TextIOWrapper(src,encoding='utf-8-sig',newline=''))
    else:
        with path.open(encoding='utf-8-sig',newline='') as src:
            yield from csv.DictReader(src)

seen=set()
months=defaultdict(list)
for r in stream_rows():
    if r['reviewId'] in seen:
        continue
    seen.add(r['reviewId'])
    date=r['at'][:10]
    txt=r['content']
    if '2025-01-01'<=date<='2026-12-23' and len(txt.split())>=5:
        months[date[:7]].append((date,int(r['score']),txt))
del seen
assert len(months)==24
low=[]
flagged=Counter()
freq_by_id={}
lookup=defaultdict(list)
for i,r in key.items():
    assert (r['fecha']>=cut)==(r['despues']=='True')
    assert left[i]['texto']==right[i]['texto']
    lookup[r['fecha'],int(r['score']),left[i]['texto']].append(i)
def parts(txt):
    return {s.strip() for s in re.split(r'(?<=[.!?])\s+',txt.lower()) if len(s.split())>=5}

used=Counter()
for month,rows in months.items():
    sets=[parts(r[2]) for r in rows]
    counts=Counter(s for ss in sets for s in ss)
    for row,ss in zip(rows,sets):
        day,stars,_=row
        peak=max((counts[s] for s in ss),default=0)
        if peak>=20:
            flagged[month]+=1
        if row in lookup and lookup[row] and peak<20:
            freq_by_id[lookup[row].pop()]=peak
        if stars<=2:
            matches=ss & templates
            if matches and peak>=20:
                used.update(matches)
                assert month=='2026-08' and len(matches)==1
            low.append((day,peak,bool(matches and peak>=20)))
assert len(freq_by_id)==len(key), ('Revisar emparejamiento',len(freq_by_id))
out['repetidas']=[dict(flagged),len(used),sum(used.values())]

def test(a,n,b,m):
    # Pearson sin corrección. IC de Wald para dos proporciones independientes.
    x,y=a/n,b/m
    phi=abs(y-x)*math.sqrt(n*m/((a+b)*(n+m-a-b)))
    chi=(n+m)*phi**2
    half=1.95996398454*math.sqrt(x*(1-x)/n+y*(1-y)/m)
    p=math.erfc(math.sqrt(chi/2))
    return [a,n,round(100*x,2),b,m,round(100*y,2),n+m,round(chi,1),
            '<.001' if p<.001 else round(p,3),round(phi,3),
            *[round(100*v,2) for v in (y-x,y-x-half,y-x+half)]]

def assess(codes=final,ids=hits,limit=20,keep=lambda day:True):
    den=Counter()
    num=Counter()
    topic=Counter()
    praise=Counter()
    for day,peak,extra in low:
        if peak<limit and keep(day):
            den[day>=cut]+=1
            num[day>=cut]+=int(extra)
    for i in ids:
        day=key[i]['fecha']
        if not keep(day) or freq_by_id[i]>=limit:
            continue
        after=day>=cut
        ad=codes[i]['ads']
        num[after]+=int(ad=='complains' and int(key[i]['score'])<=2)
        topic[after]+=int(ad in relevant)
        praise[after]+=int(ad=='praises_none')
    return [test(num[0],den[0],num[1],den[1]),test(praise[0],topic[0],praise[1],topic[1])]

out['H1'],out['H2']={},{}
for name,args in [('Principal',{}),('Sin polémica',dict(keep=lambda d:not '2026-02-28'<=d<='2026-03-18')),
                  ('Hasta enero 15',dict(keep=lambda d:d<='2026-01-15' or d>=cut)),
                  ('Plan',dict(ids=set(range(1,552)))),('Claude',dict(codes=left)),('ChatGPT',dict(codes=right))]:
    h1,h2=assess(**args)
    out['H1'][name]=h1
    if 'keep' not in args:
        out['H2'][name]=h2
for lim in (10,50,math.inf):
    out['H1'][str(lim)]=assess(limit=lim)[0]

def split(ids,field):
    return [Counter(final[i][field] for i in ids if (key[i]['fecha']>=cut)==period) for period in (False,True)]

out['anuncios']=split(hits,'ads')
out['pago']=split([i for i in hits if final[i]['ads']=='complains'],'pays')
cats=split(random_ids,'complaint')
out['excluidas']=sum(c.pop('cant_tell',0) for c in cats)
out['quejas']=cats
sizes=[sum(c.values()) for c in cats]
N=sum(sizes)
chi=0
expected=[]
for cat,total in (cats[0]+cats[1]).items():
    for group,size in zip(cats,sizes):
        e=size*total/N
        expected.append(e)
        chi+=(group[cat]-e)**2/e
df=len(cats[0]+cats[1])-1
assert min(expected)>=5 and df%2==0
# Cola exacta para grados de libertad pares.
prob=math.exp(-chi/2)*sum((chi/2)**j/math.factorial(j) for j in range(df//2))
out['prueba_quejas']=[*sizes,N,df,round(chi,1),round(prob,3),round(math.sqrt(chi/N),3),round(min(expected),2)]
print(json.dumps(out,ensure_ascii=False,sort_keys=True))

# Fase opcional, solo después de emitir el resultado independiente.
# Ejecutar con la ruta al CSV o ZIP seguida de --comparar.
if '--comparar' in sys.argv[2:]:
    published=indexed(folder/'final.csv')
    assert set(published)==set(final)
    differences=[(i,f) for i in final for f in fields if published[i][f]!=final[i][f]]
    expected_rows={(i,f,left[i][f],right[i][f],third[i][f],final[i][f])
                   for i in third for f in fields if left[i][f]!=right[i][f]}
    records=read(root/'analisis/desacuerdos.csv')
    observed_rows={(int(r['id']),r['codigo'],r['claude'],r['chatgpt'],r['gemini'],r['final']) for r in records}
    print('Celdas:',len(key)*len(fields),'Distintas:',len(differences),
          'Desacuerdos:',len(records),'Diferencia simétrica:',len(expected_rows ^ observed_rows),file=sys.stderr)
    assert not differences and expected_rows==observed_rows and len(records)==len(expected_rows)
