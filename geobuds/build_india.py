"""Create factual India capital and 2011 language reference from the OGD-released C16 data.
Usage: python build_india.py path/to/DDW-C16-STMT-MDDS-0000.XLSX
Source: https://ap.data.gov.in/catalog/population-mother-tongue-census-2011-india-and-states
Open data: https://data.gov.in/Godl
"""
import json,re,sys,collections
from pathlib import Path
import openpyxl
p=Path('data')
d=json.loads((p/'catalog.json').read_text())
baseline='https://cbhidghs.mohfw.gov.in/sites/default/files/2024-09/Final-Central-Bureau-of-Health-Intelligene-July-2024.pdf#page=21'
src={'map':baseline,'hp':'https://himachal.nic.in/WriteReadData/l892s/21_l892s/Dharamshala-50740507.pdf','uk':'https://cm.uk.gov.in/geography/','mh':'https://lokbhavan.maharashtra.gov.in/en/lok-bhavan-nagpur/','jk':'https://jktpo.jk.gov.in/adminpanel/files/1202525034295.pdf','an':'https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=2054647&lang=2&reg=3','ch':'https://chandigarh.gov.in/about-us','ap':'https://www.indiacode.nic.in/bitstream/123456789/2123/1/A2014-6E.pdf','go':'https://www.goa.gov.in/know-goa/about-goa-state/','la':'https://heliservice.ladakh.gov.in/leh','kargil':'https://heliservice.ladakh.gov.in/kargil','keralam':'https://mha.gov.in/files/acts_rules_documets/KeralaAlterationnameAct2026.pdf'}
# GeoNames IDs and historical Census codes remain separate. Some 2011 areas overlap today's boundaries.
raw=[
('01','Sri Vijaya Puram','श्री विजय पुरम','35','UT','an','Formerly Port Blair','पूर्व नाम पोर्ट ब्लेयर'),
('02','Amaravati','अमरावती','28','state','ap','2011 data also includes present-day Telangana','2011 के आँकड़ों में आज का तेलंगाना भी शामिल है'),
('03','Dispur','दिसपुर','18','state','map','',''),
('05','Chandigarh','चंडीगढ़','04','UT','ch','Shared capital of Punjab and Haryana','पंजाब और हरियाणा की साझा राजधानी'),
('07','New Delhi','नई दिल्ली','07','UT','map','New Delhi is also the national capital; Delhi is the wider territory','नई दिल्ली राष्ट्रीय राजधानी भी है; दिल्ली बड़ा केंद्र शासित प्रदेश है'),
('09','Gandhinagar','गांधीनगर','24','state','map','',''),
('10','Chandigarh','चंडीगढ़','06','state','ch','Shared with Punjab; Chandigarh is a separate UT','पंजाब के साथ साझा; चंडीगढ़ अलग केंद्र शासित प्रदेश है'),
('11','Shimla','शिमला','02','state','hp','',''),
('12','Srinagar','श्रीनगर','01','UT','jk','2011 data includes present-day Ladakh','2011 में आज का लद्दाख भी शामिल था'),
('13','Thiruvananthapuram','तिरुवनंतपुरम','32','state','map','Renamed Keralam under the 2026 Act, effective 25 Aug 2026; Census records use Kerala','2026 अधिनियम द्वारा 25 अगस्त 2026 से नाम केरलम है; जनगणना में केरल है'),
('14','Kavaratti','कवरत्ती','31','UT','map','',''),
('16','Mumbai','मुंबई','27','state','mh','',''),
('17','Imphal','इंफाल','14','state','map','',''),
('18','Shillong','शिलांग','17','state','map','',''),
('19','Bengaluru','बेंगलुरु','29','state','map','',''),
('20','Kohima','कोहिमा','13','state','map','',''),
('21','Bhubaneswar','भुवनेश्वर','21','state','map','',''),
('22','Puducherry','पुदुचेरी','34','UT','map','',''),
('23','Chandigarh','चंडीगढ़','03','state','ch','Shared with Haryana; Chandigarh is a separate UT','हरियाणा के साथ साझा; चंडीगढ़ अलग केंद्र शासित प्रदेश है'),
('24','Jaipur','जयपुर','08','state','map','',''),
('25','Chennai','चेन्नई','33','state','map','',''),
('26','Agartala','अगरतला','16','state','map','',''),
('28','Kolkata','कोलकाता','19','state','map','',''),
('29','Gangtok','गंगटोक','11','state','map','',''),
('30','Itanagar','ईटानगर','12','state','map','',''),
('31','Aizawl','आइज़ोल','15','state','map','',''),
('33','Panaji','पणजी','30','state','go','Also called Panjim','पंजिम भी कहा जाता है'),
('34','Patna','पटना','10','state','map','',''),
('35','Bhopal','भोपाल','23','state','map','',''),
('36','Lucknow','लखनऊ','09','state','map','',''),
('37','Raipur','रायपुर','22','state','map','',''),
('38','Ranchi','रांची','20','state','map','',''),
('39','Dehradun','देहरादून','05','state','uk','',''),
('40','Hyderabad','हैदराबाद','28','state','map','2011 data is for undivided Andhra Pradesh, not Telangana alone','2011 के आँकड़े अविभाजित आंध्र प्रदेश के हैं, केवल तेलंगाना के नहीं'),
('41','Leh','लेह','01','UT','la','2011 data is for undivided Jammu & Kashmir, not Ladakh alone','2011 के आँकड़े अविभाजित जम्मू-कश्मीर के हैं, केवल लद्दाख के नहीं'),
('52','Daman','दमन','25+26','UT','map','2011 figures combine the two then-separate UTs','2011 के दो अलग केंद्र शासित प्रदेशों के आँकड़े जोड़े गए हैं')]
extra={'11':[('Dharamshala','धर्मशाला','Second capital','दूसरी राजधानी','hp')], '12':[('Jammu','जम्मू','Winter capital','शीतकालीन राजधानी','jk')], '16':[('Nagpur','नागपुर','Second capital','दूसरी राजधानी','mh')], '39':[('Gairsain','गैरसैंण','Summer capital','ग्रीष्मकालीन राजधानी','uk')],'41':[('Kargil','कारगिल','Joint capital','संयुक्त राजधानी','kargil')]}
labels={'12':('Summer capital','ग्रीष्मकालीन राजधानी'),'39':('Temporary capital','अस्थायी राजधानी'),'41':('Joint capital','संयुक्त राजधानी')}
alias={'13':['Keralam','केरलम'],'01':['Port Blair','पोर्ट ब्लेयर','Andaman and Nicobar Islands'],'33':['Panjim'],'07':['NCT of Delhi','Delhi NCR','New Delhi'],'02':['Amarāvati'],'19':['Bangalore'],'28':['Calcutta'],'12':['Jammu & Kashmir','J&K']}
profiles={}
for key,en,hi,cs,kind,s,n,nh in raw:
 k='IN.'+key; names=[en,hi]; role=labels.get(key,('Capital','राजधानी'))
 seats=[{'name':names,'role':list(role),'url':src[s],'map':en+', India'}]+[{'name':[a,b],'role':[c,e],'url':src[f],'map':a+', India'} for a,b,c,e,f in extra.get(key,[])]
 profiles[k]={'kind':kind,'census':cs,'seats':seats,'aliases':alias.get(key,[]),'note':[n,nh]}
 if key=='13':profiles[k].update({'display':['Keralam (Kerala)','केरलम (केरल)'],'nameSource':src['keralam']})
 d['admins'][k][3]=[x['name'][0] for x in seats]
assert set(profiles)=={k for k in d['admins'] if k.startswith('IN.')}
# Distinct 2011 geographical groups only. Sum top-level language groups, never subgroup rows.
groups=collections.defaultdict(dict); areas={}
for r in openpyxl.load_workbook(sys.argv[1],read_only=True,data_only=True).active.values:
 if r[0]!='C0116' or r[2]!='000' or r[3]!='00000' or not str(r[5]).endswith('000') or not isinstance(r[7],int):continue
 code,lc=r[1],r[5]; name=re.sub(r'^\d+\s+','',r[6].strip()).title().strip()
 areas[code]=r[4].title()
 assert lc not in groups[code]
 groups[code][lc]=[name,r[7],r[10],r[13]]
assert len(groups)==36 and sum(x[1] for x in groups['00'].values())==1210854977
assert sum(sum(x[1] for x in g.values()) for code,g in groups.items() if code!='00')==1210854977
combined={}
for code in ['25','26']:
 for lc,row in groups[code].items():
  cur=combined.setdefault(lc,[row[0],0,0,0])
  for j in (1,2,3):cur[j]+=row[j]
groups['25+26']=combined;areas['25+26']='Dadra & Nagar Haveli and Daman & Diu (combined)'
census={}
for code,rs in groups.items():
 rows=sorted(rs.values(),key=lambda r:(-r[1],r[0]))
 assert all(r[1]==r[2]+r[3] for r in rows)
 census[code]={'name':areas[code],'population':sum(r[1] for r in rows),'languages':rows}
d['indiaProfiles']=profiles
(p/'catalog.json').write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
(p/'india-census.json').write_text(json.dumps({'year':2011,'checked':'2026-12-24','provider':'Office of the Registrar General & Census Commissioner, India','source':'https://censusindia.gov.in/nada/index.php/catalog/10191','openCatalog':'https://ap.data.gov.in/catalog/population-mother-tongue-census-2011-india-and-states','license':'https://data.gov.in/Godl','populationSource':'https://censusindia.gov.in/census.website/data/population-finder','areas':census},ensure_ascii=False,separators=(',',':')))
print(len(profiles),'profiles;',len(census),'national/historical/combined geographies;',sum(len(x['languages']) for x in census.values()),'language-group rows')
