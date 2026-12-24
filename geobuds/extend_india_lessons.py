"""Append bilingual state/UT reference lessons generated from the audited capital and C-16 data.
Stable IDs: 160–195; do not reorder this inventory.
"""
import json,re
from pathlib import Path
p=Path('data')
catalog=json.loads((p/'catalog.json').read_text()); census=json.loads((p/'india-census.json').read_text())
rows=json.loads((p/'knowledge.json').read_text());rows=[x for x in rows if x['id']<=159]
v2=Path('v2.js').read_text();hindi=json.loads('{'+re.search(r"const hindiStates=\{(.*?)\};",v2).group(1).replace("'",'"')+'}')
for k,pr in sorted(catalog['indiaProfiles'].items()):
 name=catalog['admins'][k][0];hname=hindi.get(name,name);seats=pr['seats'];c=', '.join(s['name'][0] for s in seats);ch=', '.join(s['name'][1] for s in seats)
 typ='state' if pr['kind']=='state' else 'union territory';th='राज्य' if typ=='state' else 'केंद्र शासित प्रदेश';a=census['areas'][pr['census']]
 langs=', '.join(r[0] for r in a['languages'][:3]);top=a['languages'][0];pct=100*top[1]/a['population']
 # Historical scope always explicit, especially region splits; capital roles visible in the linked profile.
 text=[f"{name} is an Indian {typ}. Its capital or primary administrative seat is {seats[0]['name'][0]}. "+('Additional designated capital: '+', '.join(s['name'][0]+' ('+s['role'][0].lower()+')' for s in seats[1:])+'. ' if len(seats)>1 else '')+f"In the 2011 Census geography of {a['name']}, the leading mother-tongue group was {top[0]} ({pct:.1f}%); other leading groups included {', '.join(r[0] for r in a['languages'][1:3])}. These are historical mother-tongue responses, not official languages or today's population. "+pr['note'][0],
 f"{hname} भारत का {th} है। इसकी राजधानी या मुख्य प्रशासनिक केंद्र {seats[0]['name'][1]} है। "+('अन्य घोषित राजधानी: '+', '.join(s['name'][1]+' ('+s['role'][1]+')' for s in seats[1:])+ '। ' if len(seats)>1 else '')+f"2011 की जनगणना के {a['name']} क्षेत्र में {top[0]} मातृभाषा समूह सबसे बड़ा ({pct:.1f}%) था। अन्य प्रमुख समूह: {', '.join(r[0] for r in a['languages'][1:3])}। ये ऐतिहासिक मातृभाषा आँकड़े हैं, आधिकारिक भाषाएँ या आज की आबादी नहीं। "+pr['note'][1],
 f"{name} India ka {typ} hai. Capital ya primary administrative seat {seats[0]['name'][0]} hai. "+('Additional capital: '+', '.join(s['name'][0]+' ('+s['role'][0]+')' for s in seats[1:])+'. ' if len(seats)>1 else '')+f"2011 Census mein {a['name']} geography ke andar {top[0]} sabse bada mother-tongue group ({pct:.1f}%) tha. Other leading groups: {', '.join(r[0] for r in a['languages'][1:3])}. Ye historical data hai, official languages ya aaj ki population nahi. "+pr['note'][0]]
 rows.append({'id':len(rows)+1,'module':11,'cat':'geo','icon':'🇮🇳','title':[f'{name}: capital and people',f'{hname}: राजधानी और लोग',f'{name}: capital aur log'],'text':text,'source':['Government capital reference',seats[0]['url']],'regionProfile':k})
assert len(rows)==195 and rows[-1]['id']==195
(p/'knowledge.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
