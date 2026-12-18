import html as H
PILL={'crm':('#E7F4FE','#0B74C3','#0F8FED'),'out':('#E7F7EC','#2E8A4E','#4BBE71'),'give':('#FEF4DB','#8A5A00','#FBBF4C'),
      'pm':('#FBE3D6','#B33F05','#DD4E07'),'otto':('#F6ECFC','#5E1B82','#8C2CBF'),'n':('#FFFFFF','#303034','#2B2458')}
def esc(s): return H.escape(s)
def headline(h):
    # h uses [ ] around the one highlighted phrase
    import re
    out=esc(h)
    out=re.sub(r'\[([^\]]*)\]([.?!,])', r'<span style="white-space:nowrap"><span class="hl">\1</span><span class="hp">\2</span></span>', out)
    out=out.replace('[','<span class="hl">').replace(']','</span>')
    return out
def chip(c,deep):
    kind,label=c
    bg,tx,dot=PILL[kind]
    if deep:
        return f'<span class="chip d"><i style="background:{dot}"></i>{esc(label)}</span>'
    border='border:1px solid #E6E8EB;' if kind=='n' else ''
    return f'<span class="chip" style="background:{bg};color:{tx};{border}"><i style="background:{dot}"></i>{esc(label)}</span>'
def render(cfg):
    deep=cfg.get('theme')=='deep'
    h=cfg['h']; n=len(h.replace('[','').replace(']',''))
    fs=cfg.get('fs') or (62 if n<=26 else 58 if n<=36 else 52 if n<=46 else 46)
    variant=cfg.get('variant','frame')
    leftw=cfg.get('leftw', 540 if variant=='frame' else 560)
    chips=''.join(chip(c,deep) for c in cfg.get('chips',[]))
    right=''
    if variant=='frame':
        sw=cfg.get('sw',900); top=cfg.get('top',112); lft=cfg.get('lft',640)
        right=f'<div class="frame" style="left:{lft}px;top:{top}px;width:{sw}px"><img src="{cfg["shot"]}"></div>'
        if cfg.get('price'):
            right+='''<div class="price"><div class="pl">Starting at</div><div class="pv">$500<span>/month</span></div><div class="ps">Billed annually, based on your annual revenue</div></div>'''
        if cfg.get('otto'):
            right+=f'<img class="otto" src="{cfg["otto"]}">'
    elif variant=='stats':
        right='<div class="stats">'+''.join(f'<div class="stat"><div class="sv">{esc(v)}</div><div class="sl">{esc(l)}</div></div>' for v,l in cfg['stats'])+'</div>'
    elif variant=='cards':
        right='<div class="cards">'+''.join(f'<div class="card"><div class="ce"><i style="background:{PILL[k][2]}"></i>{esc(e)}</div><div class="ct">{esc(t)}</div></div>' for k,e,t in cfg['cards'])+'</div>'
    elif variant=='steps':
        right='<div class="cards steps">'+''.join(f'<div class="card"><div class="num">{i+1}</div><div><div class="ct">{esc(t)}</div><div class="cs">{esc(s)}</div></div></div>' for i,(t,s) in enumerate(cfg['steps']))+'</div>'
    logo='DonorDock-Logo-ALLWHITE.png' if deep else 'DonorDock-Logo-Dark.png'
    sub=f'<p class="sub">{esc(cfg["sub"])}</p>' if cfg.get('sub') else ''
    return f'''<!doctype html><html><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&display=block" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1200px;height:630px;overflow:hidden}}
body{{font-family:Geist,system-ui,sans-serif;position:relative;background:{'#2B2458' if deep else '#FFFFFF'};color:{'#FFFFFF' if deep else '#303034'};-webkit-font-smoothing:antialiased}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({'rgba(255,255,255,.07)' if deep else 'rgba(43,36,88,.07)'} 1px,transparent 1px),linear-gradient(90deg,{'rgba(255,255,255,.07)' if deep else 'rgba(43,36,88,.07)'} 1px,transparent 1px);background-size:48px 48px;background-position:-1px -1px;
 -webkit-mask-image:{'linear-gradient(to right,#000 25%,transparent 85%)' if deep else 'radial-gradient(ellipse 85% 95% at 0% 0%,#000 35%,transparent 80%)'}}}
.left{{position:absolute;left:72px;top:0;bottom:0;width:{leftw}px;display:flex;flex-direction:column;justify-content:center;padding-bottom:70px;z-index:3}}
.eb{{font-size:21px;font-weight:600;color:{'#D3A8ED' if deep else '#8C2CBF'};margin-bottom:20px;letter-spacing:-.005em}}
h1{{font-size:{fs}px;font-weight:600;line-height:1.04;letter-spacing:-.045em}}
.hp{{margin-left:-.1em}}
.hl{{background:{'rgba(211,168,237,.18)' if deep else '#F1DFFA'};color:{'#D3A8ED' if deep else '#5E1B82'};border-radius:999px;padding:0 .16em;-webkit-box-decoration-break:clone;box-decoration-break:clone;white-space:nowrap}}
.sub{{margin-top:22px;font-size:22px;line-height:1.45;color:{'#CFCBE6' if deep else '#55555A'};max-width:500px}}
.chips{{display:flex;flex-wrap:wrap;gap:10px;margin-top:30px;max-width:520px}}
.chip{{display:inline-flex;align-items:center;gap:9px;font-size:17px;font-weight:500;padding:9px 16px 9px 14px;border-radius:999px;line-height:1}}
.chip i{{width:9px;height:9px;border-radius:50%;display:block}}
.chip.d{{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);color:#fff}}
.logo{{position:absolute;left:72px;bottom:58px;height:31px;z-index:3}}
.frame{{position:absolute;background:#fff;border:1px solid #E6E8EB;border-radius:28px;padding:10px;box-shadow:0 28px 60px rgba(43,36,88,.16),0 8px 14px rgba(43,36,88,.06);z-index:2}}
.frame img{{display:block;width:100%;border-radius:19px}}
.price{{position:absolute;left:590px;top:372px;width:300px;background:#fff;border:1px solid #E6E8EB;border-radius:20px;padding:22px 24px;box-shadow:0 24px 48px rgba(43,36,88,.16);z-index:4;color:#303034}}
.pl{{font-size:16px;color:#55555A;font-weight:500}}.pv{{font-size:48px;font-weight:600;letter-spacing:-.04em;color:#2B2458;margin-top:2px}}.pv span{{font-size:20px;letter-spacing:-.01em;color:#55555A;font-weight:500;margin-left:4px}}.ps{{font-size:15px;color:#55555A;margin-top:6px;line-height:1.35}}
.otto{{position:absolute;left:575px;bottom:-24px;height:270px;z-index:4;filter:drop-shadow(0 18px 30px rgba(43,36,88,.18))}}
.stats{{position:absolute;right:72px;top:0;bottom:0;width:400px;display:flex;flex-direction:column;justify-content:center;gap:18px;z-index:2}}
.stat{{background:{'rgba(255,255,255,.06)' if deep else '#fff'};border:1px solid {'rgba(255,255,255,.14)' if deep else '#E6E8EB'};border-radius:20px;padding:22px 28px}}
.sv{{font-size:52px;font-weight:600;letter-spacing:-.04em;line-height:1;color:{'#fff' if deep else '#2B2458'}}}.sl{{font-size:19px;margin-top:8px;color:{'#CFCBE6' if deep else '#55555A'}}}
.cards{{position:absolute;left:{leftw+96}px;right:64px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;gap:16px;z-index:2}}
.card{{background:{'rgba(255,255,255,.06)' if deep else '#fff'};border:1px solid {'rgba(255,255,255,.14)' if deep else '#E6E8EB'};border-radius:20px;padding:22px 26px;box-shadow:{'none' if deep else '0 16px 36px rgba(43,36,88,.08)'};display:flex;flex-direction:column;gap:10px}}
.cards:not(.steps) .card:nth-child(1){{margin-left:64px}}.cards:not(.steps) .card:nth-child(2){{margin-left:32px}}
.ce{{display:flex;align-items:center;gap:9px;font-size:16px;font-weight:500;color:{'#CFCBE6' if deep else '#55555A'}}}.ce i{{width:9px;height:9px;border-radius:50%}}
.ct{{font-size:23px;font-weight:600;letter-spacing:-.02em;line-height:1.25}}
.steps .card{{flex-direction:row;align-items:center;gap:20px}}
.num{{flex:none;width:52px;height:52px;border-radius:50%;background:{'#fff' if deep else '#2B2458'};color:{'#2B2458' if deep else '#fff'};display:grid;place-items:center;font-size:22px;font-weight:600}}
.cs{{font-size:17px;color:{'#CFCBE6' if deep else '#55555A'};margin-top:4px;line-height:1.35}}
</style></head><body><div class="grid"></div>
<div class="left">{f'<div class="eb">{esc(cfg["eb"])}</div>' if cfg.get('eb') else ''}<h1>{headline(h)}</h1>{sub}{f'<div class="chips">{chips}</div>' if chips else ''}</div>
{right}<img class="logo" src="{logo}"></body></html>'''
