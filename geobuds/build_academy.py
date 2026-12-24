import json, pathlib, gzip, sys
p=pathlib.Path('data')
sources={
'nasa-earth':['NASA Earth','https://science.nasa.gov/earth/'],
'usgs':['US Geological Survey','https://www.usgs.gov/'],
'un-m49':['UN Statistics M49 geographic regions','https://unstats.un.org/unsd/methodology/m49/'],
'un':['United Nations – About Us','https://www.un.org/en/about-us'],
'sa':['South African Government – South Africa at a glance','https://www.gov.za/about-sa/south-africa-glance'],
'chandigarh':['Chandigarh Administration – About us','https://chandigarh.gov.in/about-us'],
'geonames':['GeoNames geographic directory','https://www.geonames.org/'],
'un-pop':['UN Population Division','https://population.un.org/wpp/'],
'undp':['UNDP Human Development Reports','https://hdr.undp.org/data-center/human-development-index'],
'glottolog':['Glottolog language reference','https://glottolog.org/'],
'iana':['IANA Time Zone Database','https://www.iana.org/time-zones'],
'india':['National Portal of India','https://www.india.gov.in/'],
'constitution':['Legislative Department – Constitution of India','https://www.legislative.gov.in/static/uploads/2025/08/b9a933fb88c0a5afba254256bc55a3f0.pdf'],
'sansad':['Digital Sansad','https://sansad.in/'],
'ipu':['Inter-Parliamentary Union – Parline','https://data.ipu.org/'],
'history':['OpenStax World History, Volume 1','https://openstax.org/books/world-history-volume-1/pages/1-introduction'],
'history2':['OpenStax World History, Volume 2','https://openstax.org/books/world-history-volume-2/pages/1-introduction'],
'unesco':['UNESCO World Heritage Centre','https://whc.unesco.org/en/list'],
'noaa-current':['NOAA – Ocean currents','https://oceanservice.noaa.gov/facts/current.html'],
'usgs-water':['USGS Water Science School','https://www.usgs.gov/special-topics/water-science-school'],
'noaa':['NOAA education','https://www.noaa.gov/education'],
'bio':['OpenStax Biology 2e','https://openstax.org/books/biology-2e/pages/1-introduction'],
'nasa-climate':['NASA Climate','https://science.nasa.gov/climate-change/'],
'nasa-planets':['NASA – About the planets','https://science.nasa.gov/solar-system/planets/'],
'nasa-moons':['NASA – Moons','https://science.nasa.gov/solar-system/moons/facts/'],
'nasa-stars':['NASA – Stars','https://science.nasa.gov/universe/stars/'],
'nasa-glossary':['NASA Universe glossary','https://science.nasa.gov/universe/glossary/'],
'nasa-universe':['NASA – What is the universe?','https://science.nasa.gov/exoplanets/what-is-the-universe/'],
'isro':['Indian Space Research Organisation','https://www.isro.gov.in/'],
'physics':['OpenStax Physics resources','https://openstax.org/subjects/physics'],
'chem':['OpenStax Chemistry resources','https://openstax.org/subjects/chemistry'],
'anatomy':['OpenStax Anatomy and Physiology 2e','https://openstax.org/books/anatomy-and-physiology-2e/pages/1-introduction'],
'econ':['OpenStax Principles of Economics 3e','https://openstax.org/books/principles-economics-3e/pages/1-introduction'],
'wb':['World Bank open data','https://data.worldbank.org/'],
'fao':['FAO Agriculture','https://www.fao.org/'],
'energy':['U.S. Energy Information Administration – Energy explained','https://www.eia.gov/energyexplained/'],
'unctad':['UN Trade and Development – Transport and trade logistics','https://unctad.org/topic/transport-and-trade-logistics'],
'nist':['NIST – Prefixes for binary multiples','https://physics.nist.gov/cuu/Units/binary.html'],
'nist-ai':['NIST AI Risk Management Framework','https://www.nist.gov/itl/ai-risk-management-framework'],
'nih':['NIH – Sleep','https://www.nhlbi.nih.gov/health/sleep'],
'math':['OpenStax Math resources','https://openstax.org/subjects/math']}
rows=json.loads((p/'knowledge.json').read_text());rows=[r for r in rows if r['id']<=92]
for line in pathlib.Path('academy-source.tsv').read_text().splitlines():
 if not line.strip():continue
 m,cat,icon,en,hi,hg,t1,t2,t3,src=line.split('\t')
 rows.append({'id':len(rows)+1,'module':int(m),'cat':cat,'icon':icon,'title':[en,hi,hg],'text':[t1,t2,t3],'source':sources[src]})
assert set(range(1,37))<=set(r.get('module') for r in rows)
(p/'knowledge.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
# Cross references do not insert Chandigarh as a child of either state. Separate source metadata.
cat=json.loads((p/'catalog.json').read_text())
for k in ['IN.10','IN.23']:cat['admins'][k][3]=['Chandigarh']
cat['seatOverrides']={k:{'target':'IN.05','name':'Chandigarh','source':'https://chandigarh.gov.in/about-us','verified':'2026-12-24'} for k in ['IN.10','IN.23']}
(p/'catalog.json').write_text(json.dumps(cat,ensure_ascii=False,separators=(',',':')))
# Existing map preserved; supplementary detail and political reference fields.
inp=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'inputs')
zones={}
for l in (inp/'timeZones.txt').read_text().splitlines()[1:]:
 a=l.split('\t');zones.setdefault(a[0],[]).append(a[1])
metadata={}
for l in (inp/'countryInfo.txt').read_text().splitlines():
 if l.startswith('#') or not l.strip():continue
 a=l.split('\t')
 metadata[a[0]]={'tld':a[9],'postalFormat':a[13],'numeric':a[2],'fips':a[3],'zones':zones.get(a[0],[])}
def path(geom):
 def line(coords,close=False):
  s='M'+'L'.join(f'{(lon+180)*2:.1f},{(83-lat)*2:.1f}' for lon,lat,*_ in coords)
  return s+('Z' if close else '')
 g=geom['type'];c=geom['coordinates']
 if g=='LineString':return line(c)
 if g=='MultiLineString':return ' '.join(line(l) for l in c)
 if g=='Polygon':return ' '.join(line(r,True) for r in c)
 if g=='MultiPolygon':return ' '.join(line(r,True) for poly in c for r in poly)
 return ''
lands=[]
for f in json.loads((inp/'ne_50m_admin_0_countries.geojson').read_text())['features']:
 a=f['properties'];cc=a.get('ISO_A2_EH') or a.get('ISO_A2')
 if cc in metadata:
  metadata[cc].update({'formal':a.get('FORMAL_EN'),'subregion':a.get('SUBREGION'),'region':a.get('REGION_UN'),'type':a.get('TYPE')})
 # coordinates of label positions and outline 
 lands.append([cc,path(f['geometry']),a.get('ADMIN')])
physical=[]
for file,kind in [('ne_110m_rivers_lake_centerlines.geojson','river'),('ne_110m_lakes.geojson','lake'),('ne_110m_geography_regions_points.geojson','waterfall')]:
 for f in json.loads((inp/file).read_text())['features']:
  a=f['properties'];g=f['geometry'];name=a.get('name') or a.get('name_en')
  if not name:continue
  if g['type']=='Point':lon,lat=g['coordinates'];d=[round((lon+180)*2,1),round((83-lat)*2,1)]
  else:d=path(g)
  physical.append({'kind':kind,'name':name,'hi':a.get('name_hi') or name,'shape':d})
(p/'geo-extra.gz').write_bytes(gzip.compress(json.dumps({'retrieved':'2026-12-24','sources':{'geonames':'https://www.geonames.org/export/','naturalearth':'https://www.naturalearthdata.com/about/terms-of-use/'},'country':metadata,'physical':physical,'land':lands},ensure_ascii=False,separators=(',',':')).encode(),mtime=0))
print('lessons',len(rows),'metadata',len(metadata),'world outlines',len(lands),'physical',len(physical))
