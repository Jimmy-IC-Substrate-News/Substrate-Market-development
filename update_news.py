import json, urllib.request, urllib.parse, xml.etree.ElementTree as ET, datetime, email.utils, html, re
from pathlib import Path
KEYWORDS=['IC substrate','ABF substrate','BT substrate','advanced packaging','CoWoS','NVIDIA','AMD','Broadcom','MediaTek','TSMC','Unimicron','Nan Ya PCB','Kinsus','Ibiden','Shinko','欣興','南電','景碩','載板','封裝']
QUERIES=['ABF substrate OR IC substrate OR CoWoS','NVIDIA AMD Broadcom advanced packaging','Unimicron Kinsus Nan Ya PCB substrate','Ibiden Shinko substrate packaging','欣興 南電 景碩 載板']
SOURCES=[('Google News '+str(i+1),'https://news.google.com/rss/search?q='+urllib.parse.quote(q)+'&hl=zh-TW&gl=TW&ceid=TW:zh-Hant') for i,q in enumerate(QUERIES)]

def classify(t):
 s=t.lower()
 if any(k in s for k in ['ibiden','shinko','unimicron','kinsus','nan ya pcb','欣興','南電','景碩']): return '同業動態'
 if any(k in s for k in ['nvidia','amd','broadcom','mediatek','google','amazon','microsoft','聯發科']):return '客戶動態'
 if any(k in s for k in ['cowos','packaging','封裝','interposer','substrate','載板']):return '封裝技術'
 return '市場趨勢'

def signal(t):
 s=t.lower()
 if any(x in s for x in ['expand','capacity','擴產','investment','投資']):return '可能涉及產能或供應鏈調整；確認產品類型、時間與供應商資格。'
 if any(x in s for x in ['launch','new chip','新品','新產品','next-generation']):return '可能是新平台導入訊號；確認封裝型式與載板技術適配性。'
 return '公開市場訊號；先確認新聞內容及與載板需求的直接關聯。'

items=[];seen=set();errors=[]
for name,url in SOURCES:
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 IC-substrate-news-monitor/1.0'})
  with urllib.request.urlopen(req,timeout=20) as resp: data=resp.read(2000000)
  root=ET.fromstring(data)
  for entry in root.findall('.//item')[:35]:
   title=html.unescape(re.sub('<[^>]+>','',entry.findtext('title') or '')).strip()
   link=(entry.findtext('link') or '').strip()
   if not title or not link.startswith('https://'):continue
   key=re.sub(r'\W+','',title.lower())[:90]
   if key in seen:continue
   seen.add(key)
   date=entry.findtext('pubDate') or ''
   try:date=email.utils.parsedate_to_datetime(date).date().isoformat()
   except Exception:date=''
   items.append({'title':title[:250],'url':link,'date':date,'source':name,'category':classify(title),'signal':signal(title),'summary':''})
 except Exception as e:errors.append(name+': '+str(e)[:100])
items.sort(key=lambda x:x['date'],reverse=True)
p=Path('data/news.json');p.parent.mkdir(exist_ok=True)
if items:
 p.write_text(json.dumps({'updated':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='minutes'),'items':items[:150]},ensure_ascii=False,indent=2),encoding='utf-8')
 print('Updated',len(items),'items; errors',errors)
else:
 print('No sources returned articles; keeping last successful file:',errors)
 if not p.exists():p.write_text(json.dumps({'updated':'No data','items':[]}),encoding='utf-8')
