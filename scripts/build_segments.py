import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flow as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')

arts=json.load(open(os.path.join(DATA,'articles_raw.json')))
rows=json.load(open(os.path.join(DATA,'team_rows.json')))
cats={}
for cat,v in rows.items():
    for r in v:
        h='https://www.anthropic.com'+r['href']
        cats.setdefault(h, [])
        if cat not in cats[h]: cats[h].append(cat)

# extra fields
st=F.Store()
docs={}
for key,a in arts.items():
    slug=a.get('slug',{}).get('current')
    url='https://www.anthropic.com/research/'+slug
    if a.get('articleType')=='news': url='https://www.anthropic.com/news/'+slug
    # extra: summary/title
    summary = st.add(F.esc(a.get('summary') or ''),[]) if a.get('summary') else None
    title_sid = st.add(F.esc(a.get('title') or ''),[])
    flow_body=F.blocks_to_flow(a.get('body'), st)
    flow_fn=F.blocks_to_flow(a.get('footnotesBody'), st)
    # acknowledgements
    ack=a.get('acknowledgments') or {}
    ack_flow=F.blocks_to_flow(ack.get('acknowledgements'), st)
    citation=[c.get('code') for c in (ack.get('citation') or []) if c.get('_type')=='codeBlock']
    tags=[t.get('name') for t in (a.get('tags') or [])]
    docs[key]={'key':key,'slug':slug,'url':url,'source':url,'title':title_sid,'summary':summary,
       'publishedOn':a.get('publishedOn'),'updatedAt':a.get('_updatedAt'),
       'articleType':a.get('articleType'),
       'teams':[t['title'] for t in (a.get('teams') or [])],
       'categories':sorted(set(cats.get(url,[]))),
       'hero':(a.get('hero') or {}).get('url'),
       'hero_alt':(a.get('hero') or {}).get('description') or '',
       'card':(a.get('cardImage') or {}).get('url'),
       'card_alt':(a.get('cardImage') or {}).get('description') or '',
       'cta':{'text':st.add(F.esc((a.get('cta') or {}).get('text') or ''),[]) if (a.get('cta') or {}).get('text') else None,
              'url':(a.get('cta') or {}).get('url')},
       'body':flow_body,'footnotes':flow_fn,'ack':ack_flow,'citation':citation,'tags':tags,
       'meta':{'seoTitle':(a.get('meta') or {}).get('seoTitle'),'seoDescription':(a.get('meta') or {}).get('seoDescription') or a.get('summary')}}
json.dump({'segments':st.segments,'docs':docs},open(os.path.join(DATA,'work.json'),'w'),ensure_ascii=False)
print('segments',len(st.segments),'docs',len(docs))
