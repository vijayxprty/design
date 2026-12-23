import csv,json,zipfile,gzip,collections,datetime,os
from pathlib import Path
R=Path('raw'); O=Path('web/data'); O.mkdir(parents=True,exist_ok=True)
def write(name,obj):
 p=O/name
 p.write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':')))
def gz(name,obj):
 b=json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode()
 (O/name).write_bytes(gzip.compress(b,compresslevel=5,mtime=0))
 return len(b)
def tabs(file):
 with open(file,encoding='utf-8') as f:
  for line in f:
   if line.strip() and not line.startswith('#'):yield line.rstrip('\r\n').split('\t')
lang={}
for x in tabs(R/'iso-languages.txt'):
 if len(x)>=4:
  for k in x[:3]:
   if k:lang[k]=x[3]
wb=json.load(open(R/'worldbank.json'))[1]; pops={x['countryiso3code']:x['value'] for x in wb if x['value'] is not None}
cn={}
for x in tabs(R/'countries.txt'):
 if len(x)<19 or not x[0]:continue
 a=x[0]; cn[a]={'id':a,'iso3':x[1],'name':x[4],'capital':x[5],'area':float(x[6] or 0),'pop':pops.get(x[1]),'popSource':'World Bank 2024' if x[1] in pops else 'GeoNames (year unspecified)','fallbackPop':int(x[7] or 0) or None,'region':x[8],'currency':x[10],'currencyName':x[11],'phone':x[12],'languages':list(dict.fromkeys(lang.get(k.split('-')[0],k.split('-')[0]) for k in x[15].split(',') if k)),'neighbors':[s for s in x[17].split(',') if s],'geoid':x[16]}
 if cn[a]['pop'] is None:cn[a]['pop']=cn[a]['fallbackPop']
 del cn[a]['fallbackPop']
admins={}; districts={}
for x in tabs(R/'admin1.txt'):
 if len(x)>=4:admins[x[0]]=[x[1],x[3],None,[]]
for x in tabs(R/'admin2.txt'):
 if len(x)>=4:districts[x[0]]=[x[1],x[3],None]
categories={x['Language_ID']:x['Value'] for x in csv.DictReader(open(R/'glotto-values.csv')) if x['Parameter_ID']=='category'}
print('language categories',collections.Counter(categories.values()),flush=True)
languages=[]
for x in csv.DictReader(open(R/'languages.csv')):
 if x['Level']=='language' and categories.get(x['ID'])=='Spoken_L1_Language':
  languages.append([x['Name'],x['ID'],x['ISO639P3code'],x['Countries'].split(';') if x['Countries'] else [],x['Macroarea']])
print('language count',len(languages),flush=True)
write('languages.json',languages)
# Country data includes fully populated places, admin hierarchy and need-to-know capitals.
counts=collections.Counter(); groups=collections.defaultdict(list); top=collections.defaultdict(list)
# keep names, stable IDs, lat/lon, first/second administrative units, exact feature code, population; zero means unreported.
with zipfile.ZipFile(R/'all.zip') as z, z.open('allCountries.txt') as f:
 for i,line in enumerate(f):
  x=line.decode('utf-8').rstrip('\n').split('\t')
  if len(x)<19 or x[8] not in cn:continue
  cc=x[8]; a=x[10]; b=x[11]; key=cc+'.'+a; sub=key+'.'+b
  cls=x[6]; typ=x[7]
  try: p=int(x[14] or 0)
  except ValueError:p=0
  if cls=='A':
   if typ=='ADM1':
    admins.setdefault(key,[x[1],x[0],None,[]]); admins[key][2]=p or None
   elif typ=='ADM2':
    districts.setdefault(sub,[x[1],x[0],None]); districts[sub][2]=p or None
   continue
  if cls!='P':continue
  row=[int(x[0]),x[1],b,typ,p or None,round(float(x[4]),4),round(float(x[5]),4)]
  groups[key].append(row); counts[cc]+=1
  if typ=='PPLA' and key in admins:admins[key][3].append(x[1])
  if p>=50000 or typ in ('PPLC','PPLA'):
   top[cc].append([int(x[0]),x[1],a,b,typ,p or None,row[5],row[6]])
  if i%2000000==0:print('processed',i,flush=True)
# Group shards per first-level region but combine small groups. Map region->list of packs.
packIndex={}; pack={}; n=0; size=0
def flush():
 global pack,n,size
 if not pack:return
 n+=1; name=f'places-{n:03d}.gz';gz(name,pack)
 for k in pack:packIndex.setdefault(k,[]).append(name)
 pack={};size=0
for key,rows in sorted(groups.items()):
 rows.sort(key=lambda r:(-(r[4] or 0),r[1].casefold()))
 for off in range(0,len(rows),40000):
  part=rows[off:off+40000]
  if key in pack or (size+len(part)>40000 and pack):flush()
  pack[key]=part;size+=len(part)
  if size>=40000:flush()
flush()
for cc,c in cn.items():
 c['places']=counts[cc]; c['adminCount']=sum(k.startswith(cc+'.') for k in admins)
 c['top']=sorted(top[cc],key=lambda r:-(r[5] or 0))[:16]
 c['region']=c['region'] or 'XX'
# use GeoNames state capitalization and known spelling variants from local names; no fabricated numbers.
write('catalog.json',{'countries':sorted(cn.values(),key=lambda x:x['name']),'admins':admins,'packs':packIndex,'worldPopulation':pops.get('WLD'),'year':2024,'dataDate':'2026-12-23','totalPlaces':sum(counts.values()),'languageCount':len(languages)})
gz('districts.gz',districts)
# real vector outlines, simplified equirectangular paths (Natural Earth public domain).
features=json.load(open(R/'world.geojson'))['features'];paths=[]
for f in features:
 prop=f['properties']; cc=prop.get('ISO_A2_EH') or prop.get('ISO_A2'); geom=f['geometry']; polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
 if not cc or cc=='-99':cc=prop.get('ISO_A2','')
 ds=[]
 for poly in polys:
  for ring in poly:
   pts=[(round((lon+180)*2,1),round((83-lat)*2,1)) for lon,lat,*_ in ring]
   ds.append('M'+'L'.join(f'{a},{b}' for a,b in pts)+'Z')
 paths.append([cc,' '.join(ds),prop.get('ADMIN','')])
write('map.json',paths)
print('countries',len(cn),'admins',len(admins),'districts',len(districts),'places',sum(counts.values()),'packs',n,'languages',len(languages),'world',pops.get('WLD'),flush=True)
