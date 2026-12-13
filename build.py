import json, os, re, shutil, sys, datetime, base64

def fig(name,alt,cap,cls=""):
    src=name if '.' in name else name+'.jpg'
    return f'<figure class="{cls}"><button type="button" class="zoom" aria-label="Enlarge photo"><img src="media/{src}" alt="{alt}" loading="lazy"></button><figcaption>{cap}</figcaption></figure>'
def vid(name,cap,cls=""):
    return f'<figure class="{cls}"><video controls controlsList="nodownload noremoteplayback" disablePictureInPicture muted loop playsinline preload="none" poster="media/{name}-poster.jpg" src="media/{name}.mp4"></video><figcaption>{cap}</figcaption></figure>'

PW='<i>Polistes wattii</i>'; XG='<i>Xenos gadagkari</i>'
ME='<b class="me">Nain D</b>'

ROOT=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(ROOT,'dist')
def fail(msg):
    print('\nThe site was not built.\n'+msg+'\n',file=sys.stderr); sys.exit(1)
try:
    C=json.load(open(os.path.join(ROOT,'content.json'),encoding='utf-8'))
except json.JSONDecodeError as e:
    fail(f'content.json has a typing slip near line {e.lineno}, column {e.colno}: {e.msg}.\nThe usual causes are a missing comma between two entries, a missing quote mark, or a quote mark inside a text (write \\" for a quote inside text).')
except FileNotFoundError:
    fail('content.json is missing. Keep it in the same folder as build.py.')

def T(x):
    """Text from content.json: shortcuts {PW} and {XG}, a bare & becomes &amp;, and [words](https://address) becomes a link."""
    x=str(x).replace('{PW}',PW).replace('{XG}',XG)
    x=re.sub(r'&(?!#?\w+;)','&amp;',x)
    # a link: write [words to click](https://address) inside any text
    return re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)',r'<a href="\2" target="_blank" rel="noopener">\1</a>',x)
def AU(x): return re.sub(r'Nain D',ME,T(x))
def U(x): return re.sub(r'&(?!amp;)','&amp;',x)
def need(d,keys,where):
    for k in keys:
        if k not in d: fail(f'In content.json, an entry in "{where}" has no "{k}". Compare it with the other entries.')

for p_ in C['publications']: need(p_,['year','authors','title','journal','volume','doi'],'publications')
for t_ in C['talks']: need(t_,['date','title','venue'],'talks')
for a_ in C['awards']: need(a_,['year','title'],'awards')
pubs=[(p['year'],AU(p['authors']),T(p['title']),p['journal'],p['volume'],p['doi'],p.get('cover','')) for p in C['publications']]
talks=[(t['date'],T(t['title']),t['venue'],t.get('prize',''),t.get('link',''),t.get('link_label') or 'Conference website') for t in C['talks']]
awards=[(a['year'],a['title'],a.get('detail','')) for a in C['awards']]
PROT=C.get('protection',{})
YEAR=datetime.date.today().year
RIGHTS=PROT.get('rights',f'© {YEAR} Deepak Nain. All rights reserved. The photographs and videos on this site may not be copied, downloaded, shared or reused without my written permission.')
SITE=C['site']['url']; EMAIL=C['site']['email']; UPDATED=C['site']['updated']
HERO=C['hero']
foot_links='\n'.join(f'<a href="{U(l["url"])}">{T(l["label"])}'+(f' <span style="font-weight:400;color:var(--soft)">{T(l["detail"])}</span>' if l.get('detail') else '')+'</a>' for l in C['links'])
links_html='\n'.join([f'<a class="main" href="mailto:{EMAIL}">Email me</a>']+[f'<a href="{U(l["url"])}">{T(l["label"])}</a>' for l in C['links']]+['<a id="cv" href="cv.pdf" hidden>CV (PDF)</a>'])

H=[]
a=H.append
a('''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Deepak Nain: social insects and their parasites</title>
<meta name="claude:search" content="Academic personal website of Deepak Nain, who studies a strepsipteran parasite and its paper wasp host. Visitors read about research, publications, talks, awards and contact details, and view field photos and videos. A clean one-page researcher portfolio or online CV.">
<meta name="description" content="Deepak Nain studies host–parasite interactions between Xenos gadagkari (Strepsiptera) and the paper wasp Polistes wattii. Research, publications, talks and contact.">
<meta name="theme-color" content="#100c08">
<meta property="og:title" content="Deepak Nain: social insects and their parasites">
<meta property="og:description" content="Behavioural ecologist studying the parasite Xenos gadagkari and its paper wasp host Polistes wattii. Research, publications, talks and contact.">
<meta property="og:type" content="profile">
<meta property="profile:first_name" content="Deepak">
<meta property="profile:last_name" content="Nain">
<link rel="canonical" href="https://www.deepaknain.in/">
<meta property="og:url" content="https://www.deepaknain.in/">
<meta property="og:site_name" content="Deepak Nain">
<meta property="og:image" content="https://www.deepaknain.in/media/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Deepak Nain, social insects and their parasites, with a paper wasp emerging from its nest cell">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://www.deepaknain.in/media/og.jpg">
<meta name="author" content="Deepak Nain">
<meta name="copyright" content="@@COPYRIGHT@@">
<meta name="robots" content="index,follow,noimageindex,noai,noimageai">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23100c08'/%3E%3Ctext x='32' y='43' font-family='Georgia,serif' font-size='30' font-weight='700' text-anchor='middle' fill='%23dc9f1f'%3EDN%3C/text%3E%3C/svg%3E">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Deepak Nain","url":"https://www.deepaknain.in/","image":"https://www.deepaknain.in/media/portrait.jpg","jobTitle":"Doctoral researcher in zoology (thesis submitted)","description":"Behavioural ecologist studying host-parasite interactions between the strepsipteran Xenos gadagkari and the paper wasp Polistes wattii.","affiliation":[{"@type":"CollegeOrUniversity","name":"Panjab University, Chandigarh"},{"@type":"CollegeOrUniversity","name":"Indian Institute of Science Education and Research Mohali"}],"alumniOf":{"@type":"CollegeOrUniversity","name":"Kurukshetra University"},"knowsAbout":["social insects","host-parasite interactions","Strepsiptera","Polistes","insect microbiome","behavioural ecology"],"sameAs":["https://orcid.org/0000-0001-8278-4037","https://scholar.google.com/citations?user=Oh25V3kAAAAJ","https://www.linkedin.com/in/deepak-nain-275579204/"]}
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,500;0,7..72,600;1,7..72,400;1,7..72,500&family=Source+Sans+3:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>
/* Plan: paper-nest greys, wasp brown-black, one amber. Left-aligned; section title in a left rail, content right. */
:root{--bg:#fbfbf9;--band:#efeee9;--ink:#241d18;--soft:#5d544c;--line:#dcd8d0;--amber:#8a5600;--gold:#dc9f1f;
--serif:'Literata',Georgia,serif;--sans:'Source Sans 3',system-ui,sans-serif;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#191614;--band:#221e1a;--ink:#eee9e1;--soft:#b3aa9e;--line:#3a342d;--amber:#ecb44a;--gold:#dc9f1f;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#191614;--band:#221e1a;--ink:#eee9e1;--soft:#b3aa9e;--line:#3a342d;--amber:#ecb44a;--gold:#dc9f1f;color-scheme:dark}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--ink);font:1.0625rem/1.6 var(--sans)}
a{color:var(--amber);text-underline-offset:3px}a:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
h1,h2,h3{font-family:var(--serif);font-weight:500;line-height:1.2;text-wrap:balance}
.wrap{max-width:1280px;margin:0 auto;padding:0 24px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
img,video{-webkit-user-drag:none;-webkit-touch-callout:none;user-select:none}
@media print{html{font-size:11pt}.top,.skip,.zoom,figure,video,.stage,#gallery,.links,dialog{display:none!important}.art{display:block!important}
.sec{grid-template-columns:150px 1fr;padding:18pt 0;break-inside:avoid-page}.list li,.thread{break-inside:avoid}.cycle,.foot{background:none}a{color:inherit}.cover{display:none}.list.pubs li{grid-template-columns:70px 1fr}}
</style>
</head>
<body>
''')
a('''<style>
.skip{position:absolute;left:12px;top:-60px;background:var(--ink);color:var(--bg);padding:8px 14px;border-radius:6px;z-index:50;text-decoration:none;font-weight:600}.skip:focus{top:10px}
[id]{scroll-margin-top:72px}
.top{position:sticky;top:0;z-index:30;background:var(--bg);border-bottom:1px solid var(--line)}
.bar{display:flex;flex-wrap:wrap;gap:6px 28px;justify-content:space-between;align-items:center;padding-top:14px;padding-bottom:14px}
.top strong{font-family:var(--serif);font-weight:600;font-size:1.1rem;color:var(--ink);text-decoration:none}
.top nav{display:flex;gap:4px 6px}
.top nav a{color:var(--soft);text-decoration:none;padding:6px 10px;border-bottom:2px solid transparent}
.top nav a:hover{color:var(--ink)}.top nav a.on{color:var(--ink);border-bottom-color:var(--gold)}
@media (max-width:760px){.bar{padding-top:10px;padding-bottom:0;gap:0}.top nav{width:100%;overflow-x:auto;white-space:nowrap;scrollbar-width:none}.top nav::-webkit-scrollbar{display:none}.top nav a{padding:10px 12px}[id]{scroll-margin-top:96px}}
</style>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar"><a href="#" class="strong-link" style="display:contents"><strong>Deepak Nain</strong></a><nav aria-label="Sections"><a href="#research">Research</a><a href="#gallery">Gallery</a><a href="#publications">Publications</a><a href="#talks">Talks</a><a href="#awards">Awards</a><a href="#background">Background</a><a href="#news">News</a><a href="#contact">Contact</a></nav></div></header>
<main id="main">
<style>
.hero{display:grid;grid-template-columns:1.1fr 1fr;gap:56px;align-items:center;padding-top:64px;padding-bottom:48px}
.hero h1{font-size:clamp(2rem,4.4vw,3.15rem)}
.hero .who{margin-top:22px;max-width:58ch;font-size:1.15rem;color:var(--soft)}
.status{margin-top:22px;border-left:4px solid var(--gold);padding-left:14px;max-width:52ch}
.links{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.links a{border:1px solid var(--line);border-radius:6px;padding:8px 16px;text-decoration:none;color:var(--ink);font-weight:600}
.links a:hover{border-color:var(--gold)}.links a.main{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.art{max-width:450px;width:100%;justify-self:center}
.art img{display:block;width:100%;height:auto;border-radius:10px}
@media (max-width:820px){.hero{grid-template-columns:1fr;gap:36px;padding-top:40px;padding-bottom:44px}.art{max-width:280px}}
</style>
''')
first_joint=sum(1 for _y,_au,*_r in pubs if _au.startswith(ME) or ME+'*' in _au)
n_travel=sum('Travel Grant' in _t for _y,_t,_s in awards)
n_poster=sum(_t=='Best Poster Award' for _y,_t,_s in awards)
a(f'''<style>
.stage{{position:relative;overflow:hidden;background:#100c08;height:clamp(500px,82vh,760px)}}
.films{{position:absolute;top:0;right:0;width:62%;height:100%;display:grid;grid-template-columns:1fr;-webkit-mask-image:linear-gradient(90deg,transparent,#000 24%);mask-image:linear-gradient(90deg,transparent,#000 24%)}}
.stage video{{width:100%;height:100%;min-width:0;object-fit:cover;object-position:50% 38%;border-radius:0;display:block}}
.stage .wrap{{position:relative;height:100%;display:flex;align-items:center;pointer-events:none}}
.stage .cap{{max-width:min(46%,520px)}}
.stage h1{{color:#faf6ee;font-size:clamp(2.1rem,4.6vw,3.6rem)}}
.byline{{margin-top:26px;color:#e6dcc8;font-size:1.05rem;line-height:1.5}}.byline strong{{display:block;font-family:var(--serif);font-weight:600;font-size:1.3rem;color:#faf6ee}}
#bgb{{position:absolute;right:14px;bottom:14px;font:600 .85rem var(--sans);color:#faf6ee;background:rgba(16,12,8,.78);border:1px solid rgba(255,245,225,.35);border-radius:6px;padding:8px 12px;cursor:pointer}}
#bgb:focus-visible{{outline:2px solid var(--gold);outline-offset:3px}}
@media (max-width:820px){{.stage{{height:clamp(440px,76vh,680px)}}.films{{width:100%;-webkit-mask-image:none;mask-image:none}}
.stage::after{{content:"";position:absolute;inset:0;background:linear-gradient(transparent 52%,rgba(16,12,8,.9) 88%);pointer-events:none}}
.stage .wrap{{align-items:flex-end;padding-bottom:70px;z-index:1}}.stage .cap{{max-width:100%;text-shadow:0 1px 8px rgba(0,0,0,.7)}}#bgb{{z-index:2}}}}
@media print{{.stage{{height:auto}}.films,#bgb{{display:none}}.stage{{background:none}}.stage .cap{{max-width:100%}}.stage h1,.byline,.byline strong{{color:#000}}}}
</style>
<div class="stage">
<div class="films"><video id="bgv" controlsList="nodownload noremoteplayback" disablePictureInPicture muted loop playsinline preload="auto" poster="media/hero-poster.jpg" src="media/hero.mp4" aria-label="A paper wasp emerging from its nest cell"></video></div>
<div class="wrap"><div class="cap"><h1>{T(HERO["headline"])}</h1><p class="byline"><strong>Deepak Nain</strong>{T(HERO["role"])}<br>{T(HERO["affiliation"])}</p></div></div>
<button type="button" id="bgb">Pause video</button>
</div>
<section class="wrap hero">
<div>
<p class="who">{T(HERO["intro"])}</p>
<p class="status">{T(HERO["status"])}</p>
<div class="links">
{links_html}
</div>
</div>
<figure class="art"><img src="media/{HERO["portrait"]["file"]}" alt="{T(HERO["portrait"]["alt"])}"></figure>
</section>
<style>
.glance{{padding-bottom:56px}}
.glance dl{{display:grid;grid-template-columns:repeat(4,1fr);gap:20px 28px;border-top:1px solid var(--line);padding-top:26px}}
.glance dt{{color:var(--soft);font-size:.95rem}}
.glance dd{{font-family:var(--serif);font-size:1.02rem;line-height:1.5;margin-top:4px}}
@media (max-width:820px){{.glance dl{{grid-template-columns:1fr 1fr}}}}
@media (max-width:480px){{.glance dl{{grid-template-columns:1fr}}}}
</style>
<section class="wrap glance" aria-label="At a glance"><dl>
<div><dt>Papers</dt><dd>{len(pubs)} peer-reviewed, {first_joint} as first or joint-first author</dd></div>
<div><dt>Presentations</dt><dd>{len(talks)} at conferences in India, Italy, Spain and the USA</dd></div>
<div><dt>Fieldwork</dt><dd>{T(HERO["fieldwork_line"])}</dd></div>
<div><dt>Funding and prizes</dt><dd>DST INSPIRE and CSIR NET fellowships, {n_travel} international travel grants, {n_poster} best poster awards</dd></div>
</dl></section>
''')
a('''<style>
.sec{display:grid;grid-template-columns:220px 1fr;gap:20px 48px;padding-top:56px;padding-bottom:56px;border-top:1px solid var(--line)}
.sec>h2{font-size:1.6rem}.sec>div{min-width:0}
@media (max-width:820px){.sec{grid-template-columns:1fr;padding-top:40px;padding-bottom:40px}}
.thread{padding-bottom:30px;margin-bottom:30px;border-bottom:1px solid var(--line)}.thread:last-child{border:0;margin:0;padding:0}
.thread h3{font-size:1.3rem;margin-bottom:8px}.thread p{max-width:66ch}.thread .out{margin-top:8px;color:var(--soft);font-size:.98rem}
.lead{max-width:66ch;margin-bottom:36px;font-family:var(--serif);font-size:1.2rem;line-height:1.65}
figure{min-width:0}figcaption{color:var(--soft);font-size:.92rem;line-height:1.45;margin-top:8px}
.zoom{display:block;width:100%;border:0;padding:0;background:none;cursor:zoom-in}.zoom:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
figure img,figure video{display:block;width:100%;border-radius:8px}video{background:#000}
.pair{display:grid;grid-template-columns:1.4fr 1fr;gap:16px;margin-top:20px;align-items:start}
.pair video{aspect-ratio:4/5;object-fit:cover}
.one{margin-top:20px;max-width:700px}
.trio{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:16px}
.trio img,.trio video{aspect-ratio:3/4;height:auto;object-fit:cover}
.trio .wide{grid-column:span 2}.trio .wide img{aspect-ratio:auto;height:calc(100% - 0px)}
.trio .wide{display:flex;flex-direction:column}.trio .wide .zoom{flex:1;position:relative}.trio .wide .zoom img{position:absolute;inset:0}
.row{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:32px}.row img{aspect-ratio:4/5;object-fit:cover}
.show{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:32px}.show img{aspect-ratio:4/5;object-fit:cover}.show .full{grid-column:1/-1}.show .full img{aspect-ratio:auto}
.row.after{margin:28px 0 0}
.micro{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}.micro video{aspect-ratio:4/3;object-fit:cover}
.micro.lower{grid-template-columns:1.25fr .8fr;margin-top:16px}.micro.lower video{aspect-ratio:4/5}
.duo{display:grid;grid-template-columns:1.33fr 1.84fr;gap:16px;margin-top:28px;align-items:start}
.row img[src$="isbe.jpg"]{object-position:65% 50%}.row img[src$="esa.jpg"]{object-position:82% 50%}
@media (max-width:600px){.pair,.duo,.show,.micro,.micro.lower{grid-template-columns:1fr}.trio{grid-template-columns:1fr 1fr}.row{grid-template-columns:1fr}}
</style>
''')
R=C['research']
rs=[f'<section class="wrap sec" id="research"><h2>Research</h2><div>\n<p class="lead">{T(R["lead"])}</p>\n']
for th in R['threads']:
    need(th,['title','text'],'research threads')
    h=f'<div class="thread"><h3>{T(th["title"])}</h3>\n'+''.join(f'<p>{T(p_)}</p>\n' for p_ in th['text'])
    if th.get('note'): h+=f'<p class="out">{T(th["note"])}</p>'
    f_=th.get('figure')
    if f_: h+='\n'+fig(f_['file'],T(f_['alt']),T(f_['caption']),'one')
    rs.append(h+'</div>\n')
rs.append('</div></section>\n')
a(''.join(rs))
a('''<style>
.cycle{background:var(--band)}.cycle .sec{border:0}
.year{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:22px 18px;margin-top:28px;counter-reset:s}
.year li{border-top:4px solid var(--line);padding-top:12px;font-size:.98rem;line-height:1.5}.year li.rest{border-color:var(--gold)}
.year b{display:block;font-family:var(--serif);font-weight:600;font-size:1.05rem}
.key{margin-top:18px;color:var(--soft);font-size:.95rem}
.wtop{display:grid;grid-template-columns:290px 1fr;gap:12px 40px;align-items:center}
.nestfilm{margin-top:26px}
@media (max-width:700px){.wtop{grid-template-columns:1fr}.wtop figure{max-width:300px}}
@media (max-width:700px){.year{grid-template-columns:1fr 1fr}}
</style>
''')
a(f'''<section class="wrap sec" id="parasite"><h2>The parasite</h2><div>
<p style="max-width:66ch;margin-bottom:20px">Male <i>Xenos</i> pupate and emerge from the wasp as winged adults. Females never pupate and stay inside their host all their lives.</p>
<div class="micro">{vid("male","A winged adult male <i>Xenos</i> under the microscope")}{fig("sem-eye","Scanning electron micrograph of a compound eye with large, separate round lenses","Compound eye of a male <i>Xenos</i>, scanning electron micrograph")}</div>
<div class="micro">{fig("female","An adult female Xenos, a pale yellow legless grub-like body with a darker brown head end","An adult female <i>Xenos gadagkari</i>, which never leaves its host")}{fig("female-planidia","Close-up of the female’s head end, translucent and filled with many small curled larvae","The female’s cephalothorax, filled with planidium larvae. From <a href='https://doi.org/10.11646/zootaxa.5493.5.5'>Nain et al., 2024</a>")}</div>
<div class="micro lower">{fig("pupal-caps","Wasp abdomen with parasite pupal caps protruding between the segments","Several parasites in one host, showing their pupal caps")}{vid("stylopised","A parasitised (stylopised) wasp abdomen under the microscope")}</div>
</div></section>
''')
a(f'''<div class="cycle"><section class="wrap sec"><h2>The wasp</h2><div>
<div class="wtop">{fig("wasp-head","Front view of a paper wasp’s head: orange-yellow face, large compound eyes, long antennae and toothed jaws, with a 1 mm scale bar","Head of a paper wasp, multi-focus microscope image")}
<div><h3>A year with two resting periods</h3>
<p style="max-width:56ch;margin-top:8px">{PW} rests twice a year, once in winter and again in the dry summer. No other <i>Polistes</i> was known to follow such a cycle when we described it.</p></div></div>
<ol class="year">
<li class="rest"><b>Winter</b>Wasps hibernate.</li>
<li><b>Spring</b>A single overwintered female founds a nest.</li>
<li class="rest"><b>Dry summer</b>Wasps gather in nest-free aggregations.</li>
<li><b>Later in summer</b>Several females found nests together.</li>
</ol>
<p class="key">Amber marks the resting periods. Source: <a href="https://doi.org/10.1007/s00114-022-01801-0">Sen et al., 2022</a>.</p>
{vid("summer-nest","A summer nest of "+PW,"nestfilm")}
</div></section></div>
''')
def _more():
    items=[]
    for m in C.get('more_photos',[]):
        need(m,['file','caption'],'more_photos')
        if m.get('type')=='video': items.append(vid(m['file'],T(m['caption'])))
        else: items.append(fig(m['file'],T(m.get('alt',m['caption'])),T(m['caption'])))
    return ''.join(f'<div class="trio">{"".join(items[k:k+3])}</div>' for k in range(0,len(items),3))
MORE=_more()
a(f'''<section class="wrap sec" id="gallery"><h2>Field and lab</h2><div>
<div class="trio">{fig("wasp-finger","Orange and yellow paper wasp standing on a fingertip","A paper wasp up close")}{fig("young-nest","Two wasps on a small new nest under a ledge","Two wasps on a young nest")}{fig("detector","Wasps looking out from inside an opened smoke-detector base","Wasps sheltering in a smoke-detector base")}</div>
<div class="trio">{fig("comb","Large wasp comb with capped cells and larvae in a basin","A comb with capped cells and larvae","wide")}{fig("jar","Hand holding a clear jar with wasps and a small comb","Wasps and comb collected for study")}</div>
<div class="trio">{fig("selfie","Close view of a paper wasp on a fingertip, with the researcher behind","A wasp on my finger")}{fig("fieldwork","Researcher in a veil and gloves beside a cupboard full of wasp nests","Working at nests inside an old cupboard","wide")}</div>
<div class="trio">{vid("emergence","An adult chewing out of its capped cell")}{vid("crowded-nest","A crowded nest on a wall fitting")}{vid("cavity","Wasps clustered inside a wall cavity")}</div>
{MORE}
</div></section>
''')
a('''<style>
.list{list-style:none}.list li{display:grid;grid-template-columns:84px 1fr;gap:16px;padding:16px 0;border-bottom:1px solid var(--line)}
.list li:first-child{padding-top:0}.list li:last-child{border:0}
.list time{font-variant-numeric:tabular-nums;color:var(--soft);font-weight:600}
.title{font-family:var(--serif);font-size:1.08rem;line-height:1.45}.meta{color:var(--soft);font-size:.98rem;margin-top:4px;overflow-wrap:anywhere}
.me{color:var(--ink)}.prize{display:inline-block;margin-top:6px;background:var(--gold);color:#241d18;border-radius:4px;padding:1px 9px;font-size:.88rem;font-weight:600}
@media (max-width:520px){.list li{grid-template-columns:1fr;gap:4px}}
</style>
<style>
.list.pubs li{grid-template-columns:128px 1fr;gap:20px;align-items:start}
.cover{border-radius:4px;overflow:hidden;display:flex;align-items:flex-end;background:#3f4a44;color:#fbfbf9;box-shadow:0 2px 8px rgba(30,20,10,.2)}
.cover span{display:block;padding:10px 9px;font:500 .86rem/1.25 var(--serif)}
.cover img{display:block;width:100%;height:auto}.cover span{min-height:150px;display:flex;align-items:flex-end}
.cover.zootaxa{background:#6b4c2a}.cover.jiisc{background:#4a3f55}.cover.science-of-nature{background:#2f4a5c}
@media (max-width:520px){.list.pubs li{grid-template-columns:80px 1fr;gap:14px}.cover span{padding:7px 6px;font-size:.68rem}}
</style>
<section class="wrap sec" id="publications"><h2>Publications</h2><div><ul class="list pubs">''')
# A real cover appears when media/cover-<key>.jpg exists; otherwise a plain journal-name tile.
for y,au,t,j,v,d,key in pubs:
    f=f'media/cover-{key}.jpg'
    what=f'Cover of {j}'
    inner=f'<button type="button" class="zoom" aria-label="Enlarge: {what}"><img src="{f}" alt="{what}" loading="lazy"></button>' if key and os.path.exists(os.path.join(ROOT,f)) else f'<span aria-hidden="true">{j}</span>'
    a(f'<li><div class="cover {key}">{inner}</div><div><time>{y}</time><p class="title">{t}</p><p class="meta">{au}</p><p class="meta"><i>{j}</i> {v}. <a href="https://doi.org/{d}">doi.org/{d}</a></p></div></li>')
a('</ul><p class="meta" style="margin-top:16px">* Equal contribution, joint first authors. Full list on '+' and '.join(f'<a href="{U(l["url"])}">{T(l["label"])}</a>' for l in C['links'] if l['label'] in ('Google Scholar','ORCID'))+'.</p></div></section>\n')
a(f'<section class="wrap sec" id="talks"><h2>Conference presentations</h2><div><div class="show">{fig("talk-isbe","Speaking at a lectern with the title slide behind","Talk at ISBE 2026, Turin, Italy")}{fig("poster-eseb","Standing beside a research poster","Poster at ESEB 2025, Barcelona, Spain")}{fig("talk-esa","Pointing to a conclusion slide during a talk","Talk at Entomology 2024, Phoenix, Arizona, USA","full")}</div><ul class="list">')
for d,t,w,p,url,label in talks:
    prize=f'<span class="prize">{p}</span>' if p else ''
    link=f' <a href="{U(url)}">{T(label)}</a>' if url else ''
    sep='.' if url else ''
    a(f'<li><time>{d}</time><div><p class="title">{t}</p><p class="meta">{T(w)}{sep}{link}</p>{prize}</div></li>')
a(f'</ul><div class="row after">{fig("isbe","Standing beside the ISBE 2026 congress screen","ISBE 2026, Turin, Italy")}{fig("eseb","Standing in front of the ESEB 2025 welcome banner","ESEB 2025, Barcelona, Spain")}{fig("esa","Standing before cases of pinned butterflies and moths","Entomology 2024, Phoenix, Arizona, USA")}</div>')
a('</div></section>\n<section class="wrap sec" id="awards"><h2>Fellowships, grants and awards</h2><div><ul class="list">')
for y,t,s in awards:
    sub=f'<p class="meta">{s}</p>' if s else ''
    a(f'<li><time>{y}</time><div><p class="title">{t}</p>{sub}</div></li>')
a('''</ul>
<style>
.orgs{display:grid;grid-template-columns:1fr 1fr;gap:0 40px;margin-top:12px}
.orgs>div{border-top:1px solid var(--line);padding:16px 0 18px}
.orgs b{font-family:var(--serif);font-weight:600;font-size:1.05rem}.orgs a{font-weight:600}
.orgs p{max-width:44ch}.orgs .meta{margin-top:6px}
@media (max-width:640px){.orgs{grid-template-columns:1fr}}
</style>
<h3 style="font-size:1.3rem;margin-top:44px">Funding bodies</h3>
<div class="orgs">
''')
for o in C['funding']:
    need(o,['name','full'],'funding')
    ls=[f'<a href="{U(l["url"])}">{T(l["label"])}</a>' for l in o.get('links',[])]
    ltxt=' and '.join(ls) if len(ls)<3 else ', '.join(ls)
    a(f'<div><p><b>{T(o["name"])}</b></p><p>{T(o["full"])}</p>'+(f'<p class="meta">{T(o["gave"])}</p>' if o.get('gave') else '')+(f'<p class="meta">{ltxt}</p>' if ls else '')+'</div>\n')
a('''</div></div></section>
''')
bg_media=f'<div class="duo">{fig("thesis","Three people on a sofa holding a bound thesis","The bound thesis, 2026")}{fig("group","Group of people standing together in a hotel lobby","With colleagues")}</div>'
a('''<style>
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px 40px}.two h3{font-size:1.1rem;margin-bottom:6px}
@media (max-width:600px){.two{grid-template-columns:1fr}}
</style>
''')
a('<section class="wrap sec"><h2>Methods</h2><div class="two">\n'+''.join(f'<div><h3>{T(m["title"])}</h3><p>{T(m["text"])}</p></div>\n' for m in C['methods'])+'</div></section>\n')
B=C['background']
a('<section class="wrap sec" id="background"><h2>Background</h2><div><ul class="list">\n'+''.join(f'<li><time>{T(e["years"])}</time><div><p class="title">{T(e["title"])}</p><p class="meta">{"<br>".join(T(x) for x in e.get("details",[]))}</p></div></li>\n' for e in B['entries'])+f'</ul>\n<p style="margin-top:24px">{T(B["memberships"])}</p>\n')
a(bg_media)
a('''</div></section>
''')

NEWS=C.get('news',[])
if NEWS:
    a('''<style>
.deck{position:relative}
.slides{display:flex;gap:40px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none;-ms-overflow-style:none}
.slides::-webkit-scrollbar{display:none}
.slides:focus-visible{outline:2px solid var(--gold);outline-offset:6px}
.slide{flex:0 0 100%;scroll-snap-align:start;display:grid;grid-template-columns:230px 1fr;gap:34px;align-items:start}
.slide.plain{grid-template-columns:1fr}
.slide .shot img{display:block;width:100%;border:1px solid var(--line);border-radius:4px;box-shadow:0 2px 10px rgba(32,26,18,.10)}
.slide .when{display:block;color:var(--soft);font-size:.95rem}
.slide p{max-width:56ch;margin-top:10px}
.slide .more{display:inline-block;margin-top:12px}
.deckbar{display:flex;align-items:center;gap:16px;margin-top:26px}
.deckbar button.arrow{width:38px;height:38px;border:1px solid var(--line);background:none;border-radius:50%;cursor:pointer;color:inherit;font-size:1rem;line-height:1}
.deckbar button.arrow:hover{border-color:var(--gold)}
.deckbar button.arrow[disabled]{opacity:.35;cursor:default}
.dots{display:flex;gap:9px}
.dots button{width:9px;height:9px;padding:0;border:0;border-radius:50%;background:var(--line);cursor:pointer}
.dots button[aria-current="true"]{background:var(--gold)}
.deckcount{color:var(--soft);font-size:.9rem;margin-left:auto}
@media (max-width:600px){.slide{grid-template-columns:1fr}.slide .shot{max-width:210px}}
@media print{.slides{display:block;overflow:visible}.slide{margin-bottom:18px}.deckbar{display:none}}
</style>
''')
    out=['<section class="wrap sec" id="news"><h2>News</h2><div>\n',
         '<div class="deck"><div class="slides" id="newsdeck" role="region" aria-label="News, use the arrow keys to move between items" tabindex="0">\n']
    for n in NEWS:
        need(n,['date','text'],'news items')
        pic=n.get('image')
        if pic and not os.path.exists(os.path.join(ROOT,'media',pic)):
            fail('A news item names the picture media/'+pic+', which is not in the media folder.')
        cls='slide' if pic else 'slide plain'
        sl=f'<article class="{cls}">'
        if pic:
            im=f'<img src="media/{pic}" alt="{T(n.get("image_alt",""))}" loading="lazy">'
            if n.get('link'): im=f'<a href="{n["link"]}">{im}</a>'
            sl+=f'<figure class="shot">{im}</figure>'
        sl+=f'<div><span class="when">{T(n["date"])}</span><p>{T(n["text"])}</p>'
        if n.get('link'): sl+=f'<a class="more" href="{n["link"]}">{T(n.get("link_label","Read more"))}</a>'
        out.append(sl+'</div></article>\n')
    out.append('</div>\n')
    if len(NEWS)>1:
        dots=''.join(f'<button type="button" aria-label="News item {i+1}"></button>' for i in range(len(NEWS)))
        out.append('<div class="deckbar"><button type="button" class="arrow prev" aria-label="Previous news item">&#8592;</button>'
                   f'<div class="dots">{dots}</div>'
                   '<button type="button" class="arrow next" aria-label="Next news item">&#8594;</button>'
                   f'<span class="deckcount"><b>1</b> of {len(NEWS)}</span></div>\n')
    out.append('</div>\n</div></section>\n')
    a(''.join(out))

a('''</main>
<style>
.foot{background:var(--band)}.fine{padding-top:0;padding-bottom:28px;color:var(--soft);font-size:.9rem}.fine p{max-width:none}.foot .sec{border:0}.foot p{max-width:60ch}.mail{font-family:var(--serif);font-size:clamp(1.25rem,3.5vw,1.8rem);display:inline-block;margin-top:14px;overflow-wrap:anywhere}
</style>
<footer class="foot" id="contact"><div class="wrap sec"><h2>Contact</h2><div>
''')
a(f'''<p>{T(C["contact"]["text"])}</p>
<a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
<div class="links" style="margin-top:22px">{foot_links}</div>
<p style="margin-top:10px;color:var(--soft)">{T(C["contact"]["place"])}</p>
</div></div>
<div class="wrap fine"><p>{T(RIGHTS)} <a href="mailto:{EMAIL}?subject=Permission%20to%20use%20media%20from%20deepaknain.in">Ask for permission</a>.</p><p>Last updated {T(UPDATED)}. Journal covers belong to their publishers.</p></div></footer>''')
a('''
<dialog id="big" aria-label="Enlarged photo" style="border:0;padding:0;background:transparent;margin:auto;max-width:94vw;max-height:94vh"><img alt="" style="display:block;max-width:94vw;max-height:92vh;border-radius:8px"></dialog>
<script>
document.addEventListener('contextmenu',function(e){if(e.target.closest&&e.target.closest('img,video,.zoom,dialog'))e.preventDefault()});
document.addEventListener('dragstart',function(e){if(e.target.tagName==='IMG'||e.target.tagName==='VIDEO')e.preventDefault()});
var d=document.getElementById('big'),di=d.querySelector('img');
document.querySelectorAll('.zoom').forEach(function(z){z.onclick=function(){var i=z.querySelector('img');di.src=i.src;di.alt=i.alt;d.showModal()}});
d.onclick=function(){d.close()};
// Put cv.pdf next to index.html and the CV button appears.
try{fetch('cv.pdf',{method:'HEAD'}).then(function(r){if(r.ok)document.getElementById('cv').hidden=false}).catch(function(){})}catch(e){}
</script>
<script>
(function(){var links=[].slice.call(document.querySelectorAll('.top nav a')),map={};
links.forEach(function(l){var t=document.querySelector(l.getAttribute('href'));if(t)map[t.id]=l});
if(!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(l){l.classList.remove('on')});var l=map[e.target.id];if(l){l.classList.add('on');if(l.scrollIntoView&&innerWidth<=760)l.scrollIntoView({inline:'center',block:'nearest'})}}})},{rootMargin:'-30% 0px -60% 0px'});
Object.keys(map).forEach(function(id){io.observe(document.getElementById(id))});})();
</script>
<script>
(function(){var vs=[].slice.call(document.querySelectorAll('.films video')),b=document.getElementById('bgb');
if(!vs.length||!b)return;
vs.forEach(function(v){v.muted=true});
function allPaused(){return vs.every(function(v){return v.paused})}
function label(){b.textContent=allPaused()?'Play video':'Pause video'}
vs.forEach(function(v){v.onplay=v.onpause=label});
function play(){vs.forEach(function(v){var p=v.play();if(p)p.catch(label)})}
b.onclick=function(){if(allPaused())play();else vs.forEach(function(v){v.pause()})};
if(matchMedia('(prefers-reduced-motion: reduce)').matches||(navigator.connection&&navigator.connection.saveData)){vs.forEach(function(v){v.preload='none'});label()}else play();})();
(function(){var d=document.getElementById('newsdeck');if(!d)return;
var slides=[].slice.call(d.children),bar=d.parentNode.querySelector('.deckbar');if(!bar||slides.length<2)return;
var dots=[].slice.call(bar.querySelectorAll('.dots button')),prev=bar.querySelector('.prev'),next=bar.querySelector('.next'),count=bar.querySelector('.deckcount b');
function current(){var best=0,min=1e9;slides.forEach(function(s,i){var x=Math.abs(s.offsetLeft-d.scrollLeft);if(x<min){min=x;best=i}});return best}
function mark(){var i=current();dots.forEach(function(b,j){b.setAttribute('aria-current',j===i?'true':'false')});
 prev.disabled=i===0;next.disabled=i===slides.length-1;if(count)count.textContent=i+1}
function go(i){i=Math.max(0,Math.min(slides.length-1,i));d.scrollTo({left:slides[i].offsetLeft,behavior:'smooth'})}
prev.onclick=function(){go(current()-1)};next.onclick=function(){go(current()+1)};
dots.forEach(function(b,i){b.onclick=function(){go(i)}});
d.addEventListener('scroll',function(){clearTimeout(d._t);d._t=setTimeout(mark,90)});
d.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();go(current()+1)}
 else if(e.key==='ArrowLeft'){e.preventDefault();go(current()-1)}});
window.addEventListener('resize',mark);mark();})();
(function(){var v=document.querySelector('.nestfilm video');if(!v||!window.IntersectionObserver)return;
if(matchMedia('(prefers-reduced-motion: reduce)').matches||(navigator.connection&&navigator.connection.saveData))return;
v.muted=true;var started=false;
new IntersectionObserver(function(es){es.forEach(function(e){
 if(e.isIntersecting){if(!started){started=true;v.preload='auto'}var p=v.play();if(p)p.catch(function(){})}
 else if(started){v.pause()}})},{threshold:0.35}).observe(v);})();
</script>
</body>
</html>
''')
html=''.join(H).replace('https://www.deepaknain.in/',SITE).replace('@@COPYRIGHT@@',re.sub('<[^>]+>','',RIGHTS).replace('"',"'"))

# ---- write the finished site to dist/
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
shutil.copytree(os.path.join(ROOT,'media'),os.path.join(OUT,'media'))

# --- Pictures and clips the page needs that are not kept as separate files ---------------
# The two female Xenos photographs are stored here inside this file, so nothing extra
# has to be uploaded. If you ever put a file of the same name in the media
# folder, that file is used instead and the copy here is ignored.
EMBEDDED_PHOTOS={
 'female.jpg':"""/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAMCAgICAgMCAgIDAwMDBAYEBAQEBAgGBgUGCQgKCgkICQkKDA8MCgsOCwkJDRENDg8Q
EBEQCgwSExIQEw8QEBD/2wBDAQMDAwQDBAgEBAgQCwkLEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ
EBAQEBAQEBD/wAARCAGxAkEDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUF
BAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVW
V1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi
4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAEC
AxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVm
Z2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq
8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD8qqKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKK
KACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKFVmI
VQSTwAO9ABRQQVJVgQR1BooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiip7KxutQu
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
/OTLlSfYdBXz2YZrVVN1Oi6HfQwcZNXPX7O4inmWG2+QE8yN1rQfUbS3jZLVgxHG71NeX/8ACy9Og/dWkeGPy56n8KqyeNdSUmGL
TpzyO3Wvj19cxsudJ/cenyU6atc9bW/sbS0b7XIGeQc5rhfGFwv9nzak1wgjjOQvc1yuo+Kb/Oy8ureGQ8iMybiPrjvXNalqOoXw
b7Q0nk92JyCfavZeDioJTiYRq66M4PxprFxPcyyKhZSeuelYOmzrPGwltvMI44Fdlf6St+CgiCSHhWbioIEj0WIW0dsPNkBEhKc4
rujh6eGprlT1J9q6j9DLs7KzhkZHO1ZYycehqW3FtYWDq7uzOTgEZPtVu702S6t/t8SGKKIgMpHzMfQe1a1lpLa3Z/bpYUXA8raO
xrTX2dm9tRL3noca10lg8j7DMSMAkdarJqV/qN0lp5Yjjlb52UcgV0UukiZ3hVcAHamOpNd/onwztr/w7a3tpaGK8QkMTyJDmuSe
Mgp6u73sdlOg5R8jyaEXbQ3c9ncborcCR0c/eycYrO03VtTsboPpzuH5HAyFz1x6GvSrz4da1aSzWkFugIIEi9yM96twfCTU4RGW
svs7PzIx7j29q5pZxShGUpLVbv8ArY7Y4CUrJPQr+EtZ1RWhnvlyBIGG45c+/tXYfEAaHqNvFJdW6PMwwfkBOT/KoNM8J29k4iaQ
hh8oY85NXIvCVzfXyt5m9M5ZxkknPQeledPi1qjKnSdr6f8ADHVTyWmqiqSWx4r8S7bT/Cnhb+3b7Ec5cQ2dsmEMzHrn2C8/lXkd
r8Q7eQql9bXCR5yypJuz+Jrc/aO8b/8ACUeOpNEtOLDw7vsYgP4pQ371v++hj8K8pr7fKMvvgYPFx996vuuy+R85jsymsTL2EvdW
x65dfG6FYvLtLGVsDC7jxj8a4vxH8Q9d8QOQZTbREY2I2Tj64H6AVy9Fd+HyvCYWXNTgr/eclfMsViI8k56fcHXk0UUV6BwBRRRQ
AUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUU
UAFFFFABRRRQAUUUUAFFFej/AAs+B/iv4lTQ30UBs9F8/wAua9k6kDlhGvVzjuOB60pSUVzPYDK+Gfwt8RfE7V/sOkx+VaQkG6vH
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
mDbeGn0xRDa2zld2QT1JJq9dWVzbXOyfAO3Pzc8119xbyqDG8wjljPFZ9xZ+bOs18glkAwMGvI9lNx5Z3b7tnRza3Rkwx3ImBjCm
WQYQtgDFX7a6EK45LdzVm1sI7yVYHRk2jrn+VSQ6UyXUiKxOw42mvKjhMU4SdPq/wN/aQukzX0fxDE5iiZCpXvjiu3fWreSyjaey
MqRnbHuO0ZPtXJ6BpCPevduh2IBnI4FfPX7dX7TVr8IPBLaH4evFXxPrUT22nRxvloIyu17pvTb0X1fnsa+84N4fxWJxCU3oeDnG
Np0o+7ufHf8AwUO+PrfFX4q/8IVo94r6J4QeS3Ihb9zNeE/vHH97aAEB9mx1r5Pp0kkksjSyuzu5LMzHJJPUmm1/RVClGhTVOOyP
im+Z3YUUUVqIKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiivavgx+z9feLmt/FHi5DaaGG3xwNlZbz0x6KfXqe3rSbUVdgefeBPhv4p+IGqQWOiabO1
u0irPdlD5UK55Yt04GTjrX274O8LaT4H0Sx8P6UgMFkmwsRy8h5Zz7k5NSwwWOi2cVlpFjBa20K7EjhQIAPwqGO/QxszuVYGvDzL
Hr2bjHRG9CjKctTfub8KgYDgnFYmoasQhjRir5wTVN9Yyhjll2Rd2zjFLCYb547O3jBYjlyePrX57UxX1iTpxe571OhyWbOX1TUL
+5v0sAEFvt3ySOcfgK5zU7a3vWkjERCjpz0967HxJpsaloxLmWP7+P4vp7VyhNybpVtIMxEEHjpXv5bSjQiklr18zKteV+xgR2cq
h4YRu8oEEAc4rQt4USy821mLQ25RWGfmHrj8a07SxmhnlwkYkPAGDuNEOjXKr9w7iHJUjhuP519FRqT2Z59SKsUlhtrt2NzbGcEZ
EhHzY7mqNpaRhZIoBiY5Kq3f2rQ1Szmgih1G33iBIggHoe4+tVdPumnPmOqCXHbjvWVZSbs9kXTslcu6NdTW6/2XDZ7pJTlpHPau
48Ew2OiatFcfZ0lmdDne2SoPpmvNLue5jnEttK4fO047+9dZ4a0rVbudf7Kld5wc5fox+tceJxsKEOZuxtTwzqOyPqPwt4qhSxU3
Vr5AH8SnOPc1abWrCfVlNl+9t53COQMYfuaxPBunaxDpsVrrFmS5jHmOq/Ln/Cuw0rRdLeBvs8YJ5GP8K+Bx3E2IqVLUnon1X5f8
MexSy6nT33OgcOiK8MSSDglfWrFtPZzIUR8nlCh6/iKh0jSvsCxxeeWPUBm5Ue9aEml6PYSxTG5CTSHJUnOTXZXz5SgpU1r1RjTw
VpWkcNB4WA1SSJQUxITt7Yru9H8QxaDbx2q2YCb87m5JNb6+F1uLNry2w+SN5HUCm2vh25PyGLzMc7XHNfG4msoScrXv26Hqwjfq
Qa9djUYftcMvlu6DjPAA5/OuXPiGUK43EGP0712cvh25jcJLbOgHRccfnWRrnhOaWOD7N5YYOMjGOKywso4yqnLYqpL2UbI19EjF
5psc7OFlIztPUV0NtpSrYm7QIWJwZT29jT/CfhqO2tFa5TzJH5AHICf414r+1n+2R8Of2efDsvhjS/s+teL7j5odKjlGYNy/LLcE
fcXvt6nI7c19DlfDzxtZ+yW/3HnYnHqhGzNn9or9orwn+z34Bn1fVZrebULlSunWUcmJLyf+7txkIP42PH44Ffjf8TPiR4p+LPjP
UfHPjC+NxqGoyl9oyI4Y/wCGKMfwoo4Ap3xK+J/jb4t+KJ/F3jzW5tR1Cb5V3fLHDGOkcaDhFHYCuVr9iynKqWV0VCC16s+Ur15V
5uUgooor1TEKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiii
gAooooAKKKKACiiigAooooAKKKKACiivSvg38INQ+ImqpfX0b2+hWsgNxMRjziD/AKtPUnue1JtRV2B0HwB+DsXim8TxZ4ptz/ZM
DZtYGH/H3ID1I7oO/qePWvq14kESgttRBgKowAKpQWFjplvDY6fbrBBaoI44o1wEQdFqwFkP31IGM189mGPjK6votjoo0XLUoX27
YzsfLiHfuaoXcduliHhZ2yN+T/FTfEs1wxSCLhEOX5psNu93ZhoYXbYMHaOlfIYrM/aRapansUMM4u7OZ1bUUurebTyG2SDZu9K6
nwJaSw2AlSQN5bCNGJ4IrBvdOSzR5micPJlCrDt+Ndt4Xsk0zwaqPsaQs8iA9ueK3y1U5xaas9zXEJxs0VPFkMEFw8sLx3D4xKoO
cD0ql4e07Ub+1eeytY0jj+V9yfy/xq7HBDcsbeG3RLhOTgYY12fhu3h0+3RGQASA+Y2B/Ku3Cu1aWuhFWN6a7mDZaZpUUsQmth58
a/fPLE1m+IIFtnnaOAAyEENnvnmu6h8LSaldC5toXPmHBZCD5fuV64rkNS057PVL621HCzQSGKTbyDjg4Hf1r2PrKhG0nuef7Lml
oZFvNpUlu9rLZgvIckY4J9QK47xN4IudIkj1SxRJtPnySYQcLg859K6vUtKdFVOSQ+YSD29CfetTTU1y6vbfw9JD5bXALxBF3RlO
4PHNY1q8VTfOzanRaknExvDHgmLU7GOdLKJC5yH7kfjXqfgbw/Do9+NHukjE7p5wYdTHnHH41k6b/bejpLbTaaCkZ2RBe2DXdeFb
q31aQaxNp0lvfW0f2cM8eMoSCcfiBXwme5pl9XA1FGr70f6sezhKNenVV46M7iJEskjt5ZA2Qfl6kcVqaP4fSC1+2O0mAfMMcaZN
Y1vIyBnlQfP0ye9akOt3UKRTRkqAe3SviMurwrxsjurpwdzoLfS5bgiZyASOOece9RXHhtUuDfvKZZAOFY9KZpusxSLJKFTzy+Rk
YDEmuqzaak0RVEDYwc8V6fM6M00jJPnRJ8N777cl1ps0uJPNB98H/wDVXsFhoFkJU3oJHIxkCvOfCOj+GNH1J7+R3a4nAjx/CPpX
oEWrJptxHO0yvbYx9KwxFVOo5U1poZy5+XzOgj8LaZN87xA7O3SqV/oWkwq8Hk2+4/dDJuNXtJ8R6bqizWel3kM1zGcyRgjco9SK
8c/an/aH8K/s/fDPUfGGuXFnLeRKY9PtTIBPeXhX93GoHOAfmY9lBr6DIsu+t14QprzZ4uIxNSmnzs+Mv+CgP7Znir4T+MJPg78K
Y4dK1SG2B1TVcB5oxIPkjjQ8Rvt5J6jIxivzN1LU9R1nULjVdWvp7y8upDLPPO5eSRz1ZmPJNXvF3ivXPHPijVfGPia/kvdV1m7l
vbueRss8sjFmP5n8qyK/acNhaWFgoU1Y8WU5T1k9QoooroJCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiig
AooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooAJOAOa+j/AIHfAC0nt4PFXjizMryAS2tk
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
kY9hTdItLiIo0inJf5yp5Iro0st5CnnjPvVqTTViRZVjKs3PAxmop4rFNqrF2iun6kOdNaPqUjfzecqLIXjByMdq10iuJI3dOB79
axpI/sp7hTyCK1bCeS4VhuwNuBkYzVUswdepKnN6vZGNePLFOI9LW7SFpHly2MVNo1pfSpMLm5MoZ/3fGNo9KtWjyXDfZmhJxxuH
erkCGzl8iMkEnoRxXbRw9Vz1baejPNq1nZx6lq30/wAgRBJtjK2SOu4elfNP7e37Xug/s4fDCfStEv45vHOvxtBpVqr8wKQQ1y4H
RV7Z6nA9as/td/tpfDn9mHw/NbyX0Ot+NbmE/wBnaJDNyrHpJMRykY656tjA9R+IvxS+KXjX4yeNdQ8f+P8AWJNR1fUXy7twkaD7
saL0VFHAAr9q4J4VcUsTiIWgtvP/AIB89i69/dTuzmr++vNUvZ9S1C5kuLq6kaaaaRizSOxyzEnqSTUFFFfrZ5oUUUUAFFFFABRR
RQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAU
UUUAFFFFABRRRQAUUUUASW1vPeXEVpbRNJNO6xxooyWYnAA9yTX6qfs4fDyL4W+ANJ8OPEovEi868IHLTyDdIT9Dhfoor46/Ym+E
S+M/G03jzVYs6d4ZZGtwy5Et42Sv1CAbj7la/QnR42SYsepHevluKMf7DDOlB6vV+h1YOn7SpfsdcjfbYFgdcRp/dOCfepprZ9m7
aQO1ULCcQgea3Oc8V0tvc2txaiNsZzX4Fmc41+drRs+tw/uWOWu1MpYN2qG3i8yQ7hwK1NTVHdvJ+6Op96TTbOYgvGMAj7x6GvzL
EydOcmz6ChJWKqRxM4ljXHYDFaMFqs7KvRx0PfNbekeHvOkLZMmcZ4rqLbwqYwI3thnPpivJrYp3tBNnUqsYLVnL2fhRb1xOshE4
5XA4NdLpthJAFSWPDDhlNdVpWhW1hErLlH6ncf0o1mZLaJZJFQEjClfWuTH0asKKnN69vI5fr/PPkijEvo99m0f2xYVP8THG2q2n
eHL0p+8vVkjDZ+U5x+Nc9r4vLwlbiQfIeEU8H3rrPAEl8EazuFZ4Mbo+OlaZbSTnBTlrcvEKVKk5Jm/a2CW8RWNTwOp5JqZAMhtm
TV94UCZBCjOAp9ab5aNEAVwQeDmv0KjhpPS/T+vI8T2/NuSWtugfzXAClcKBUlx5T3RjDBlU4FVjK4OOvsOlRSttGIwS7novWu2s
o0aaSVzDkbldsbd2omuirDMezjjj86hGn3Fo22FmKSDC8EkfhV23triWVY45vLcddwzXTwwxQwk3EgYqMlj1rzMNlqzXEXw7s1u/
0IrYt4dKO5x1xrsfhe2l1TUJIoraJC0800ioqIOpLNwBX52/tR/8FU2tp9R8Ffs+WiSTDdC/iac70RskE28ZGGx2duPQHrXLf8FV
f2qR4u8WxfAjwFrKHR9GAfXpLWQ4nu+0DEHBCAgso43deRX541/RnCXBNDA4eFfG+/N6pPZHzuMzCVaT5FY0fEXiPXvF2t3niTxP
rF3qmqX8pmubu6lMksrnqWY8ms6iiv0dJJWR5gUUUUwCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooo
oAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACn29vNdXEdrbxl5ZnEaKOrMTgAfjT
K9P/AGZvDEXi745+EtIuE3Qrem7kHqIEaXH4lAPxobtqwP0T+Afwvtvhh8NNG8MLGq3awLcXzheZLlgGkPvg4UewFemC1UQh265x
xUkUSKisi8960ks96EdcjI9zX4hxNmNXF4mSPfwNKMIpmcySowxyKmgvZYGXDnJ7Dp+Naclh+5B27XrLurF1mXqoHJHvX5Rms5Ua
l29D6HDpNGtp07X7/ZpBiMfPz3NdTaWtvGo2L04IxxXJ6UxglWZF49K7ywS0uQDMhbPPBrw4U6WObUrXOy7p6o6PQbe0Nqj7EDf3
veuttYRNHuKklcfNXNaTZkQNBHGDEnU/xE/Wukso2tLUr5rtn161008LCL5VHRI48VK631C8tnZTKzFVA64z+dcWdZt9XvI7FLSS
ZfN8pDGecnjNdB4i8SLpcK2CwSyz3SuFC/wD1pvwu0JNNtZry7YM9w/yAr90D/8AXXjPL45nmCoKWm7v/X5BSqfVqEq016Fex+HE
qSPNqkikbvlVTnI9K6VLSGCMRwxKgHACrjFbshQ4yRj3qv5McrdMr6DivfhktDAyfsevfX+vkedUx9avrVZkvPGU8mTb6UyOGORW
UPlR+lO1+yaOMywoQF5yOtYlneTAqsmeD0opY+cMS8PVjqlujqo01Up88WbsEKrG+1CcdWxUGm6T500lw8pC59etP3uLU/MwUjOM
8Vm3fi7QvDelz6rrWrWen6far5k9zdzLFFGnqWbgV60cFUxrhRhF/wCbMZzcISdzoLOxWOcljz0Br42/4KCftzaZ8B/D958LPhte
wXPj3V7Z4JZopdx0WBxgytj/AJbHPyDPH3j2B84/a0/4KpaFolpeeBP2bZv7S1VlMU/iWSIfZbcnqbdW5lf/AGmGwdg1flprOs6t
4i1a713XdRuL/Ub+Z7i6uriQvJNIxyzMx5JJNfsHA3h+sqSxONWu6j/mfPYvGurpBle5ubi9uJby8nknnncySSyMWZ2JyWJPJJPe
o6KK/XTzQooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAC
iiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACvof9hS0trj45pcTEeZa6XcyRA/3iUQ/+Osa+eK9q/Y816HQvj3oP
2iQRx6hHcWRY9MtExUfiyqPxqKibhJLezA/VPTLQXCruJPNbkUHlxhNuWjP6Vz2hz3Lxh0x9K6ezEm1pXfc3dT3FfhmfUOSq5n0O
DneNiR4d8ZY9uRUCWkd1Gflz7+laNq8cgEbNwOM1dbT1UNJDlS3UYyDXwOYYb2t5M9elO2hza2r2kgBXMYPUV02lO0bJ5WChOKhj
gJPzQgj9a0LK1SOXdDkAn7hr476tVoVbx2/E9KM046neaJdRR2yjGWIxx1NXL6K4+ymSAsCp3lFPJ9hUPh628+KIldrAYzXUmyEU
O4jJHUCvpI0qtei+bRHl1q0aU13OP0zTb+51MalqlksfyAxpnPbp+FdDGyoypGAm0/c6VckXKhB1x6VSntZEUSKCGj4z7VhTwiw9
1DXW7fXUxdb2z10LszysFGMkjnA6VPp7bUxJgGoLTdLGN+4HqD61JblhOybSR2Fej7OoqsZx1OSa0cS1NEl0fKKAr3zWVreg281j
K0jrbGKNpPMBwoK85Na0TvuLNHsUc5Y1+bX/AAUn/b6tdJstR/Z7+C+sLLqFyhg8Ra1aTZFshPzWkRH8Z/jbPyj5RyTj6zIeHFnt
dpxu76vpY454meG1izR+OP8AwUw+HPwtvLzw18PoG8aa1aSNDJKkhjsI3XjmTGZOf7oxx1r89vj7+1V8Xf2i9Ua58b60LfS1k32+
jWBaOyhPODsJJdufvMSfpXj5JJyTkmiv3PLMhwOUxSw8NV1e55tbEVK7vNhRRRXsGAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUU
UUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAF
FFFABRRRQAVqeFdWuNB8TaVrVrIY5bG8hnRh1BVway6FJVgw6g5oQH7L+CvEAuLO3m/vxq7c9civQVvEuYh5Xyk968C+Futw634C
8Oa9aurLdabbS/L7xjI+oORXseh6zbSW33ua/OeJ8tVVzutjvwNayTR16WBjtw8JJYdR61NY3lxGDvDsCemM1X07UDLahN33jwc9
q6OKyhSISK4GRnivyvFYOcW/Z7I+gp1F9oW2NtcOCx8txwwbityLTEjgDyB+SMMoBAznr+XSs7Tre2kYq8W4dQw/WtYWykDymITP
Arx6mFVudr+v68zoVTodJo8NujpNlkPHyr0+tdOyecg2SBh15Fcdos7xSeXKeMYya6yzdwqnqBx1rroTjOKh0OHFp81xkg8pwrZX
0OMgVHuRMrIwIPetSS3SdME8e1Z8ml3Mr7RsKDoK1q4GcWuSN79jnp1Iv4nYLRljjLjk5wBnOara14k0Twvpd5r/AIn1ez0vTrCN
pri6upVjjhjHdiegr5R/aq/4KB/D/wDZl8Q6h4Cj0m713xdZ2qSJYxEJBG0g3L5sh+7xg/KCcEetflV+0D+1v8aP2kNQaTx54iaH
SVkMlvo1iWis4j2JXOZGH95yT9K+5yTgjFY7lq4n3Ke/mzkxGKhFtQ1Z9bftlf8ABUbU/E41H4a/s7XM1hpTh7W98RkFZrleQwtg
eUU8/vD8x7Y61+ckkkk0jSyuzu5LMzHJJPUk02iv1vL8uw2WUVQw0bL8/U8uU3N3YUUUV3EhRRRQAUUUUAFFFFABRRRQAUUUUAFF
FFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAB
RRRQAUUUUAFFFFABRRRQAUUUUAfYn7GfxwsUsE+FPiO78q4jkJ0iRz8siHLNDnsQeR65PpX2Tp1y8Uvyf/rr8dre4ntJ47q1meGa
Jg8ciMVZWHQgjoa+pf2Z/wBq/wAR6X4l0/wZ8RdTbUNMvplt4L6c/vbZ2OBub+Jeep5FefmGAjjof3hQbpS5uh+i+j6y3lbFXn1r
qNG1K6ucxmUlR/CTXFRW5hAeJl+YZFXLG6uYZN5yv8q/L80yacZXsz2cPi4yR6dpuqLa/uXQr74rZttStjJhXxnsa89sdQN2wV3I
Psa6KF5UtW8kB51H7tWOAT9a+OrUPZ+646I9OE09T0GzlhdklibK8bgOfwronvXMSJEpw/GK830mO+R12SAEjLA9B7V3ulw6rNCB
5sKZwdzDOK5qdFtyUfyCrKLimzorNCkQBk4Pb0rxj9rf9p3RP2YfhBqPjxrUahqs7/YdHtScJLeOpKbj/cUAucdQMd69ks9NW3ik
ku7hpAAScnAxX4qf8FQ/2jbP4x/GS38BeF7xZfDngRZLRDEx8qW9fHnOPXbgJn2av0LhbJHiqkatZWijw8VVinyxd2z5J8ceNfEv
xG8Xat458Y6pLqOs61dPd3lzIcl5GOT9AOgHYACsOiiv1dJJWRwBRRRTAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigA
ooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAoooo
AKKKKACiiigAooooAKASCCDgiiigD7F/Z2/brk8Jada+Dfi7b3OoafaqsVrqsI8yeKMcBZVPMgHqOfrX2v4O+LXwv+IdvHJ4P8ca
NqLSLuEMd0glX2MZwwPsRX4x1LbXV1ZTpc2dxLBNGQySRuVZSO4I5FY1sPSxCaqL5mfI1rB2P3EgX7LchyxVR3FdVYXqO8bRzeYB
2Nfi14W/aZ+O/g9k/sf4may0Sf8ALG7m+0xkem2XcMV3th+3x+0RY9db0uf3fT0HPr8uK+Ux3CVLE39lK3qdtHGVaeklc/Z2yvra
3tASqeYR97Nalp4w0zS4DfXt5HbxW6lpZpZAqKB3JPAFfjJf/wDBRb9oS7gjS3m0O0lQczR2WSx9cFiP0ryn4jftI/G34rQtZ+Nv
iDqV3Yt/y5RMILf6GOMAH8c1z4Tg6NKop1ZIupjZzjypH6N/tbf8FTtB8My3vw7+DFlZeJblopLe81cXDC0hYrtxEV5kYeoIX3Nf
k7c3M15cy3dzIXlndpJGJyWYnJP51HRX2OGw1PCwVOmtDi82FFFFdAwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA/9k=""",
 'female-planidia.jpg':"""/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAMCAgICAgMCAgIDAwMDBAYEBAQEBAgGBgUGCQgKCgkICQkKDA8MCgsOCwkJDRENDg8Q
EBEQCgwSExIQEw8QEBD/2wBDAQMDAwQDBAgEBAgQCwkLEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ
EBAQEBAQEBD/wAARCAGxAkEDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUF
BAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVW
V1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi
4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAEC
AxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVm
Z2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq
8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD8qqKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKK
KACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACi
iigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigA
ooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAoooo
AKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKK
KACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACi
iigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAoooAJOAMk0AFFdj4
a+FXirxHsna3TTrRxkT3mUBHqq/eP5V6N4f+EXg7S7iM6l5+uSg/MhPlRH8AckfjWNWvTo/G7F06c6r5YK7PFdK0TWNdulstF0u6
vp3OFjt4mdifoBXoen/s4fE65gF1qWmwaTGcD/TZgrj6ouWH4ivetGuptFt/sGg2FvYRkY8q1hCf99MtWHt9b1A/6feuFPvkmvBx
nE2Fw75Yu/metQyTEVVeWh4qv7Mmso/l3PjDSEPqqyMPzIFbVl+ynHKge48dwscZYQ2uQPxLV69aaGgjVYoy5PUl84rYgsY7eL98
oLAcYNfPYzjWdO8aUVc9Shw7GWs2zxo/sqeH1dEj8Wahc5XLeXbooH5k1atv2VPCrE+frmsHH91Y+fxxXskMqwKstuNjdTtH9atH
X2t4mR9ke/qzNuz9K8qPF2YyV+b/AMlR0yyHDx6fizyGH9k/wSnzXWraoqnpmaMEn/vmkl/ZU8CKv/Ia1FW9PMU/+y16wmotcYd7
kOB0AFPe7R1DgyM/TGK76HEuOn8Ul+BzSyWgtkzx/wD4ZX8CGMyf8JFqHHYEZH/jtNsv2SfCWpEiHxTqcR7fu1Yf+g17VbvcTOLe
2tv3hXoPbvWpp88tuqs52A+p4BrDE8XYqjdRld/4RwyWhJ7Hgcv7FMTkG08X3eCcfNaK38iKz9Y/Yj8T2Efm2XiVLgFcgGzZf5Ma
+srLUrzKvM/yY5PQYroINYNpiK4u0LfwBucj1ryVxxmtBOdTVei/r8Sp5Jh5aR0+Z+fmofsueNbEsralZbl7Oki/0rHuv2dviPAg
eG3sbnPQRXS5P54r9HpH0/UiyXUMD9gegrmdb8I2AnDokAP8PO3P0rpoeI2LqPk9km1/W1zJcPU39s/OzUvg38TNK5uvCN4QO8W2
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
9p7zfu/10PPqVEtLanW+INb0O5t11JJfLmIzJAnJJ9faudvPHX2O332Vn94cb+lZEpuJr2Sa52nzz820YANSro00ySWhjJI5XA6i
taeEw9FKM9UX7WrJaaEup+MNfurV5ornau3ooxiuT06S5aYztM5YndnPWutt9K22ghlyskfDhhxXJagTpl4LZI+Cfyr18vdH3qVG
KRwYtT0nNnX2F/dBN24xFOc+ldn4f1u21CDy7ibbIDgluM1wWkQyyW5NyAoPTJqaPUILKY+Ud7D04FeRjMJGu3Bb+R2UKrhFNnpV
7YJfo32MFe241SM2r6TaPZo7SxMpDIwOCKveEPEltq1qElSOJx1GeDW3fWdtMm+OTLdwBXzE6k8LUdGrHY9PkjVjzRZwFhe6XYo4
maSKaR/ndvu1s22qW21YlcOJMYIOQKzda0MSyNGiYJOWI7VyV1aXltclrJzGIucjvXrQo0sYr81mczqSodD1+3W2uUT+A9ar6tYs
LWQxYIPQjtXAaJ45uoSI7+3dghwJBXV2fimO9ULaESKvJYDpivNrZfiMNUv0NViKVVaGdHZuzuZjsA+XNU7e2ubF3aOYiNicjOci
tSfVrVJhG8PmMQflHHJpkF3YC2kjuGkDBcoBHnJzz9K64SqJarRnNOlF7MitLiNVTL7dwyOORWppWtXtrco0IDxkgbG+YVzcmuWC
wAIzhhnonQVc8JXsR1yCS5c/Zs7gc8E+9VVwvNTlKUTz5T9nNKLPur4XwhtAtUe38l/LBGTwx9Kl8Y+I7bwfOstzFsL5yidCnqDX
LeAb+x1rSreaJpZGix5vkuQV/wBrmtT4i+H08YWvlWt+FjbMcMjDOcDnJHTmvwWph4LMmsRpFt38j6mnXtT0PnXxX4oS91u4u7Nw
sUkhYJnpzRa6jHLGGR9qyJyvXmptc+FXifw8Tc3emyTwN84mg+cY98dK5mO0vFuWG6SP0r9Qoxw1WilQkml1PJnNqWqOkXU76zQi
2Z9pPIHTFa0sD+KNGF6uftlkTIVVPmKAc81zukSiNwl/kpggkntXf+FEgmuVSzQrFgRlQeWHSvbyrMlgansqmsZNXOXFYf2keeG6
PPb3TtE8eaBc6bqmnQX0ZGx1lj3A+/sfcV8p/FH9m/UdGe41TwRHPeW0e55rFhmWEdflP8Q/WvpPxTq9/wDC/wCJN9pHlbbOSUSS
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
ugt24CjjjrXm14RoytBfPudCqOfxMrR6W4O9x+FaaQbbdWiiwqdWxUyeWse6RwTUM14XieGFyF9K4Z15vR6j5FIddCz8vfCu5n68
Vm3ehvJEXZvf2q3bIirlzj2qxJcPJlIlz2pRxFSk0qZfsVa7OWi1ZbS5Fvt24OK1dR1i2msUjh+90NZ+p6MhuPOZcEnkUz+zhCfl
5HWvqKf1bE04TvqeW1OE3EmEruqpEORzkdqgu0vJo3TzSGAzjNX7eHO1YuPXFaw05JgHT7wHNc08VDC1rRWlzpdF1Kepw9ro93LM
ZVG/1BrtPCM0MKXEM8oOANgPrUFxFDpswmQgn+Ne1Z+kW11Jfz6lEG2P9wY4ya6sXj1i8NNNaW3/AEOWhT9hUSiaPiG7luS4jfbI
BhAO1YNhO9tOHZi2fv108emsx8ydcvJ1I7D0qrNZ20UzsgCx5wAfSvlcPWjCPsraHsPvIzLm+mMgaEZbFNAuZsL0z6Vuf2ZaTnzI
sBD0xThp6JIOflHXArSGJpwdrGbi2YP2RmTLk5HqetPt7ZFi+dMBz1xzW2+moVd+mDwO9Zdy5UmOIcVrGs6ukSGlHc1ru802y05L
a0xK8gyTjlax7ewtp42klQ+ZIflb0FWbC3XJlePfgZGe59K1bNUnKKsIUA9DXPN/VrqN7vqOFPmfMyvYWD2bFAxweQxq1NbPOcvj
cPQ1qrZNHEHZgCh5q1bR2guQCAwfkgdK4PrDnLn3Z1JWViXwr4Rtb27a2uikUNxF8s8hwIn963PEVrpvgq+8zwL4hivLby/3k0kC
wTSPwTkBmz6Zz+VZdtJcz3MlokLmGQoG46bKqQaFbaXdXGva9P5Ojh9gYA5yT1x9a+py/HzhQ55R2Tem9u3n+pwzpKpVUb2OaGsJ
Fr7eJ7mbzNSuSPMXeWAQcbyD3rvvC3jq/EF9pljMlyl7G5kguVPXHY15xrFroR1OS5026N3EZfkdTjCV0vgnw5d6hr0dvZlTG6ky
s5AEceOST24ry80xdTNlGtO6UVa2yS7f5m/1aOEvSh13t1PCvjLZLrPg7W7IJmVVM+Ow2Nnj8q+Qq+8/iZoS22q6po9msU1uUdFd
O6OMda+Er23a0vJ7Vx80MrRn8Div1fg7EqpgnRv8D/M+HzKlyVbrqQ0UUV9cecFFFFABRRRQAUUUUAFFFFAH7aaGbiCY724Jz1rp
xegHd1GOnWsvRbP9wGm+9V2WJA/zPtFfleXZe8Fho030PrcVXVWpcHv0GWbaPWsDVtQRt7MwGKb4g1KG0QLHKC2fWuTu9Qe5jO58
ccjNKT9o3YUI6XOE8fXMc92ZEfJHavPLrxBcWr7SmAO9dT4wlDXL+W/fpnrXD6jiWMluuPWvFeTwxEeex6tPE+zSRPL4tkmjx07Z
rKm113k+Y8daoNb7NzKeKpyKc1FHCU8DU2NZ1vbRNC7uxKvydaWzjMgyf1qvaWzPjPStaNEgj9DUYmqvsI50iGaJY0NZN3cBQy9z
V+7vAFK8Vzt7Nklu9GDTbuyKmmhEzp5hdjzVaXUuditVOWRiTzioSOrV9XTq+5qcvIX4buMTAs3eumsJkmQKMDNcMoYvXT6bbXkc
CXOPkqK9NVYalR0OjS0Vl3YzVO/sML93FdH4cjW5jHmrmretWNusZUL81eListq4OPtW9DenXjN2PLbu0dX3Kao69JMtnGIjnB6e
tdJqlo6MfSsq800PbGYqTsrqwWLfJy9B1ILc5uxgkuZfmbGauwB7WYW2DhnHSmqy28quPlGeanu43kZbmM/d56V2VLySl0CFRJm5
amaIB0O5c42+lWVhuGJmtflkHQDvWLpms+XKqz8e3auktrqG4iZkkBPZgeleHXjOm72N3TjU+EWDxVexRLZ3E5C5wUPanxa0ZJXR
X+U8YzXN6vE6y/aN4Jzyai0/zpJQ6d6pYOlKHOtDmc5wlY9E0G6s2u8XCDA7mui1h4rN11G3bzEH3FLdOOtcFoVrc318kSkjnrXX
65LbWlmkDuWeIZLjvXr5VTVKPNfXsceMqNmW/iTU7lnjbZhDnI4NYOpeIJZl8mWU4zxg1m6rrJhRoYz1O7eDzj0rmUunurxUMvy5
7mvclh/avnZ50J2dj03wt4kbRpF8wySoTu2q+K9M0jxYdcjWG88skDCnArxW0CiNRvBra0q/ubWUOr4A9K4MTjnXfs3sjrjhUtep
6leKuWtJ+VPAauO1OKHTmZU596v3GuyX1gZIX3SomMemK5HVNTuLld78HpxXkVcLWk0pKyNaVoS03M/UdTS6JtBzI5wKo6itxpbJ
DPgEjinxwZl+0pgMnPNUPEU81zJFNcMSBgV9BTw2HdBRWsjJ1K0al3oi3batLDIDtyD3NXZPFD2+HfgVq2mgQyaZE8sY/eL1rH1H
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
KKKACiiigAooooAKKKKACiiigD//2Q==""",
}
def make_extras():
    import subprocess
    md=os.path.join(OUT,'media')
    for name,data in EMBEDDED_PHOTOS.items():
        f=os.path.join(md,name)
        if not os.path.exists(f):
            open(f,'wb').write(base64.b64decode(data))
    for v in ('summer-nest',):
        mp4=os.path.join(md,v+'.mp4'); poster=os.path.join(md,v+'-poster.jpg')
        if os.path.exists(mp4) and not os.path.exists(poster):
            ffm=shutil.which('ffmpeg')
            if ffm: subprocess.run([ffm,'-y','-loglevel','error','-ss','6','-i',mp4,'-frames:v','1','-q:v','3',poster])
make_extras()
for extra in ('cv.pdf',):
    if os.path.exists(os.path.join(ROOT,extra)): shutil.copy(os.path.join(ROOT,extra),OUT)
open(os.path.join(OUT,'index.html'),'w',encoding='utf-8').write(html)
host=re.sub(r'^https?://','',SITE).strip('/')
open(os.path.join(OUT,'CNAME'),'w').write(host+'\n')
open(os.path.join(OUT,'.nojekyll'),'w').write('')
AI_BOTS=['GPTBot','ChatGPT-User','OAI-SearchBot','CCBot','ClaudeBot','anthropic-ai','Claude-Web','Google-Extended','PerplexityBot','Bytespider','Amazonbot','Applebot-Extended','Meta-ExternalAgent','cohere-ai','Diffbot','ImagesiftBot','Omgilibot']
robots='User-agent: *\nAllow: /\n\n'+''.join(f'User-agent: {b}\nDisallow: /\n\n' for b in AI_BOTS)+f'Sitemap: {SITE}sitemap.xml\n'
open(os.path.join(OUT,'robots.txt'),'w').write(robots)
open(os.path.join(OUT,'sitemap.xml'),'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n</urlset>\n')

# ---- visible watermark on the published copies (the originals in media/ stay untouched)
def watermark_media():
    if not PROT.get('watermark',True): return
    text=PROT.get('watermark_text','© Deepak Nain'); skip=PROT.get('watermark_skip',['cover-','og.'])
    # How each photo or video appears on the page, measured once on a desktop screen:
    #   shown  = how wide it is shown, in screen pixels
    #   wkeep  = how much of its width is still visible after the page crops it (1 = all of it)
    #   hkeep  = the same for its height
    #   'c'    = put the watermark at the bottom middle (for the two videos at the top,
    #            whose crop changes with the window, so a corner mark could be cut off)
    # The watermark is scaled and placed from these, so that it looks the same size on
    # every picture and is never cut off at the edge. A file that is not listed here
    # uses the defaults below, which suit most photos.
    SHOWN_DEFAULT=374.0; TARGET=12.0   # the watermark should look about 12 screen pixels tall
    LOOK={
      'hero.mp4':(992,1,.50),'summer-nest.mp4':(964,1,1),
      'portrait.jpg':(450,1,1),'xenos-male.jpg':(700,1,1),'histology.jpg':(700,1,1),
      'male.mp4':(474,1,1),'sem-eye.jpg':(474,1,1),'female.jpg':(474,1,1),
      'female-planidia.jpg':(474,1,1),'pupal-caps.jpg':(578,1,1),'stylopised.mp4':(370,1,.702),
      'wasp-head.jpg':(290,1,1),'wasp-finger.jpg':(311,1,.998),'young-nest.jpg':(311,.751,1),
      'detector.jpg':(311,1,.998),'comb.jpg':(637,1,.867),'jar.jpg':(311,1,.998),
      'selfie.jpg':(311,.939,1),'fieldwork.jpg':(637,1,.867),'emergence.mp4':(311,.684,1),
      'crowded-nest.mp4':(311,1,.749),'cavity.mp4':(311,1,.749),'talk-isbe.jpg':(474,.660,1),
      'poster-eseb.jpg':(474,1,.968),'talk-esa.jpg':(964,1,.999),'isbe.jpg':(311,.812,1),
      'eseb.jpg':(311,.812,1),'esa.jpg':(311,.601,1),'thesis.jpg':(398,1,1),'group.jpg':(550,1,1),
    }
    def look(name):
        # a video's poster picture sits in exactly the same place, so it follows the video's entry
        if name.endswith('-poster.jpg') and name[:-11]+'.mp4' in LOOK: name=name[:-11]+'.mp4'
        v=LOOK.get(name,(SHOWN_DEFAULT,1,1))
        shown,wkeep,hkeep=v[0],v[1],v[2]
        centre=len(v)>3 and v[3]=='c'   # put it at the bottom middle, where no crop can reach it
        frac=min(0.034,max(0.020,TARGET/shown))   # kept within sensible limits for phones too
        return frac,float(wkeep),float(hkeep),centre
    fonts=['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf','/Library/Fonts/Arial Bold.ttf','C:/Windows/Fonts/arialbd.ttf']
    font=next((f for f in fonts if os.path.exists(f)),None)
    try:
        from PIL import Image,ImageDraw,ImageFont
    except ImportError:
        print('NOTE: the Pillow package is not installed, so photos were published WITHOUT the watermark (run: pip install pillow).'); Image=None
    mdir=os.path.join(OUT,'media'); n_img=n_vid=0
    ffm=shutil.which('ffmpeg')
    if not ffm: print('NOTE: ffmpeg is not installed, so videos were published WITHOUT the watermark.')
    for f in sorted(os.listdir(mdir)):
        if any(f.startswith(p) for p in skip): continue
        path=os.path.join(mdir,f); low=f.lower()
        if Image and low.endswith(('.jpg','.jpeg')):
            im=Image.open(path).convert('RGBA'); w,h=im.size
            frac,wkeep,hkeep,centre=look(f); vw,vh=w*wkeep,h*hkeep
            size=max(14,round(vw*frac)); fnt=ImageFont.truetype(font,size) if font else ImageFont.load_default(size=size)
            lay=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
            bb=d.textbbox((0,0),text,font=fnt); tw,th=bb[2]-bb[0],bb[3]-bb[1]
            bottom=h*(1+hkeep)/2-vh*0.025
            x=(w-tw)/2 if centre else w*(1+wkeep)/2-vw*0.025-tw
            xy=(round(x-bb[0]),round(bottom-th-bb[1]))
            d.text((xy[0]+max(1,size//14),xy[1]+max(1,size//14)),text,font=fnt,fill=(0,0,0,120)); d.text(xy,text,font=fnt,fill=(255,255,255,185))
            Image.alpha_composite(im,lay).convert('RGB').save(path,quality=88,optimize=True,progressive=True); n_img+=1
        elif ffm and low.endswith('.mp4'):
            import subprocess
            tmp=path+'.wm.mp4'
            frac,wkeep,hkeep,centre=look(f)
            fs=f"w*{wkeep*frac:.5f}"
            xx="(w-tw)/2" if centre else f"w*{(1+wkeep)/2-wkeep*0.025:.5f}-tw"
            yy=f"h*{(1+hkeep)/2-hkeep*0.025:.5f}-th"
            vf=f"drawtext=text='{text}':{'fontfile='+font+':' if font else ''}fontsize={fs}:x={xx}:y={yy}:fontcolor=white@0.72:shadowcolor=black@0.5:shadowx=2:shadowy=2"
            r=subprocess.run([ffm,'-y','-loglevel','error','-i',path,'-vf',vf,'-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','-an','-movflags','+faststart',tmp])
            if r.returncode==0: os.replace(tmp,path); n_vid+=1
            else:
                print('NOTE: could not watermark',f,'(published without it)')
                if os.path.exists(tmp): os.remove(tmp)
    print(f'Watermarked {n_img} photos and {n_vid} videos.')
watermark_media()

# ---- check that every photo and video the page mentions exists
refs=set(re.findall(r'(?:src|poster)="(media/[^"]+)"',html))
missing=sorted(r for r in refs if not os.path.exists(os.path.join(OUT,r)))
if missing:
    fail('These files are named in content.json (or the page) but are not in the media folder:\n  '+'\n  '.join(missing)+'\nUpload them to the media folder, or fix the file name (capital letters and .jpg/.jpeg matter).')
print(f'Built {os.path.join(OUT,"index.html")}  ({len(pubs)} papers, {len(talks)} talks, {len(awards)} awards, {len(refs)} media files)')
