"""Sync public news from original GitHub Pages to the V3.5 local schema."""
import datetime
import json
import os
import urllib.request
from pathlib import Path

SOURCE = 'https://jimmy-ic-substrate-news.github.io/IC-Substrate-Dashboard/news.json'
DEST = Path('data/news.json')

def main():
    request = urllib.request.Request(SOURCE, headers={'User-Agent':'IC-Substrate-Strategy-News-Sync/3.5','Cache-Control':'no-cache'})
    with urllib.request.urlopen(request, timeout=30) as response:
        raw = response.read(4_000_001)
    if len(raw) > 4_000_000:
        raise ValueError('Source JSON exceeds safety limit')
    source = json.loads(raw)
    records = source.get('articles')
    if not isinstance(records, list) or not records:
        raise ValueError('Source has no articles; preserving last successful local copy')
    items = []
    seen = set()
    for a in records:
        if not isinstance(a, dict):
            continue
        title = str(a.get('title') or '').strip()
        url = str(a.get('url') or a.get('link') or '').strip()
        if not title or not url.startswith('https://') or url in seen:
            continue
        seen.add(url)
        category = str(a.get('category') or '市場趨勢')
        if category not in ('客戶動態','同業動態','封裝技術','市場趨勢'):
            category = '市場趨勢'
        items.append({'title':title[:300], 'url':url, 'date':str(a.get('published') or a.get('date') or ''),
                      'source':str(a.get('source') or ''), 'summary':str(a.get('description') or a.get('summary') or ''),
                      'category':category, 'signal':'公開市場訊號；請確認與載板需求的直接關聯。'})
    if not items:
        raise ValueError('No valid articles; preserving last successful local copy')
    DEST.parent.mkdir(parents=True,exist_ok=True)
    payload={'updated':source.get('updated_at') or source.get('updated') or '',
             'synced_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='minutes'),
             'source_url':SOURCE,'items':items}
    temp=DEST.with_suffix('.json.tmp')
    temp.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf-8')
    os.replace(temp,DEST)
    print(f'Synced {len(items)} articles from {SOURCE}')

if __name__=='__main__':main()
