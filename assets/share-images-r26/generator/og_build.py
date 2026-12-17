import sys,json
sys.path.insert(0,'/tmp/metatools')
from og_template import render
from og_configs import PAGES
only=sys.argv[1:] 
jobs=[]
for p,c in PAGES.items():
    if only and c['slug'] not in only: continue
    f=f"/tmp/og/_{c['slug']}.html"
    open(f,'w').write(render(c)); jobs.append({'html':f,'out':f"/tmp/og/out/r26-share-{c['slug']}-2026-12-17.png",'path':p})
json.dump(jobs,open('/tmp/og/jobs.json','w'),indent=1)
print(len(jobs))
