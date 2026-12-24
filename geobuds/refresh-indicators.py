import json,urllib.request,concurrent.futures,datetime,time,gzip
from pathlib import Path
p=Path('data/country-indicators.json')
d=json.loads(p.read_text()); c=json.load(open('data/catalog.json'))
idx={x['iso3']:x['id'] for x in c['countries']};idx['WLD']='WORLD'
metrics=[
 ('SP.DYN.CBRT.IN','Birth rate (per 1,000 people)','जन्म दर (प्रति 1000)','Birth rate per 1000','number'),
 ('SP.DYN.CDRT.IN','Death rate (per 1,000 people)','मृत्यु दर (प्रति 1000)','Death rate per 1000','number'),
 ('SP.DYN.TFRT.IN','Fertility rate (births per woman)','प्रजनन दर (प्रति महिला जन्म)','Fertility rate','number'),
 ('SM.POP.NETM','Net migration','शुद्ध प्रवास','Net migration','number'),
 ('SP.POP.0014.TO.ZS','Population aged 0–14 (%)','0–14 आयु जनसंख्या (%)','Population age 0–14','percent'),
 ('SP.POP.1564.TO.ZS','Population aged 15–64 (%)','15–64 आयु जनसंख्या (%)','Population age 15–64','percent'),
 ('SP.POP.65UP.TO.ZS','Population aged 65+ (%)','65+ आयु जनसंख्या (%)','Population age 65+','percent'),
 ('SP.POP.TOTL.FE.ZS','Female population (%)','महिला जनसंख्या (%)','Female population','percent'),
 ('SP.RUR.TOTL.ZS','Rural population (%)','ग्रामीण आबादी (%)','Rural population','percent'),
 ('SI.POV.GINI','Gini index (0–100)','गिनी सूचकांक (0–100)','Gini index','number'),
 ('NY.GDP.PCAP.PP.CD','GDP per capita, PPP (international $)','प्रति व्यक्ति GDP, PPP','GDP per capita PPP','number'),
 ('NV.AGR.TOTL.ZS','Agriculture value added (% GDP)','कृषि योगदान (% GDP)','Agriculture contribution','percent'),
 ('NV.IND.TOTL.ZS','Industry value added (% GDP)','उद्योग योगदान (% GDP)','Industry contribution','percent'),
 ('NV.SRV.TOTL.ZS','Services value added (% GDP)','सेवा योगदान (% GDP)','Services contribution','percent'),
 ('NE.EXP.GNFS.ZS','Exports (% GDP)','निर्यात (% GDP)','Exports share','percent'),
 ('NE.IMP.GNFS.ZS','Imports (% GDP)','आयात (% GDP)','Imports share','percent'),
 ('EG.FEC.RNEW.ZS','Renewable energy consumption (%)','नवीकरणीय ऊर्जा खपत (%)','Renewable energy use','percent'),
 ('SE.PRM.ENRR','Primary school gross enrollment (%)','प्राथमिक सकल नामांकन (%)','Primary school enrollment','percent')]
def get(m):
 code,en,hi,hg,fmt=m
 for trial in range(2):
  try:
   url=f'https://api.worldbank.org/v2/country/all/indicator/{code}?date=2010:2025&format=json&per_page=10000'
   with urllib.request.urlopen(url,timeout=28) as r: z=json.load(r)
   vals={}
   for a in z[1]:
    cc=idx.get(a.get('countryiso3code'))
    if cc and a['value'] is not None:vals.setdefault(cc,[]).append([int(a['date']),round(a['value'],5)])
   for a in vals.values():a.sort()
   if not vals:raise ValueError('no matched records')
   print(code,sum(map(len,vals.values())),flush=True)
   return code,{'title':[en,hi,hg],'unit':'percent' if fmt=='percent' else en,'format':fmt,'source':'https://data.worldbank.org/indicator/'+code,'updated':z[0].get('lastupdated','not reported'),'data':vals}
  except Exception as e:print(code,e,flush=True);time.sleep(1)
 return code,None
with concurrent.futures.ThreadPoolExecutor(8) as pool:
 for k,v in pool.map(get,metrics):
  if v:d['indicators'][k]=v
  elif k not in d['indicators'] and k not in d['failed']:d['failed'].append(k)
d['retrieved']=datetime.date.today().isoformat();Path('data/country-indicators-v3.gz').write_bytes(gzip.compress(json.dumps(d,ensure_ascii=False,separators=(',',':')).encode(),mtime=0))
print('TOTAL',len(d['indicators']),sum(len(x) for i in d['indicators'].values() for x in i['data'].values()))
