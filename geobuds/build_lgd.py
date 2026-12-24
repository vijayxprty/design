"""Build the offline administrative hierarchy from dated LGD Open Government Data.
Download the verified Parquet inputs separately (source metadata: https://ramseraph.github.io/opendata/lgd/data/metadata.json).
Usage: python build_lgd.py <directory containing states,districts,subdistricts,blocks,villages.parquet and lgd-meta.json>
"""
import sys, json, gzip, hashlib, collections
from pathlib import Path
import pyarrow.parquet as pq
base=Path(sys.argv[1]); dst=Path('data'); met=json.loads((base/'lgd-meta.json').read_text())['datasets']
tables={}
for kind in ['states','districts','subdistricts','blocks','villages']:
    f=base/(kind+'.parquet'); info=met[kind]['daily']
    assert hashlib.sha256(f.read_bytes()).hexdigest()==info['file']['sha256'],kind
    tables[kind]=pq.read_table(f).to_pylist()
    assert len(tables[kind])==info['rows']
def clean(x):return str(x or '').strip()
def code(x):return int(x) if x and str(x).isdigit() and int(x)>0 else None
# Crosswalk stable GeoNames profile route to LGD state, explicitly mapped (not inferred by name).
mapping={1:'12',2:'11',3:'23',4:'05',5:'39',6:'10',7:'07',8:'24',9:'36',10:'34',11:'29',12:'30',13:'20',14:'17',15:'31',16:'26',17:'18',18:'03',19:'28',20:'38',21:'21',22:'37',23:'35',24:'09',27:'16',28:'02',29:'19',30:'33',31:'14',32:'13',33:'25',34:'22',35:'01',36:'40',37:'41',38:'52'}
states={int(r['state_code']):{'name':r['state_name'],'local':clean(r['state_name_local']),'route':'IN.'+mapping[int(r['state_code'])],'kind':r['state_or_ut'],'districts':[]} for r in tables['states']}
assert len(states)==36 and len({s['route'] for s in states.values()})==36
districts={};subs={}
for r in tables['districts']:
    st=int(r['state_code']); di=int(r['district_code'])
    assert di not in districts
    districts[di]={'name':clean(r['district_name']),'st':st,'census':code(r['district_census_2011_code']),'sub':[],'blocks':[]};states[st]['districts'].append(di)
for r in tables['subdistricts']:
    st=int(r['state_code']);di=int(r['district_code']);su=int(r['subdistrict_code'])
    assert districts[di]['st']==st and su not in subs
    subs[su]={'name':clean(r['subdistrict_name']),'di':di,'census':code(r['subdistrict_census_2011_code']),'n':0};districts[di]['sub'].append(su)
for r in tables['blocks']:
    st=int(r['state_code']);di=int(r['district_code']); assert districts[di]['st']==st
    districts[di]['blocks'].append([int(r['block_code']),clean(r['block_name']),clean(r['block_name_local'])])
status={'Inhabitant':'I','Un-Inhabitant':'U','Forest':'F'}
category={'Rural':'R','Urban':'U','Unmapped':'?','Both':'B','unmapped':'?'}
packs=collections.defaultdict(lambda:collections.defaultdict(list));seen=set()
for r in tables['villages']:
    st=int(r['state_code']);di=int(r['district_code']);su=int(r['subdistrict_code']);vi=int(r['village_code'])
    assert subs[su]['di']==di and districts[di]['st']==st and vi not in seen
    seen.add(vi)
    # Names are public land region labels; don't include free text remarks or personal records.
    packs[st][su].append([vi,clean(r['village_name']),clean(r['village_name_local']),status[r['village_status']],category[r['village_category']],code(r['village_census_2011_code'])])
    subs[su]['n']+=1
for st,groups in packs.items():
    for rows in groups.values():rows.sort(key=lambda x:(x[1].casefold(),x[0]))
    payload=json.dumps(groups,ensure_ascii=False,separators=(',',':')).encode()
    path=dst/('lgd-villages-20261208-%02d.gz'%st);path.write_bytes(gzip.compress(payload,compresslevel=9,mtime=0));states[st].update({'pack':path.name,'bytes':path.stat().st_size,'villages':sum(len(v) for v in groups.values())})
for st,row in states.items():
    row['districts'].sort(key=lambda k:districts[k]['name'].casefold());row.setdefault('villages',0)
for row in districts.values():
    row['sub'].sort(key=lambda k:subs[k]['name'].casefold());row['blocks'].sort(key=lambda x:x[1].casefold())
payload={'source':'Ministry of Panchayati Raj – Local Government Directory','sourceUrl':'https://lgdirectory.gov.in/','dataCatalog':'https://data.gov.in/catalog/local-government-directory-lgd','license':'https://data.gov.in/Godl','mirror':'https://ramseraph.github.io/opendata/lgd/','mirrorMetadata':'https://ramseraph.github.io/opendata/lgd/data/metadata.json','dates':{k:met[k]['daily']['observed_on'] for k in tables},'counts':{k:len(v) for k,v in tables.items()},'states':states,'districts':districts,'subdistricts':subs}
(dst/'lgd-india.gz').write_bytes(gzip.compress(json.dumps(payload,ensure_ascii=False,separators=(',',':')).encode(),compresslevel=9,mtime=0))
assert len(seen)==677843 and len(districts)==790 and len(subs)==7112
print('counts',payload['counts'],'packs',len(packs),'bytes',sum(f.stat().st_size for f in dst.glob('lgd-*.gz')))
