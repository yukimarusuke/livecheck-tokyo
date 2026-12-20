#!/usr/bin/env python3
"""Static site generator for LiveCheck Tokyo. Run: python3 tools/build.py"""
import json, os, html, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=json.load(open(os.path.join(ROOT,'data/wards.json')))
M=D['meta']; W=D['wards']
import urllib.parse
P=json.load(open(os.path.join(ROOT,'data/photos.json')))
SP=json.load(open(os.path.join(ROOT,'data/sight_photos.json')))
WD=json.load(open(os.path.join(ROOT,'data/ward_dishes.json')))
LP=json.load(open(os.path.join(ROOT,'data/local_picks.json')))
FP=json.load(open(os.path.join(ROOT,'data/food_photos.json')))
AF=json.load(open(os.path.join(ROOT,'data/affiliates.json')))
import hashlib
def img(f,w=1280):
    n=f.replace(' ','_'); h=hashlib.md5(n.encode('utf-8')).hexdigest(); q=urllib.parse.quote(n)
    return f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}'
def page(f): return 'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_'))
def credit(p): return 'Photo: '+(e(p['author'])+', ' if p['author'] else '')+(e(p['license'])+', ' if p['license'] else '')+'<a href="'+page(p['file'])+'" target="_blank" rel="noopener">Wikimedia Commons</a>'
OUT=os.path.join(ROOT,'docs')
BASE='https://yukimarusuke.github.io/livecheck-tokyo'
TODAY=datetime.date.today().isoformat()
tokyo_rate=M['tokyo_crime_total_2025']/M['tokyo_population']*1000
CATS=[('violent','Serious violent crime','murder, robbery, arson, sexual assault'),('assault','Assault and threats','assault, injury, threats, extortion'),('burglary','Break-ins','homes, shops, offices'),('theft','Other theft','bicycles, shoplifting, pickpocketing'),('other','Other','fraud, keeping lost property, etc.')]
POP23=sum(x['pop'] for x in W)
AVG={k:sum(x['crime_breakdown'][k] for x in W)/POP23*1000 for k,_,_ in CATS}
for w in W:
    w['fp']=w['foreign']/w['pop']*100; w['cr']=w['crime']/w['pop']*1000
def yen(n): return '¥{:,}'.format(int(round(n)))
def e(s): return html.escape(str(s))
import subprocess
CALC250=json.loads(subprocess.run(['node','-e',"process.stdout.write(JSON.stringify(require(process.argv[1])(250000)))",os.path.join(ROOT,'docs/assets/calc.js')],capture_output=True,text=True,check=True).stdout)
CALC40=json.loads(subprocess.run(['node','-e',"process.stdout.write(JSON.stringify(require(process.argv[1])(250000,{age40:true})))",os.path.join(ROOT,'docs/assets/calc.js')],capture_output=True,text=True,check=True).stdout)
def faq_html(items,title='Frequently asked questions'):
    return '<h2 id="faq">'+e(title)+'</h2><div class="faq">'+''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in items)+'</div>'
def faq_ld(items): return {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in items]}
HEAD0='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="EGa3n8NXKTt0AHpIV3Uw2oHDX2GeTnCiovAr9zbWNuE">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:image" content="'+BASE+'/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">{ld}
<link rel="stylesheet" href="{rel}assets/style.css"></head><body>
<header class="top"><div class="wrap"><a class="logo" href="{rel}index.html">LiveCheck<span>.tokyo</span></a><nav><a href="{rel}index.html#compare">Wards</a><a href="{rel}compare.html">Compare</a><a href="{rel}guide/index.html">Guides</a><a href="{rel}about.html">About</a></nav></div></header>'''
HEAD0=HEAD0.replace("'+BASE+'",BASE)
def jl(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
class _H(str):
    def format(self,ld='',**k): return str.format(self,ld=ld,**k)
HEAD=_H(HEAD0)
def foot(rel,extra=''): return f'''<footer><div class="wrap">
<p>Data: {e(M['population_source'])}; {e(M['crime_source'])}; {e(M['rent_source'])}. Pay calculation uses FY2026 rates from the Japan Health Insurance Association (Tokyo), MHLW and the National Tax Agency.</p>
<p>All figures are estimates for guidance only, not tax or legal advice. <a href="{rel}about.html">Method, sources and privacy</a>. Updated {TODAY}.</p></div></footer>
<script src="{rel}assets/calc.js"></script><script src="{rel}assets/app.js"></script>{extra}</body></html>'''
CALC='''<section class="calc" id="calc" data-rent="{rent}">
<div class="kicker" style="color:#2F4BD6">TAKE-HOME PAY CALCULATOR</div>
<h2 style="margin:4px 0 0">What you really keep{where}</h2>
<label for="sal">Monthly salary (yen, before tax)</label>
<input id="sal" inputmode="numeric" value="250,000" autocomplete="off">
<div class="seg" role="group" aria-label="Year in Japan"><button id="b1" class="on" type="button">Year 1</button><button id="b2" type="button">Year 2+</button></div>
<div class="seg" role="group" aria-label="Your age"><button id="a1" class="on" type="button">Under 40</button><button id="a2" type="button">Age 40–64</button></div>
<div class="keep"><span style="font-weight:600">You keep</span><b id="keep">¥0</b></div>
<div class="row"><span>Health insurance</span><b id="hi"></b></div>
<div class="row" id="carow" hidden><span>Long-term care insurance</span><b id="ca"></b></div>
<div class="row"><span>Pension</span><b id="pe"></b></div>
<div class="row"><span>Employment insurance</span><b id="em"></b></div>
<div class="row"><span>Income tax</span><b id="it"></b></div>
<div class="row"><span>Resident tax</span><b id="rt"></b></div>
{afterrent}
<div class="warn" id="y2note" hidden><b>Year-2 shock:</b> resident tax starts in your second year in Japan, based on last year's income. Your take-home drops even if your salary stays the same. <a href="{rel}guide/resident-tax.html">Why this happens</a></div>
<p class="note">FY2026 insurance rates, <span id="txy">'''+str(CALC250['year'])+'''</span> income tax tables. Company employee in Tokyo (Kyokai Kenpo), no dependents, no bonus. Resident tax assumes the same salary last year. Take-home is the same in all 23 wards; rent is what changes.</p>
</section>'''
def write(path,s):
    p=os.path.join(OUT,path); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(s)
# index
rows=''.join(f'<tr data-rent="{w["rent"]}"><td><a href="ward/{w["slug"]}.html">{e(w["en"])}</a> <span style="color:#3D4454;font-size:13px">{e(w["ja"])}</span></td><td data-v="{w["rent"]}">{yen(w["rent"])}</td><td class="left" data-v="0">–</td><td data-v="{w["cr"]:.2f}">{w["cr"]:.1f}</td><td data-v="{w["fp"]:.2f}">{w["fp"]:.1f}%</td><td data-v="{w["pop"]}">{w["pop"]:,}</td></tr>' for w in W)
cheap=min(W,key=lambda x:x['rent']); dear=max(W,key=lambda x:x['rent'])
HFAQ=[
 ('How much do I take home from ¥250,000 a month in Tokyo?',f"About {yen(CALC250['y1'])} a month in your first year and about {yen(CALC250['y2'])} from your second year, when resident tax starts. This is for a company employee in Tokyo (Kyokai Kenpo), under 40, no dependents and no bonus, using FY2026 rates. Health insurance is {yen(CALC250['health'])}, pension {yen(CALC250['pension'])}, employment insurance {yen(CALC250['emp'])} and income tax {yen(CALC250['itax'])}."),
 ('Why does my take-home pay drop in my second year in Japan?',f"Resident tax is charged on the previous year's income, so most people who arrive from abroad pay none in their first year. From the second year it is taken from your salary every month. On ¥250,000 a month it is about {yen(CALC250['rtax'])} a month, assuming the same salary last year."),
 ('Is take-home pay different in each Tokyo ward?','No. Health insurance, pension, employment insurance, income tax and the standard resident tax rate are the same in all 23 wards, so your take-home pay is the same. What changes is rent.'),
 ('Which ward has the cheapest and the most expensive rent?',f"In the {M['rent_year']} Housing and Land Survey, average rent for all rental homes was lowest in {cheap['en']} ({yen(cheap['rent'])} a month) and highest in {dear['en']} ({yen(dear['rent'])}). The 23-ward average was {yen(M['wards23_rent_avg'])}. These averages include older and public housing, so new listings usually cost more."),
 ('Do the crime numbers show which areas are safe?',f"They show reported offences per 1,000 residents in {M['crime_year']}. Wards with many offices, stations or visitors, such as Chiyoda, Chuo and Shibuya, show higher rates because crimes against workers and visitors are counted too, while the number of residents is small. The Tokyo average was {tokyo_rate:.1f} per 1,000."),
 ('Where does the data come from?',f"Population: {M['population_source']}. Crime: {M['crime_source']}. Rent: {M['rent_source']}. Pay: FY2026 rates from the Japan Health Insurance Association (Tokyo), the Ministry of Health, Labour and Welfare and the National Tax Agency."),
]
idx=HEAD.format(title='LiveCheck Tokyo – Take-home pay, rent and safety in all 23 wards',desc='Compare Tokyo\'s 23 wards for foreign residents: real take-home pay after tax and insurance, money left after rent, safety and foreign population. Official data.',canon=BASE+'/',rel='',ld=jl({'@context':'https://schema.org','@graph':[faq_ld(HFAQ),{'@type':'Dataset','name':'Tokyo 23 wards: rent, reported crime and foreign residents','description':'Average rent, reported penal-code offences per 1,000 residents, population and foreign residents for each of Tokyo\'s 23 special wards, compiled from official Japanese statistics.','url':BASE+'/','isAccessibleForFree':True,'spatialCoverage':{'@type':'Place','name':'Tokyo 23 special wards, Japan'},'dateModified':TODAY,'citation':[M['population_source'],M['crime_source'],M['rent_source']],'variableMeasured':['Average monthly rent (yen)','Reported crimes per 1,000 residents','Foreign residents (%)','Population']}]}))+f'''
<section class="hero photo has" style="background-image:url('{img(P["shibuya"]["file"])}')"><div class="shade"><div class="wrap"><div class="kicker">FOR PEOPLE MOVING TO TOKYO</div><h1>Where in Tokyo can you afford to live?</h1><p>See your real take-home pay after tax and insurance, then how much is left after rent in each of the 23 wards. Built on official Japanese data.</p><div class="hcredit">{e(P["shibuya"]["caption"])} · {credit(P["shibuya"])}</div></div></div></section>
<main class="wrap">
{CALC.format(rent='',where='',afterrent='',rel='')}
<h2 id="compare">Compare the 23 wards</h2>
<p class="note" style="margin-top:0">Tap a column to sort. "Left after rent" uses your salary above and the ward's average rent.</p>
<div class="tbl"><table id="wt"><thead><tr><th><button type="button" data-k="0">Ward</button></th><th><button type="button" data-k="1">Avg rent</button></th><th><button type="button" data-k="2">Left after rent</button></th><th><button type="button" data-k="3">Crimes /1,000</button></th><th><button type="button" data-k="4">Foreign residents</button></th><th><button type="button" data-k="5">Population</button></th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Rent: average for all rental homes in {M['rent_year']} (includes public housing, so it is lower than new listings). Crimes: reported offences in {M['crime_year']} per 1,000 residents; business and tourist areas with few residents (Chiyoda, Shibuya, Chuo) look higher because crimes against workers and visitors are counted too. Tokyo average: {tokyo_rate:.1f}.</p>
'''+faq_html(HFAQ)+'''
</main>'''+foot('')
def square_ad(key='budget_rooms_banner_square'):
    q=AF.get(key,{})
    if not q.get('enabled'): return ''
    return f'<div class="ad" style="text-align:center"><span class="pr">PR</span><div class="adt" style="padding-right:0">Looking for cheaper rent?</div><a href="{e(q["url"])}" target="_blank" rel="sponsored nofollow noopener" style="display:inline-block;margin-top:8px"><img src="{e(q["img"])}" width="300" height="250" alt="Sponsored banner: budget rental rooms" style="max-width:100%;height:auto"></a><img src="{e(q["pixel"])}" width="1" height="1" alt="" style="position:absolute;width:1px;height:1px;opacity:0"></div>'
idx=idx.replace('</main>',square_ad()+'</main>',1)
b=AF.get('furnished_rooms_banner',{})
if b.get('enabled'):
    bn=f'<div class="ad" style="text-align:center"><span class="pr">PR</span><div class="adt" style="padding-right:0">Moving to Tokyo? Skip deposit and key money</div><p style="margin:8px 0">Rooms with ¥0 deposit, key money and agency fee (Japanese site).</p><a href="{e(b["url"])}" target="_blank" rel="sponsored nofollow noopener"><img src="{e(b["img"])}" width="{b["w"]}" height="{b["h"]}" alt="XROSS ONE ROOM – no deposit, no key money" style="max-width:100%;height:auto"></a><img src="{e(b["pixel"])}" width="1" height="1" alt="" style="position:absolute;width:1px;height:1px;opacity:0"></div>'
    idx=idx.replace('</main>',bn+'</main>',1)
write('index.html',idx)
# ward pages
R=AF['_rules']; AVGR=M['wards23_rent_avg']
def pick_ad(w):
    if AF.get('by_ward',{}).get(w['slug'],{}).get('enabled'): return AF['by_ward'][w['slug']]
    g='high_rent' if w['rent']>AVGR else 'low_rent'
    keys=[k for k in R[g] if AF.get(k,{}).get('enabled')]
    peers=sorted([x for x in W if (x['rent']>AVGR)==(w['rent']>AVGR) and not AF.get('by_ward',{}).get(x['slug'])],key=lambda x:x['rent'])
    return AF[keys[peers.index(w)%len(keys)]]
for w in W:
    sim=sorted([x for x in W if x is not w],key=lambda x:abs(x['rent']-w['rent']))[:3]
    cheaper=sorted([x for x in W if x['rent']<w['rent']],key=lambda x:-x['rent'])[:2]
    links=''.join(f'<a href="{x["slug"]}.html">{e(x["en"])} · {yen(x["rent"])}</a>' for x in sim+[c for c in cheaper if c not in sim])
    cb=w['crime_breakdown']; mx=max(max(cb[k]/w['pop']*1000,AVG[k]) for k,_,_ in CATS)
    bars=''.join(f'<div class="bar"><div class="t"><span><b>{lab}</b> <span style="color:#3D4454;font-size:13px">{sub}</span></span><b>{cb[k]/w["pop"]*1000:.2f}</b></div><div class="g"><i style="width:{cb[k]/w["pop"]*1000/mx*100:.1f}%"></i><u style="left:{AVG[k]/mx*100:.1f}%"></u></div></div>' for k,lab,sub in CATS)
    ph=P[w['slug']]
    def card(t,first):
        mq=urllib.parse.quote_plus(t+' Tokyo')
        p=ph if first else SP.get(t)
        pic=f'<div class="si"><img src="{img(p["file"],960)}" alt="{e(p["caption"])}" loading="lazy"></div>' if p else ''
        cap=f'<div class="sx">{e(p["caption"])}</div><div class="sc">{credit(p)}</div>' if p else ''
        return f'<div class="sight">{pic}<div class="sb"><div class="st">{e(t)}</div>{cap}<a href="https://www.google.com/maps/search/?api=1&amp;query={mq}" target="_blank" rel="noopener" style="font-size:14px;font-weight:700">Open in Google Maps</a></div></div>'
    sightcards=''.join(card(t,i==0) for i,t in enumerate(w['sights']))
    q=w['en'].replace(' ','+')
    def fcard(f):
        p=WD.get(w['slug'],{}).get(f) or FP[f]
        return f'<a class="food" href="https://www.google.com/maps/search/?api=1&amp;query={f.replace(" ","+")}+{q}+Tokyo" target="_blank" rel="noopener"><img src="{img(p["file"],960)}" alt="{e(p["caption"])}" loading="lazy"><span class="fn">{e(f)}</span>'+(f'<span class="fs">📍 {e(p["shop"])}</span><span class="fx">{e(p["shopnote"])}</span>' if p.get("shop") else '')+f'<span class="fg">See places in {e(w["en"])} →</span></a>'
    food=''.join(fcard(f) for f in FP)
    lp=LP.get(w['slug'])
    pick=(f'<div class="pick"><img src="{img(lp["file"],960)}" alt="{e(lp["shop"])}" loading="lazy"><div class="pb"><div class="pl">Local pick in {e(w["en"])}</div><div class="pn">{e(lp["shop"])}</div><p>{e(lp["note"])}</p><a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query={urllib.parse.quote_plus(lp["q"])}" target="_blank" rel="noopener">See it on Google Maps (hours, reviews)</a><div class="sc">{credit(lp)}. Shops change, so check it is open.</div></div></div>') if lp else ''
    foodcredit='Food photos: '+'; '.join(f'{e(k)} – '+credit(WD.get(w['slug'],{}).get(k) or v).replace('Photo: ','') for k,v in FP.items())
    a=pick_ad(w)
    ctx=f'<p style="margin:-4px 0 12px;font-weight:700">For comparison: average rent in {e(w["en"])} is {yen(w["rent"])} a month.</p>'
    bw=AF.get('furnished_rooms_banner_wide',{})
    _bs=[x for x in W if pick_ad(x) is a]
    bb=(a.get('banner_b') if a.get('banner_b') and _bs.index(w)%2 else a.get('banner')) or (bw if bw.get('enabled') and a.get('advertiser')=='XROSS ONE ROOM' else None)
    wbn=(f'<a href="{e(bb["url"])}" target="_blank" rel="sponsored nofollow noopener" style="display:block;margin-top:12px"><img src="{e(bb["img"])}" width="{bb.get("w",468)}" height="{bb.get("h",60)}" alt="Sponsored banner" style="max-width:100%;height:auto"></a><img src="{e(bb["pixel"])}" width="1" height="1" alt="" style="position:absolute;width:1px;height:1px;opacity:0">') if bb else ''
    ad=(f'<div class="ad"><span class="pr">PR</span><div class="adt">{e(a["title"])}</div><p>{e(a["body"])}</p>{ctx}<a class="btn" href="{e(a["url"])}" target="_blank" rel="sponsored nofollow noopener">{e(a["cta"])}</a>'+(f'<img src="{e(a["pixel"])}" width="1" height="1" alt="" style="position:absolute;width:1px;height:1px;opacity:0">' if a.get("pixel") else '')+f'{wbn}</div>') if a.get('enabled') else ''
    diff=w['rent']-M['wards23_rent_avg']
    rentline=f'{yen(abs(diff))} {"above" if diff>0 else "below"} the 23-ward average'
    after='<div class="row" style="margin-top:8px;border-top:1px solid #E3E6EC;padding-top:10px"><span>Left after average rent</span><b id="left"></b></div>'
    rank=sorted(W,key=lambda x:x['rent']).index(w)+1
    ttl=sum(cb.values()) or 1; top=max(CATS,key=lambda c:cb[c[0]])
    WFAQ=[
     (f"How much is rent in {w['en']}, Tokyo?",f"Average rent for all rental homes in {w['en']} was {yen(w['rent'])} a month in the {M['rent_year']} Housing and Land Survey, {rentline}. It is number {rank} of 23 from the cheapest. The average includes older and public housing, so new listings usually cost more."),
     (f"How much is left after rent in {w['en']} on ¥250,000 a month?",f"Take-home pay is about {yen(CALC250['y1'])} in year 1 and {yen(CALC250['y2'])} from year 2 (company employee, Kyokai Kenpo Tokyo, under 40, no dependents, FY2026 rates). After the average rent of {yen(w['rent'])}, about {yen(CALC250['y1']-w['rent'])} is left in year 1 and {yen(CALC250['y2']-w['rent'])} from year 2."),
     (f"What do the crime figures for {w['en']} mean?",f"{w['en']} had {w['crime']:,} reported offences in {M['crime_year']}, or {w['cr']:.1f} per 1,000 residents (Tokyo average {tokyo_rate:.1f}). The largest group was {top[1].lower()} ({cb[top[0]]/ttl*100:.0f}%). Crimes against people who work in or visit the ward are counted too, so business and station areas show higher rates."),
     (f"How many foreign residents live in {w['en']}?",f"{w['foreign']:,} of {w['pop']:,} residents ({w['fp']:.1f}%) were foreign residents on {datetime.date.fromisoformat(M['population_asof']).strftime('%B %-d, %Y')}, according to the Tokyo Metropolitan Government's Resident Basic Register."),
    ]
    pg=HEAD.format(title=f'Living in {w["en"]}, Tokyo – take-home pay, rent and safety',desc=f'{w["en"]} ward ({w["ja"]}): average rent {yen(w["rent"])}, {w["fp"]:.1f}% foreign residents, {w["cr"]:.1f} crimes per 1,000 people. Calculate your take-home pay and what is left after rent.',canon=f'{BASE}/ward/{w["slug"]}.html',rel='../',ld=jl({'@context':'https://schema.org','@graph':[{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'LiveCheck Tokyo','item':BASE+'/'},{'@type':'ListItem','position':2,'name':w['en'],'item':f'{BASE}/ward/{w["slug"]}.html'}]},faq_ld(WFAQ)]}))+f'''
<section class="hero photo has" style="background-image:url('{img(P[w["slug"]]["file"])}')"><div class="shade"><div class="wrap"><div class="kicker">TOKYO · {e(w["ja"])}</div><h1>{e(w["en"])} City</h1><p>One of Tokyo's 23 special wards. Population {w["pop"]:,}, of which {w["foreign"]:,} are foreign residents.</p><div class="hcredit">{e(P[w["slug"]]["caption"])} · {credit(P[w["slug"]])}</div></div></div></section>
<main class="wrap">
<div class="grid">
<div class="card"><div class="l">Average rent</div><div class="v">{yen(w["rent"])}</div><div class="s">per month · {rentline}</div></div>
<div class="card"><div class="l">Safety</div><div class="v">{w["cr"]:.1f}</div><div class="s">crimes per 1,000 people (Tokyo {tokyo_rate:.1f})</div></div>
<div class="card"><div class="l">Foreign residents</div><div class="v">{w["fp"]:.1f}%</div><div class="s">{w["foreign"]:,} people</div></div>
<div class="card"><div class="l">Population</div><div class="v">{w["pop"]:,}</div><div class="s">as of Jan 1, 2026</div></div>
</div>
{CALC.format(rent=w["rent"],where=" in "+e(w["en"]),afterrent=after,rel="../")}
{ad}
<h2>Safety in detail</h2>
<div class="bars">{bars}
<p class="note">Reported offences per 1,000 residents in {M['crime_year']}. The black line is the 23-ward average. {w["crime"]:,} crimes in total. Counts include crimes against people who work in or visit the ward, so areas with many offices, stations or tourists score higher than their residential streets.</p></div>
<h2>Things to see</h2>
<div class="sights">{sightcards}</div>
<p class="note">Photos from Wikimedia Commons under free licences, credited to each photographer.</p>
<h2>Food nearby</h2>
<p style="margin:0">Famous Tokyo spots for each dish, and a tap away: real places, photos and reviews in {e(w["en"])} on Google Maps.</p>
{pick}<div class="foods">{food}</div>
<p class="note">{foodcredit}</p>
<h2>See the streets</h2>
<div class="chips"><a href="https://www.youtube.com/results?search_query={e((w["en"]+" Tokyo walk").replace(" ","+"))}" target="_blank" rel="noopener">Walking videos on YouTube</a><a href="https://www.google.com/maps/search/?api=1&amp;query={e(w["en"])}+City+Tokyo" target="_blank" rel="noopener">Map of {e(w["en"])}</a></div>
<h2>Rent</h2>
<p>Average rent covers all rental homes in {M['rent_year']}, including older and public housing. New listings are usually higher.</p>
<h2>Wards with similar or lower rent</h2>
<div class="links">{links}</div>
<p style="margin-top:20px;display:flex;gap:8px;flex-wrap:wrap"><a class="btn" href="../compare.html?a={w["slug"]}&amp;b={sim[0]["slug"]}">Compare {e(w["en"])} side by side</a><a class="btn" href="../index.html#compare">All 23 wards</a></p>
'''+faq_html(WFAQ,"Questions about "+w["en"])+'''
</main>'''+foot('../')
    write(f'ward/{w["slug"]}.html',pg)
# compare two wards
CD={w['slug']:{'en':w['en'],'ja':w['ja'],'rent':w['rent'],'cr':round(w['cr'],2),'fp':round(w['fp'],2),'pop':w['pop'],'foreign':w['foreign'],'cb':{k:round(w['crime_breakdown'][k]/w['pop']*1000,2) for k,_,_ in CATS}} for w in W}
opts=''.join(f'<option value="{w["slug"]}">{e(w["en"])} ({e(w["ja"])})</option>' for w in sorted(W,key=lambda x:x['en']))
crows=''.join(f'<tr><td>{lab}<br><span style="color:#3D4454;font-size:13px">{sub}</span></td><td id="a_{k}"></td><td id="b_{k}"></td></tr>' for k,lab,sub in CATS)
cmp=HEAD.format(title='Compare two Tokyo wards side by side – rent, take-home pay, safety',desc='Pick any two of Tokyo\'s 23 wards and compare average rent, money left after rent, reported crime per 1,000 residents and foreign residents. Official data.',canon=BASE+'/compare.html',rel='',ld=jl({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'LiveCheck Tokyo','item':BASE+'/'},{'@type':'ListItem','position':2,'name':'Compare two wards','item':BASE+'/compare.html'}]}))+f'''
<main class="wrap" style="padding-top:20px"><h1>Compare two wards</h1>
<p style="margin-top:0">Choose two wards and your monthly salary. Take-home pay is the same everywhere in Tokyo; rent is what changes.</p>
<div class="calc" id="cmpbox">
<div class="cmpsel"><label>Ward A<select id="wa">{opts}</select></label><label>Ward B<select id="wb">{opts}</select></label></div>
<label for="csal">Monthly salary (yen, before tax)</label><input id="csal" inputmode="numeric" value="250,000" autocomplete="off">
<label for="cage">Age</label><select id="cage"><option value="">Under 40</option><option value="40">40–64</option></select>
<p class="note" id="ckeep"></p>
</div>
<div class="tbl"><table class="cmp"><thead><tr><th></th><th id="ha"></th><th id="hb"></th></tr></thead><tbody>
<tr><td><b>Average rent</b></td><td id="a_rent"></td><td id="b_rent"></td></tr>
<tr><td><b>Left after rent</b><br><span style="color:#3D4454;font-size:13px">year 1 / year 2+</span></td><td id="a_left"></td><td id="b_left"></td></tr>
<tr><td><b>Crimes per 1,000 residents</b></td><td id="a_cr"></td><td id="b_cr"></td></tr>
{crows}
<tr><td><b>Foreign residents</b></td><td id="a_fp"></td><td id="b_fp"></td></tr>
<tr><td><b>Population</b></td><td id="a_pop"></td><td id="b_pop"></td></tr>
<tr><td></td><td id="a_link"></td><td id="b_link"></td></tr>
</tbody></table></div>
<p class="note">Rent: average for all rental homes in {M['rent_year']} (includes public housing, so new listings are usually higher). Crimes: reported offences in {M['crime_year']} per 1,000 residents, Tokyo average {tokyo_rate:.1f}. Wards with many offices, stations or visitors show higher rates because crimes against workers and visitors are counted too. Take-home: company employee, Kyokai Kenpo Tokyo, no dependents, no bonus, FY2026 rates.</p>
</main>
<script>var CD={json.dumps(CD,ensure_ascii=False)};</script>'''+foot('','<script src="assets/compare.js"></script>')
cmp=cmp.replace('</main>',square_ad('budget_rooms_banner_square_b')+'</main>',1)
write('compare.html',cmp)

# guides (numbers come from calc.js at build time)
SAMPLES=[200000,250000,300000,400000,500000]
CS={x:json.loads(subprocess.run(['node','-e',"process.stdout.write(JSON.stringify(require(process.argv[1])(+process.argv[2])))",os.path.join(ROOT,'docs/assets/calc.js'),str(x)],capture_output=True,text=True,check=True).stdout) for x in SAMPLES}
def bc(name,path): return jl({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'LiveCheck Tokyo','item':BASE+'/'},{'@type':'ListItem','position':2,'name':'Guides','item':BASE+'/guide/index.html'}]+([{'@type':'ListItem','position':3,'name':name,'item':BASE+'/'+path}] if path else [])})
ASSUME='Company employee in Tokyo (Kyokai Kenpo), under 40, no dependents, no bonus, FY2026 rates, same salary all of the previous year.'
GUIDES=[('resident-tax.html','The year-2 resident tax shock','Why take-home pay drops in your second year in Japan, and how much.'),('payslip.html','How to read a Japanese payslip','Every line of a typical 給与明細 explained in English, with a worked example.'),('pension-refund.html','Pension refund when leaving Japan','Who can claim the lump-sum withdrawal payment, how much it is, and what you give up.')]
gi=HEAD.format(title='Guides for living and working in Tokyo – LiveCheck Tokyo',desc='Plain-English guides for people working in Tokyo: the year-2 resident tax shock, how to read a Japanese payslip and the pension refund when leaving Japan.',canon=BASE+'/guide/index.html',rel='../',ld=bc('',''))+'<main class="wrap" style="padding-top:20px"><h1>Guides</h1><p style="margin-top:0">Plain-English explanations for people who work in Tokyo. Numbers are calculated with the same method as the take-home pay calculator.</p><div class="links">'+''.join(f'<a href="{f}"><b>{e(t)}</b><br><span style="font-weight:400">{e(d)}</span></a>' for f,t,d in GUIDES)+'</div></main>'+foot('../')
write('guide/index.html',gi)
r=CALC250
rt_rows=''.join(f'<tr><td>{yen(x)}</td><td>{yen(CS[x]["y1"])}</td><td>{yen(CS[x]["y2"])}</td><td>−{yen(CS[x]["rtax"])}</td></tr>' for x in SAMPLES)
RFAQ=[
 ('Why do I pay no resident tax in my first year in Japan?','Resident tax is charged on the previous calendar year\'s income (January to December) by the city or ward where you lived on January 1. If you were not living in Japan on January 1, or had no Japanese income the year before, there is usually nothing to charge yet.'),
 ('When does resident tax start to come out of my salary?','For company employees it is normally taken from salary in 12 monthly instalments from June to the following May. So the first deduction usually appears in a June payslip, based on the income of the year before.'),
 ('How much is resident tax on ¥250,000 a month?',f"About {yen(CS[250000]['rtax'])} a month ({yen(CS[250000]['rtax']*12)} a year), so take-home drops from about {yen(CS[250000]['y1'])} to {yen(CS[250000]['y2'])}. {ASSUME}"),
 ('Do I still pay resident tax if I leave Japan?','Yes. If you lived in Japan on January 1, you owe that year\'s resident tax even if you leave during the year. Ask your employer or ward office how the remaining amount will be paid before you go.'),
]
rp=HEAD.format(title='The year-2 resident tax shock in Japan – how much your take-home drops',desc=f"Resident tax starts in your second year in Japan. On ¥250,000 a month it is about {yen(CS[250000]['rtax'])} a month. See when it starts, why, and how much for your salary.",canon=BASE+'/guide/resident-tax.html',rel='../',ld=jl({'@context':'https://schema.org','@graph':[faq_ld(RFAQ)]})+bc('The year-2 resident tax shock','guide/resident-tax.html'))+f"""
<main class="wrap" style="padding-top:20px"><div class="kicker" style="color:#2F4BD6">GUIDE</div><h1>The year-2 resident tax shock</h1>
<p style="margin-top:0">Many people who move to Japan see their take-home pay fall in their second year, even though their salary did not change. The reason is <b>resident tax</b> (住民税, <i>jūminzei</i>).</p>
<h2>What happens</h2>
<p>Resident tax is a local tax paid to your ward and to Tokyo. It is calculated on <b>last year's income</b> and charged by the ward where you lived on <b>January 1</b>. In your first year, there is usually no Japanese income from the year before, so nothing is deducted. From the second year, the tax on your first year's income is taken from your salary every month, normally from <b>June to the following May</b>.</p>
<p>In the 23 wards the standard rate is about 10% of taxable income (6% special ward tax plus 4% Tokyo tax), plus a small flat amount of ¥5,000 a year (including the ¥1,000 forest environment tax).</p>
<h2>How much it is</h2>
<div class="tbl"><table><thead><tr><th>Salary</th><th>Take-home<br>year 1</th><th>Take-home<br>year 2+</th><th>Resident<br>tax / month</th></tr></thead><tbody>{rt_rows}</tbody></table></div>
<p class="note">{ASSUME} Estimates; your bill can differ if your income, deductions or address changed.</p>
<h2>Example: when does it start?</h2>
<p>Say you arrive in April 2026. On January 1, 2026 you did not live in Japan, so there is no resident tax for the year starting June 2026. On January 1, 2027 you live in Tokyo, so the ward charges tax on your April–December 2026 income, deducted from June 2027. Because that covers only nine months of income, the first bill is usually smaller; the full amount in the table above starts a year later.</p>
<h2>What you can do</h2>
<ul><li>Budget with the <b>year 2+</b> figure from the start. Use the <a href="../index.html#calc">calculator</a> and press "Year 2+".</li>
<li>If you change jobs or stop working, check with your new employer or ward office how the remaining resident tax will be paid, because it may switch to bills you pay yourself.</li>
<li>If you plan to leave Japan, ask your ward office before you go how to settle the remaining tax.</li></ul>
{faq_html(RFAQ)}
<p class="note">Sources: Local Tax Act rules on individual inhabitant tax as explained by the Tokyo Metropolitan Government Bureau of Taxation; calculation method on the <a href="../about.html">About page</a>. Not tax advice.</p>
<p><a href="payslip.html">Next: how to read a Japanese payslip →</a></p>
</main>"""+foot('../')
write('guide/resident-tax.html',rp)
hs=r['hs']
ps_rows=[('基本給','Base salary','Your monthly salary before anything is taken off.',yen(250000)),
 ('総支給額','Total pay','Base salary plus allowances (overtime, commuting, etc.). Here only base salary.',yen(250000)),
 ('健康保険','Health insurance',f"9.85% of your standard monthly remuneration ({yen(hs)}), split 50/50 with the employer. The child and child-raising support levy (0.23%, split) is included here; some payslips show it on its own line.",'−'+yen(r['health'])),
 ('介護保険','Long-term care insurance',f"Ages 40 to 64 only: 1.62% of the standard monthly remuneration, split 50/50. Some payslips add it to health insurance.",f"¥0<br><small>age 40–64: −{yen(CALC40['care'])}</small>"),
 ('厚生年金','Employees\' pension',f"18.3% of the standard monthly remuneration ({yen(hs)}), split 50/50 with the employer.",'−'+yen(r['pension'])),
 ('雇用保険','Employment insurance','0.5% of your actual pay (worker share, FY2026).','−'+yen(r['emp'])),
 ('所得税','Income tax','Withheld every month by the National Tax Agency method, after social insurance is taken off. Settled once a year in the year-end adjustment (年末調整).','−'+yen(r['itax'])),
 ('住民税','Resident tax','Zero in your first year; from the second year based on last year\'s income.',f"¥0<br><small>year 2+: −{yen(r['rtax'])}</small>"),
 ('控除合計','Total deductions','Everything taken off above.',f"−{yen(250000-r['y1'])}"),
 ('差引支給額','Take-home pay','What is paid into your bank account.',f"{yen(r['y1'])}<br><small>year 2+: {yen(r['y2'])}</small>")]
pr=''.join(f'<tr><td><b>{a}</b><br>{e(b)}</td><td>{e(c)}</td><td>{d}</td></tr>' for a,b,c,d in ps_rows)
PFAQ=[
 ('Why is health insurance not exactly 9.85% of my salary divided by two?',f"Health insurance and pension are charged on a standard monthly remuneration (標準報酬月額), a fixed step close to your pay, not on your exact salary. A ¥250,000 salary falls in the {yen(hs)} step."),
 ('What is the difference between 総支給額 and 差引支給額?','総支給額 is your total pay before deductions. 差引支給額 is what is left after social insurance and taxes, the amount paid into your account.'),
 ('Why does my income tax change in December or January?','Income tax withheld each month is an estimate. In the year-end adjustment (年末調整) your employer recalculates the tax for the whole year and refunds or collects the difference, usually in the December or January payslip.'),
]
pp=HEAD.format(title='How to read a Japanese payslip (給与明細) – line by line in English',desc=f"Every line of a Japanese payslip explained in English: 健康保険, 厚生年金, 雇用保険, 所得税, 住民税. Worked example for ¥250,000 a month: take-home {yen(r['y1'])}.",canon=BASE+'/guide/payslip.html',rel='../',ld=jl({'@context':'https://schema.org','@graph':[faq_ld(PFAQ)]})+bc('How to read a Japanese payslip','guide/payslip.html'))+f"""
<main class="wrap" style="padding-top:20px"><div class="kicker" style="color:#2F4BD6">GUIDE</div><h1>How to read a Japanese payslip</h1>
<p style="margin-top:0">A Japanese payslip (給与明細, <i>kyūyo meisai</i>) usually has three blocks: attendance (勤怠), pay (支給) and deductions (控除). Here is what each common line means, with a worked example for a monthly salary of ¥250,000.</p>
<div class="tbl"><table class="gt"><thead><tr><th>Line</th><th>What it is</th><th>Example</th></tr></thead><tbody>{pr}</tbody></table></div>
<p class="note">{ASSUME} Layouts and names differ between employers; allowances such as commuting (通勤手当) or overtime (時間外手当) add to total pay. Estimates, not tax advice.</p>
<h2>Social insurance vs tax</h2>
<p>The first four deductions are social insurance (社会保険). They pay for your health care, pension and unemployment benefits, and your employer pays about the same amount again. The last two are taxes. Income tax goes to the national government; resident tax goes to your ward and Tokyo.</p>
<p>Try your own salary in the <a href="../index.html#calc">take-home pay calculator</a>.</p>
{faq_html(PFAQ)}
<p class="note">Sources: Japan Health Insurance Association FY2026 rates (Tokyo), Ministry of Health, Labour and Welfare FY2026 employment insurance rates, National Tax Agency {r['year']} withholding method. See the <a href="../about.html">About page</a>.</p>
<p><a href="resident-tax.html">Related: the year-2 resident tax shock →</a><br><a href="pension-refund.html">Leaving Japan? Pension refund →</a></p>
</main>"""+foot('../')
write('guide/payslip.html',pp)
# guide: pension refund (rules checked 2026-12-20: JPS claim form Sept 2026 and 脱退一時金の制度 page, MHLW 2025 reform material)
PR_T=[(6,'6–11',0.5),(12,'12–17',1.1),(24,'24–29',2.2),(36,'36–41',3.3),(48,'48–53',4.4),(60,'60 or more',5.5)]
def pr_calc(m): g=int(round(hs*m)); t=int(g*0.2042+1e-6); return g,t,g-t
pr_rows=''.join(f'<tr><td>{lab}</td><td>× {m}</td><td>{yen(pr_calc(m)[0])}</td><td>−{yen(pr_calc(m)[1])}</td><td>{yen(pr_calc(m)[2])}</td></tr>' for _,lab,m in PR_T)
JPS='https://www.nenkin.go.jp/international/english/japanese-system/benefit/payment.html'
JPSF='https://www.nenkin.go.jp/international/english/japanese-system/benefit/payment.files/A.pdf'
JPSJ='https://www.nenkin.go.jp/service/jukyu/seido/sonota-kyufu/dattai-ichiji/20150406.html'
MHR='https://www.mhlw.go.jp/content/12401000/001592624.pdf'
LFAQ=[
 ('How much pension do I get back when I leave Japan?',f"For employees' pension it is your average standard monthly pay (including bonuses) times a multiplier from 0.5 (6–11 months) to 5.5 (60 months or more). On ¥250,000 a month with no bonus, three years of coverage gives about {yen(pr_calc(3.3)[0])} before tax."),
 ('What is the deadline?','Two years from the day you no longer have an address in Japan. After that you cannot claim.'),
 ('Can I claim if I paid into the pension for 10 years or more?','No. With 120 months or more you qualify for a Japanese old-age pension later instead, so the lump sum is not available. Periods in a partner country can count toward the 120 months under some social security agreements.'),
 ('Is tax taken from the payment?',"Yes, for employees' pension: 20.42% income tax is withheld. You can file a Japanese tax return to ask for a refund, through a tax agent who lives in Japan. Nothing is withheld from the national pension lump sum."),
]
lp_=HEAD.format(title='Pension refund when leaving Japan – how much and how to claim',desc=f"The lump-sum withdrawal payment (脱退一時金) in plain English: who can claim, how much you get, the 20.42% tax, the 2-year deadline and what you give up.",canon=BASE+'/guide/pension-refund.html',rel='../',ld=jl({'@context':'https://schema.org','@graph':[faq_ld(LFAQ)]})+bc('Pension refund when leaving Japan','guide/pension-refund.html'))+f"""
<main class="wrap" style="padding-top:20px"><div class="kicker" style="color:#2F4BD6">GUIDE</div><h1>Pension refund when leaving Japan</h1>
<p style="margin-top:0">If you worked in Japan and leave before you qualify for a Japanese pension, you may be able to claim part of your contributions back. It is called the <b>lump-sum withdrawal payment</b> (脱退一時金, <i>dattai ichijikin</i>) and is paid by the Japan Pension Service.</p>
<div class="warn"><b>Think before you claim:</b> once you take the payment, all the Japanese pension coverage you built up before the claim is cancelled. It can no longer count toward a pension in Japan or be combined with another country's pension under a social security agreement.</div>
<h2>Who can claim</h2>
<p>All of these must be true:</p>
<ul><li>You do not have Japanese nationality.</li>
<li>You have at least <b>6 months</b> of coverage, and less than <b>120 months (10 years)</b>.</li>
<li>You are no longer covered by the Japanese pension system and have no address in Japan.</li>
<li>You have never had the right to a Japanese pension, including a disability pension or allowance.</li>
<li>You claim within <b>2 years</b> of the day you no longer had an address in Japan.</li></ul>
<h2>How much you get</h2>
<p>For employees' pension (厚生年金, what company employees pay) the amount is your <b>average standard monthly pay, including bonuses, × a multiplier</b> that depends on how many months you were covered. Example for ¥250,000 a month ({yen(hs)} standard monthly remuneration) with no bonus:</p>
<div class="tbl"><table><thead><tr><th>Months<br>covered</th><th>Multiplier</th><th>Payment<br>before tax</th><th>Tax withheld<br>(20.42%)</th><th>Paid out</th></tr></thead><tbody>{pr_rows}</tbody></table></div>
<p class="note">Multipliers step up every 6 months; not every step is shown. They apply when your last month of coverage is April 2021 or later. Estimates only.</p>
<p>The calculation stops at <b>60 months</b>. If you have 61 to 119 months, you are paid for 60, but all of your coverage is cancelled.</p>
<p>If you paid the national pension (国民年金) yourself instead, the amount is fixed: from ¥53,760 (6–11 months) to ¥537,600 (60 months or more) when your last paid month is between April 2026 and March 2027. No tax is withheld from it.</p>
<h2>Getting the tax back</h2>
<p>You may be able to get some of the 20.42% taken from the employees' pension payment back by filing a return for "taxation on retirement income at the taxpayer's option" with the tax office for your last address in Japan. Before you leave, choose a <b>tax agent</b> (納税管理人), who can be anyone with an address in Japan, and file the notification with that tax office. Send the agent the original payment notice when it arrives.</p>
<h2>How to claim</h2>
<ol><li>File a moving-out notification (転出届) at your ward office.</li>
<li>Fill in the <a href="{JPSF}" target="_blank" rel="noopener">claim form</a> (English and Japanese; other languages are on the <a href="{JPS}" target="_blank" rel="noopener">Japan Pension Service page</a>).</li>
<li>Attach copies of your passport pages (name, date of birth, nationality, signature, residence status), a bank document showing the branch, account number and your name as holder, and your Basic Pension Number notice or pension handbook. If you did not file a moving-out notification, add proof that you no longer have an address in Japan.</li>
<li>Send it to the Japan Pension Service so that it arrives <b>on or after your moving-out date</b>. The postal address is printed on the form.</li></ol>
<h2>Leaving for a while, or planning to come back?</h2>
<p>Under the form dated September 2026, people who leave on a re-entry permit can claim if they filed a moving-out notification. A pension reform law passed in June 2025 will change this: you will not be able to claim while your re-entry permit is valid. The government also plans to raise the 60-month limit to 8 years. Both start on a date to be set by cabinet order within four years of the law's promulgation (June 2025). Check the Japan Pension Service page for the current rule before you leave.</p>
<h2>Claim, or keep the pension record?</h2>
<ul><li><b>Keeping it may be better</b> if you might return to work in Japan, are close to 10 years, or come from a country whose agreement with Japan lets you combine pension periods.</li>
<li>The September 2026 form lists 20 such countries, as of March 2026: Australia, Austria, Belgium, Brazil, Canada, Czech Republic, Finland, France, Germany, Hungary, India, Ireland, Luxembourg, Netherlands, Philippines, Slovakia, Spain, Sweden, Switzerland and the USA.</li></ul>
{faq_html(LFAQ)}
<p class="note">Sources (checked December 20, 2026): Japan Pension Service, <a href="{JPSF}" target="_blank" rel="noopener">claim form and notes</a> and <a href="{JPSJ}" target="_blank" rel="noopener">system overview (Japanese)</a>; Ministry of Health, Labour and Welfare, <a href="{MHR}" target="_blank" rel="noopener">2025 pension reform summary (Japanese)</a>. General information, not pension, tax or legal advice.</p>
<p><a href="payslip.html">Related: how to read a Japanese payslip →</a></p>
</main>"""+foot('../')
write('guide/pension-refund.html',lp_)
# about
ab=HEAD.format(title='About LiveCheck Tokyo – method, sources and privacy',desc='How LiveCheck Tokyo calculates take-home pay and where the data comes from.',canon=BASE+'/about.html',rel='')+f'''
<main class="wrap" style="padding-top:20px"><h1>About LiveCheck Tokyo</h1>
<p>LiveCheck Tokyo helps people moving to Tokyo, especially from abroad, see what life in each ward really costs.</p>
<h2>How take-home pay is calculated</h2>
<p>For a company employee in Tokyo covered by the Japan Health Insurance Association (Kyokai Kenpo), with no dependents and no bonus: health insurance 9.85% plus the child and child-raising support levy 0.23% (FY2026, split with the employer), long-term care insurance 1.62% for ages 40 to 64 (split), employees' pension 18.3% (split), employment insurance 0.5% (worker share, FY2026), income tax by the National Tax Agency's computer-calculation method for the current year, and resident tax (special ward and Tokyo standard rates) from the second year, based on last year's salary. Standard monthly remuneration grades are applied. Results are estimates and may differ from your payslip by small amounts. The calculator switches to the 2027 withholding rules automatically on January 1, 2027 (Japan time), and then also uses the higher minimum employment income deduction (¥740,000) that applies to resident tax from FY2027. Worked examples in the text use the {CALC250['year']} tables.</p>
<h2>Sources</h2><ul>
<li>{e(M['population_source'])}</li><li>{e(M['crime_source'])}</li><li>{e(M['rent_source'])}</li>
<li>Japan Health Insurance Association, FY2026 premium rates (Tokyo)</li><li>Ministry of Health, Labour and Welfare, FY2026 employment insurance rates</li><li>National Tax Agency, 2026 and 2027 withholding tax computer-calculation methods</li><li>Ministry of Internal Affairs and Communications, FY2026 local tax reform (resident tax)</li><li>Japan Pension Service, lump-sum withdrawal payment</li></ul>
<h2>Privacy</h2><p>This site uses no cookies, no tracking and no accounts. Salary numbers you type stay in your browser. Ward pages load photos directly from Wikimedia Commons and show one sponsored housing link (via the A8.net affiliate network, which loads a small counting image and may set cookies when you click), and food and video buttons open Google Maps and YouTube; those services see your visit under their own privacy policies.</p>
<h2>Disclaimer</h2><p>Information is provided for general guidance only and is not tax, legal or financial advice. Check with your employer, city office or a professional for your own case.</p>
</main>'''+foot('')
b=AF.get('furnished_rooms_banner_wide',{})
if b.get('enabled'):
    ab=ab.replace('</main>',f'<div class="ad" style="text-align:center"><span class="pr">PR</span><div class="adt" style="padding-right:0">Furnished rooms in Tokyo from ¥38,000</div><p style="margin:8px 0">According to the provider (Japanese site).</p><a href="{e(b["url"])}" target="_blank" rel="sponsored nofollow noopener"><img src="{e(b["img"])}" width="{b["w"]}" height="{b["h"]}" alt="XROSS ONE ROOM – furnished rooms" style="max-width:100%;height:auto"></a><img src="{e(b["pixel"])}" width="1" height="1" alt="" style="position:absolute;width:1px;height:1px;opacity:0"></div></main>',1)
ab=ab.replace('</main>',square_ad('budget_rooms_banner_square_c')+'</main>',1)
write('about.html',ab)
urls=[BASE+'/',BASE+'/compare.html',BASE+'/about.html',BASE+'/guide/index.html',BASE+'/guide/resident-tax.html',BASE+'/guide/payslip.html',BASE+'/guide/pension-refund.html']+[f'{BASE}/ward/{w["slug"]}.html' for w in W]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>' for u in urls)+'</urlset>\n')
write('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
write('.nojekyll','')
print('built',len(urls),'pages')
