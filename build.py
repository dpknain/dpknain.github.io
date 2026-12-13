import json, os, re, shutil, sys, datetime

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
<header class="top"><div class="wrap bar"><a href="#" class="strong-link" style="display:contents"><strong>Deepak Nain</strong></a><nav aria-label="Sections"><a href="#research">Research</a><a href="#gallery">Gallery</a><a href="#publications">Publications</a><a href="#talks">Talks</a><a href="#awards">Awards</a><a href="#background">Background</a><a href="#contact">Contact</a></nav></div></header>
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
.films{{position:absolute;top:0;right:0;width:62%;height:100%;display:grid;grid-template-columns:1fr 1fr;gap:3px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 24%);mask-image:linear-gradient(90deg,transparent,#000 24%)}}
.stage video{{width:100%;height:100%;min-width:0;object-fit:cover;object-position:50% 38%;border-radius:0;display:block}}
.stage video#bgv2{{object-position:50% 50%}}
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
<div class="films"><video id="bgv" controlsList="nodownload noremoteplayback" disablePictureInPicture muted loop playsinline preload="auto" poster="media/hero-poster.jpg" src="media/hero.mp4" aria-label="A paper wasp emerging from its nest cell"></video><video id="bgv2" controlsList="nodownload noremoteplayback" disablePictureInPicture muted loop playsinline preload="auto" poster="media/male-hero-poster.jpg" src="media/male-hero.mp4" aria-label="A winged adult male Xenos gadagkari under the microscope"></video></div>
<div class="wrap"><div class="cap"><h1>{T(HERO["headline"])}</h1><p class="byline"><strong>Deepak Nain</strong>{T(HERO["role"])}<br>{T(HERO["affiliation"])}</p></div></div>
<button type="button" id="bgb">Pause videos</button>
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
</main>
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
function label(){b.textContent=allPaused()?'Play videos':'Pause videos'}
vs.forEach(function(v){v.onplay=v.onpause=label});
function play(){vs.forEach(function(v){var p=v.play();if(p)p.catch(label)})}
b.onclick=function(){if(allPaused())play();else vs.forEach(function(v){v.pause()})};
if(matchMedia('(prefers-reduced-motion: reduce)').matches||(navigator.connection&&navigator.connection.saveData)){vs.forEach(function(v){v.preload='none'});label()}else play();})();
</script>
</body>
</html>
''')
html=''.join(H).replace('https://www.deepaknain.in/',SITE).replace('@@COPYRIGHT@@',re.sub('<[^>]+>','',RIGHTS).replace('"',"'"))

# ---- write the finished site to dist/
if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
shutil.copytree(os.path.join(ROOT,'media'),os.path.join(OUT,'media'))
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
      'hero.mp4':(495,0.805,1,'c'),'male-hero.mp4':(495,0.503,1,'c'),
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
missing=sorted(r for r in refs if not os.path.exists(os.path.join(ROOT,r)))
if missing:
    fail('These files are named in content.json (or the page) but are not in the media folder:\n  '+'\n  '.join(missing)+'\nUpload them to the media folder, or fix the file name (capital letters and .jpg/.jpeg matter).')
print(f'Built {os.path.join(OUT,"index.html")}  ({len(pubs)} papers, {len(talks)} talks, {len(awards)} awards, {len(refs)} media files)')
