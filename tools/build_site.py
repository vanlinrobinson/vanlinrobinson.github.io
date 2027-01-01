import json, re, os, html, shutil, sys
OUT = sys.argv[1]
os.makedirs(OUT + '/assets', exist_ok=True)
SRC = '/mnt/project-files/portfolio'
shutil.copy(SRC + '/assets/photo.jpg', OUT + '/assets/photo.jpg')
shutil.copy(SRC + '/assets/Vanlin_Sathya_CV.pdf', OUT + '/assets/Vanlin_Sathya_CV.pdf')
js = open(SRC + '/data.js').read()
PUBS = json.loads(re.search(r'window\.PUBS = (\[.*?\]);\n', js, re.S).group(1))
PATENTS = json.loads(re.search(r'window\.PATENTS = (\[.*?\]);', js, re.S).group(1))
e = html.escape

NAV_MAIN = [('Publications', 'publications.html'), ('Research', 'research.html'), ('Teaching', 'teaching.html'), ('Experience', 'experience.html')]
NAV_MORE = [('Awards', 'awards.html'), ('Talks &amp; Media', 'talks.html'), ('Service', 'service.html'), ('News', 'news.html'), ('CV', 'assets/Vanlin_Sathya_CV.pdf')]

def page(fname, title, body, extra_head=''):
    navm = ''.join(f'<li class="masthead__menu-item"><a href="{h}"{" class=\"active\"" if h==fname else ""}>{t}</a></li>' for t, h in NAV_MAIN)
    navm += ''.join(f'<li class="masthead__menu-item more"><a href="{h}"{" class=\"active\"" if h==fname else ""}>{t}</a></li>' for t, h in NAV_MORE)
    navx = ''.join(f'<li><a href="{h}"{" class=\"active\"" if h==fname else ""}>{t}</a></li>' for t, h in NAV_MAIN + NAV_MORE)
    full = 'Vanlin Sathya, Ph.D.' if fname == 'index.html' else f'{title} - Vanlin Sathya'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="claude:search" content="An academic personal website for a wireless networking researcher in the AcademicPages style: a grey page with a left sidebar holding a round profile photo, name, title, location and profile links, a top menu, and pages for publications by year, research, teaching, experience, awards, talks and media, service and news. Similar to a faculty homepage or Jekyll academic site.">
<meta name="description" content="Vanlin Sathya, Ph.D.: private 5G/LTE, shared spectrum (CBRS), Wi-Fi/cellular coexistence and next-generation Wi-Fi.">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/academicons/1.9.4/css/academicons.min.css">
<link rel="stylesheet" href="style.css">
{extra_head}</head>
<body>
<div class="masthead"><div class="masthead__inner-wrap"><nav class="greedy-nav" aria-label="Main">
<a class="site-title{" active" if fname=="index.html" else ""}" href="index.html">Vanlin Sathya</a>
<ul class="visible-links">{navm}</ul>
<button type="button" id="theme-toggle" class="theme-toggle" aria-label="Switch light or dark theme"><i class="fas fa-fw fa-sun" aria-hidden="true"></i></button>
<button type="button" id="menu-toggle" class="menu-toggle" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
<ul class="hidden-links" id="hidden-links" hidden>{navx}</ul>
</nav></div></div>
<div id="main" role="main">
<div class="sidebar">
<div class="author__avatar"><img src="assets/photo.jpg" alt="Vanlin Sathya, Ph.D."></div>
<div class="author__content"><h3 class="author__name">Vanlin Sathya, Ph.D.</h3><p class="author__bio">Director of Research and Solutions Innovation</p></div>
<div class="author__urls-wrapper">
<button type="button" class="btn--follow" id="follow" aria-expanded="false">Follow</button>
<ul class="author__urls" id="author-urls">
<li><i class="fas fa-fw fa-location-dot" aria-hidden="true"></i>Campbell, California, USA</li>
<li><i class="fas fa-fw fa-building-columns" aria-hidden="true"></i>Celona Inc.</li>
<li><a href="mailto:vanlin@celona.io"><i class="fas fa-fw fa-envelope" aria-hidden="true"></i>Email</a></li>
<li><a href="https://scholar.google.com/citations?user=sLoGMYAAAAAJ&amp;hl=en"><i class="ai ai-fw ai-google-scholar" aria-hidden="true"></i>Google Scholar</a></li>
<li><a href="https://orcid.org/0000-0003-2987-7298"><i class="ai ai-fw ai-orcid" aria-hidden="true" style="color:#a6ce39"></i>ORCID</a></li>
<li><a href="https://dblp.org/pid/126/2518.html"><i class="ai ai-fw ai-dblp" aria-hidden="true"></i>DBLP</a></li>
<li><a href="https://www.webofscience.com/wos/author/record/T-2174-2019"><i class="ai ai-fw ai-clarivate" aria-hidden="true"></i>Web of Science</a></li>
<li><a href="assets/Vanlin_Sathya_CV.pdf"><i class="fas fa-fw fa-file-pdf" aria-hidden="true"></i>CV</a></li>
</ul></div>
</div>
<article class="page"><div class="page__inner-wrap"><section class="page__content">
<h1 class="page__title">{title}</h1>
{body}
</section></div></article>
</div>
<div class="page__footer"><footer>
<div class="page__footer-follow"><ul class="social-icons"><li><strong>Follow:</strong></li>
<li><a href="https://scholar.google.com/citations?user=sLoGMYAAAAAJ&amp;hl=en"><i class="ai ai-fw ai-google-scholar" aria-hidden="true"></i> Google Scholar</a></li>
<li><a href="https://orcid.org/0000-0003-2987-7298"><i class="ai ai-fw ai-orcid" aria-hidden="true"></i> ORCID</a></li></ul></div>
<div class="page__footer-copyright">&copy; 2026 Vanlin Sathya. Layout based on <a href="https://academicpages.github.io/">AcademicPages</a>.<br>Site last updated December 2026</div>
</footer></div>
<script src="site.js"></script>
</body>
</html>
'''

CSS = r'''
:root{--bg:#eee;--text:#222831;--muted:#5b616b;--link:#393e46;--accent:#4a95e0;--line:#c7cdd4;--border:#393e46;--foot:#222;--card:#fff}
:root[data-theme=dark]{--bg:#1b1d21;--text:#e6e6e6;--muted:#a9afb8;--link:#d7dbe0;--accent:#7ab6f0;--line:#3a3f47;--border:#9aa3ad;--foot:#111;--card:#24272c}
*{box-sizing:border-box;min-width:0}
html{font-size:18px;color-scheme:light dark}
body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,".SFNSText-Regular","San Francisco",Roboto,"Segoe UI","Helvetica Neue","Lucida Grande",Arial,sans-serif;line-height:1.5;overflow-x:clip}
a{color:var(--link)}
a:hover{color:var(--accent)}
img{max-width:100%}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.masthead{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--border)}
.masthead__inner-wrap{max-width:1280px;margin:0 auto;padding:0 1.5em}
.greedy-nav{position:relative;display:flex;align-items:center;min-height:3.6em}
.site-title{font-weight:700;color:var(--text);text-decoration:none;padding:.5em 0;margin-right:2.2em;border-bottom:3px solid transparent;white-space:nowrap}
.visible-links{display:flex;list-style:none;margin:0;padding:0;gap:0 1.55em;font-size:.94em}
.visible-links a{color:var(--text);text-decoration:none;padding:.5em 0;display:block;border-bottom:3px solid transparent;white-space:nowrap}
.site-title.active,.visible-links a.active{font-weight:700;border-color:var(--text)}
.site-title:hover,.visible-links a:hover{border-color:var(--muted);color:var(--text)}
.theme-toggle{margin-left:auto;background:none;border:0;color:var(--text);font-size:1.05em;cursor:pointer;min-width:44px;min-height:44px}
.menu-toggle{margin-left:.5em;background:none;border:0;cursor:pointer;width:44px;height:44px;display:flex;flex-direction:column;justify-content:center;gap:5px;padding:0 6px}
.menu-toggle span{display:block;height:4px;border-radius:2px;background:var(--text)}
.hidden-links{position:absolute;right:0;top:100%;margin:6px 0 0;padding:.4em 0;list-style:none;background:var(--card);border:1px solid var(--line);border-radius:4px;box-shadow:0 4px 14px rgba(0,0,0,.12);min-width:13em}
.hidden-links a{display:block;padding:.45em 1.1em;color:var(--text);text-decoration:none}
.hidden-links a:hover,.hidden-links a.active{background:var(--bg)}
#main{max-width:1100px;margin:0 auto;padding:2.6em 1.5em 0;display:grid;grid-template-columns:185px minmax(0,1fr);gap:0 2.2em;align-items:start}
.sidebar{position:sticky;top:5.2em;font-size:.82em}
.author__avatar img{width:100%;max-width:185px;border-radius:50%;padding:5px;border:1px solid var(--border);display:block;aspect-ratio:1/1;object-fit:cover;object-position:50% 20%}
.author__name{font-size:1.2em;margin:.6em 0 0;line-height:1.25}
.author__bio{margin:.6em 0 1.2em}
.author__urls{list-style:none;margin:0;padding:0}
.author__urls li{display:flex;align-items:flex-start;gap:.55em;padding:.28em 0;line-height:1.35}
.author__urls a{text-decoration:none;color:var(--text);display:flex;align-items:center;gap:.55em}
.author__urls a:hover{text-decoration:underline}
.author__urls i{flex:none;width:1.1em;text-align:center;font-size:1.05em;margin-top:.1em}
.btn--follow{display:none}
.page{max-width:780px}
.page__title{font-size:1.6em;margin:0 0 .55em;line-height:1.1}
.page__content p{margin:0 0 1.3em}
.page__content h2{font-size:1.25em;margin:2.2em 0 .5em;padding-bottom:.5em;border-bottom:1px solid var(--line)}
.page__content h2+hr{display:none}
.page__content h3{font-size:1.05em;margin:1.6em 0 .4em}
.page__content ul,.page__content ol{padding-left:1.4em}
.page__content li{margin:.35em 0}
.page__content ul.items>li{margin:0 0 1.1em}
.page__content em{font-style:italic}
.wordwrap{margin-bottom:1em}
.stat-line{display:flex;flex-wrap:wrap;gap:.6em 2em;margin:0 0 1.4em;padding:.8em 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);font-size:.92em}
.stat-line b{font-size:1.25em}
.pub-years{margin:20px 0;padding:12px 0;border-top:1px solid #6c9a8b;border-bottom:1px solid #6c9a8b;text-align:center;line-height:2}
.pub-years button{background:none;border:0;font:inherit;color:var(--accent);cursor:pointer;margin:0 4px;padding:2px 4px;min-height:36px}
.pub-years button:hover{text-decoration:underline}
.pub-years button[aria-pressed=true]{font-weight:700;color:var(--text);text-decoration:underline}
.pub-years .sep{color:var(--muted)}
.year-publications[hidden]{display:none}
.pub-heading{text-align:center;color:var(--accent);margin:10px 0 20px!important}
.year-publications h3:not(.pub-heading){color:#444;border-bottom:1px solid #ddd;padding-bottom:4px}
:root[data-theme=dark] .year-publications h3:not(.pub-heading){color:#ccc;border-color:#3a3f47}
.year-publications li{margin:0 0 .9em}
.pi{margin-left:.35em;text-decoration:none}
.cites{color:var(--muted);font-size:.85em;margin-left:.3em}
.news-item{display:grid;grid-template-columns:9em minmax(0,1fr);gap:.2em 1em;padding:.7em 0;border-bottom:1px solid var(--line)}
@media(max-width:600px){.news-item{grid-template-columns:1fr}}
.video{display:block;margin:0 0 1.6em}
.page__footer{margin-top:3em;background:var(--foot);color:#fff;font-size:.85em}
.page__footer footer{max-width:1100px;margin:0 auto;padding:1.4em 1.5em 2em}
.page__footer a{color:#ddd;text-decoration:none}
.page__footer a:hover{color:#fff;text-decoration:underline}
.social-icons{list-style:none;padding:0;margin:0 0 1em;display:flex;flex-wrap:wrap;gap:.3em 1.2em;text-transform:uppercase;font-weight:700}
@media(min-width:1181px){.menu-toggle,.hidden-links{display:none!important}}
@media(max-width:1180px){.visible-links .more{display:none}}
@media(max-width:1024px){.sidebar{font-size:.8em}#main{grid-template-columns:160px minmax(0,1fr)}}
@media(max-width:820px){
 .visible-links{display:none}
 #main{grid-template-columns:1fr;padding-top:1.4em}
 .sidebar{position:static;display:grid;grid-template-columns:90px minmax(0,1fr);gap:0 1em;align-items:center;margin-bottom:1.6em;padding-bottom:1.2em;border-bottom:1px solid var(--line);font-size:.85em}
 .author__avatar img{max-width:90px}
 .author__bio{margin:.3em 0 0}
 .author__urls-wrapper{grid-column:1/-1;margin-top:.8em}
 .btn--follow{display:inline-flex;align-items:center;min-height:40px;padding:0 1.2em;border:1px solid var(--border);border-radius:4px;background:var(--card);color:var(--text);font:inherit;cursor:pointer}
 .author__urls{display:none;margin-top:.6em}
 .author__urls.open{display:block}
 .theme-toggle{margin-left:auto}
 .menu-toggle{margin-left:0}
}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto}}

.mentees{list-style:none;padding:0!important;margin-left:0!important;margin:.6em 0 1.6em;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:.8em}
.mentee{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--accent);border-radius:4px;padding:.75em .9em;font-size:.82em;line-height:1.4}
.m-name{font-weight:700;font-size:1.08em;margin-bottom:.35em}.m-name a{text-decoration:none}.m-name a:hover{text-decoration:underline}
.m-row{display:flex;gap:.55em;margin-top:.25em;color:var(--muted)}.m-row:last-child{color:var(--text)}
.m-lbl{flex:none;width:2.9em;font-size:.72em;text-transform:uppercase;letter-spacing:.05em;font-weight:700;padding-top:.2em;color:var(--muted)}.m-lbl.now{color:var(--accent)}
.m-src{font-size:.78em;color:var(--muted);font-style:italic;margin-left:.3em;white-space:nowrap}
.m-note{font-size:.78em;color:var(--muted)}

.pdf-btn{display:inline-block;font-size:.72em;font-weight:700;line-height:1.5;padding:0 .45em;margin-left:.2em;border:1px solid #c0392b;border-radius:3px;color:#c0392b;text-decoration:none;white-space:nowrap;vertical-align:1px}.pdf-btn:hover{background:#c0392b;color:#fff}

a.person{color:var(--accent);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:2px;font-weight:600}a.person:hover{text-decoration-thickness:2px}
.m-sub{margin:.3em 0 0 2.65em;font-size:.88em;color:var(--muted)}
'''

JS = r'''
{
const root=document.documentElement;
try{const t=localStorage.getItem('vs-theme');if(t)root.dataset.theme=t}catch(e){}
const tb=document.getElementById('theme-toggle');
const icon=()=>{tb.firstElementChild.className='fas fa-fw '+(root.dataset.theme==='dark'?'fa-moon':'fa-sun')};icon();
tb.addEventListener('click',()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('vs-theme',root.dataset.theme)}catch(e){}icon()});
const mt=document.getElementById('menu-toggle'),hl=document.getElementById('hidden-links');
mt.addEventListener('click',e=>{e.stopPropagation();hl.hidden=!hl.hidden;mt.setAttribute('aria-expanded',!hl.hidden)});
document.addEventListener('click',e=>{if(!hl.hidden&&!hl.contains(e.target)){hl.hidden=true;mt.setAttribute('aria-expanded','false')}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!hl.hidden){hl.hidden=true;mt.setAttribute('aria-expanded','false');mt.focus()}});
const fb=document.getElementById('follow'),au=document.getElementById('author-urls');
fb.addEventListener('click',()=>{au.classList.toggle('open');fb.setAttribute('aria-expanded',au.classList.contains('open'))});
const yrs=document.querySelector('.pub-years');
if(yrs)yrs.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;for(const x of yrs.querySelectorAll('button'))x.setAttribute('aria-pressed',x===b);for(const d of document.querySelectorAll('.year-publications'))d.hidden=d.id!=='pub-'+b.dataset.y});
}

// Live Google Scholar numbers, refreshed weekly by a GitHub Action into assets/scholar.json
fetch('assets/scholar.json',{cache:'no-cache'}).then(r=>r.ok?r.json():null).then(d=>{if(!d)return;
const f=n=>Number(n).toLocaleString('en-US');
for(const el of document.querySelectorAll('[data-stat]')){const v=d[el.dataset.stat];if(v)el.textContent=f(v)}
const K=Object.entries(d.papers||{});const lcp=(a,b)=>{let i=0;while(i<a.length&&a[i]===b[i])i++;return i};
for(const el of document.querySelectorAll('.cites[data-t]')){const t=el.dataset.t;let best=0,v=0;for(const [k,n] of K){const l=lcp(t,k);if(l>best||(l===best&&n>v)){best=l;v=n}}
if(v&&best>=Math.min(25,t.length)){el.textContent='[Cited by '+v+']';el.hidden=false}}
}).catch(()=>{});
'''
open(OUT + '/style.css', 'w').write(CSS)
import os as _os
_sj = OUT + '/assets/scholar.json'
if not _os.path.exists(_sj):
    json.dump({'updated': None, 'citations': 2030, 'h': 23, 'i10': 49,
               'papers': {re.sub(r'[^a-z0-9]', '', p['t'].lower())[:60]: p['c'] for p in PUBS if p.get('c')}},
              open(_sj, 'w'), indent=1)
open(OUT + '/site.js', 'w').write(JS)

# ---------- helpers
def auth(a):
    a = e(a.replace('*', ''))
    return re.sub(r'(R\. )?V\. Sathya', lambda m: f'<strong>{m.group(0)}</strong>', a)
def schl(p):
    if p.get('s'):
        return f"https://scholar.google.com/citations?view_op=view_citation&amp;hl=en&amp;user=sLoGMYAAAAAJ&amp;citation_for_view={p['s']}"
    from urllib.parse import quote
    return 'https://scholar.google.com/scholar?q=' + quote('"' + p['t'] + '"')
def venue(v):
    v = re.sub(r'^Proc\. of ', 'Proc. ', v)
    return e(v)
def cite(p, link=True):
    s = f"{auth(p['a'])}, &ldquo;{e(p['t'])},&rdquo; <i>{venue(p['v'])}</i>"
    if p.get('y') and str(p['y']) not in p['v']: s += f", {p['y']}"
    s += '.'
    if p.get('ax'): s += f' <a class="pdf-btn" href="https://arxiv.org/pdf/{p["ax"]}" target="_blank" rel="noopener" title="Free PDF on arXiv"><i class="fas fa-file-pdf"></i> PDF</a>'
    if p.get('pdf'): s += f' <a class="pdf-btn" href="{e(p["pdf"])}" target="_blank" rel="noopener" title="Free full text"><i class="fas fa-file-pdf"></i> {"PDF" if not p.get("ax") else "Publisher PDF"}</a>'
    if link: s += f' <a class="pi" href="{schl(p)}" title="Google Scholar" aria-label="Google Scholar"><i class="fas fa-link"></i></a>'
    k = re.sub(r'[^a-z0-9]', '', p['t'].lower())[:60]
    s += f' <span class="cites" data-t="{k}"{"" if p.get("c") else " hidden"}>[Cited by {p.get("c") or 0}]</span>'
    return f'<li>{s}</li>'

# ---------- HOME
home = '''<p>I am the <em>Director of Research and Solutions Innovation</em> at <em>Celona Inc.</em> in California, where I lead applied research, field measurement campaigns and solution architecture for enterprise and industrial <em>private 5G/LTE networks</em>. My research focuses on <em>shared-spectrum wireless systems</em>, with particular emphasis on CBRS and the 3 GHz band, neutral-host networks, Wi-Fi/cellular coexistence and next-generation Wi-Fi. I joined Celona in 2021 as a <em>Senior Research Engineer in the CTO Office</em> (New Technology Initiatives), where I defined new technologies and the end-to-end private 5G architecture, including neutral host and seamless roaming between private 5G, macro cellular and Wi-Fi.</p>
<p>I also take this research into the field. I have been personally involved in <strong>more than 80 commercial private wireless deployments</strong> across the United States for Fortune 500 enterprises in big-box retail, healthcare, higher education, oil and gas, chemical plants, energy, distribution centers, warehouses and data centers. Many of these are nationwide, multi-site programs, together representing about <strong>$15 million</strong> in projects. On each one I apply the expertise from my Ph.D. and post-doctoral work on indoor coverage, interference management and spectrum sharing, end to end: from RF design and spectrum planning, to validating new use cases such as neutral-host cellular coverage, automated guided vehicles (AGVs), autonomous mobile robots (AMRs) and other robotics, to working directly with customers so that every network performs as intended. What I learn at these sites feeds directly back into my research and publications.</p>
<p>Before Celona, I was a <em>Post-doctoral Scholar</em> in the Department of Computer Science at the <em>University of Chicago</em> (2016&ndash;2021), funded by the National Science Foundation and advised by Prof. <a class="person" href="https://wireless.nd.edu/people/faculty/4493/" target="_blank" rel="noopener">Monisha Ghosh</a> and Prof. <a class="person" href="https://people.ece.uw.edu/roy" target="_blank" rel="noopener">Sumit Roy</a>. There I built a real-time LTE/Wi-Fi coexistence testbed and led city-scale measurement studies of LAA and 5G in Chicago; these findings informed discussions at the FCC, IEEE 802.11 and ETSI BRAN and were covered by UChicago News, Fierce Wireless and SciTech Daily.</p>
<p>I received my <em>Ph.D. in Computer Science and Engineering</em> from the <em>Indian Institute of Technology (IIT) Hyderabad</em> in 2016, where my thesis addressed improving data rates of indoor users in LTE cellular networks. Before that, I obtained my <em>M.E. in Mobile and Pervasive Computing</em> (Silver Medalist) and <em>B.E. in Computer Science and Engineering</em> from <em>Anna University, Chennai</em>.</p>
<p>I work closely with industry and government, representing Celona at NTIA, the National Spectrum Consortium, the OnGo Alliance and IEEE, and I mentor research interns from universities across the US.</p>
<div class="stat-line"><span><b data-stat="citations">2,030+</b> citations</span><span><b data-stat="h">23</b> h-index</span><span><b data-stat="i10">49</b> i10-index</span><span><b>130+</b> papers, patents and reports</span></div>
<h2 id="research-interests">Research Interests</h2>
<p>My research lies broadly in <em>wireless networking and spectrum sharing</em>, with a focus on making private and public networks work well together indoors and out. Key areas include:</p>
<ul>
<li>Private 5G/LTE networks and neutral-host architectures</li>
<li>Shared spectrum: CBRS (3.55&ndash;3.7 GHz), the 3 GHz band and C-band coexistence</li>
<li>5G NR-U/LAA and Wi-Fi coexistence in the 5 and 6 GHz unlicensed bands</li>
<li>Wi-Fi 6/7/8 resource allocation and multi-AP coordination</li>
<li>5G NR mmWave and mid-band performance measurement</li>
<li>Small cells, HetNets, D2D and full-duplex communication</li>
<li>IoT and M2M scheduling</li>
<li>AI/ML and agentic AI for wireless network management</li>
</ul>
<p>The overall goal is energy-efficient, low-latency and scalable wireless architectures that meet growing demand for capacity, reliability and connectivity. If you are interested in collaborating, feel free to contact me at <em><a href="mailto:vanlin@celona.io">vanlin@celona.io</a></em>.</p>
<h2 id="career-highlights">Career Highlights</h2>
<ul class="items">
<li><strong>Policy and Standards Impact</strong><br>Spectrum-sharing findings recognised at the FCC and the US Congress; results cited by Cisco in contributions to ETSI BRAN and IEEE 802.11; technical input to NTIA and NSC PATHSS.</li>
<li><strong>Research Contributions</strong><br>Author of <strong>45+ journal papers</strong> and <strong>60+ conference papers</strong> in venues including IEEE/ACM Transactions on Networking, IEEE Transactions on Wireless Communications, IEEE Wireless Communications and IEEE INFOCOM, and inventor on five US patent applications.</li>
<li><strong>Editorial and Scholarly Service</strong><ul><li>Editor-in-Chief, <em>EAI Endorsed Transactions on Mobile Communications and Applications</em></li><li>Editor, <em>Elsevier Physical Communication</em></li><li>TPC member for IEEE ICC, EuCNC &amp; 6G Summit and others; reviewer for leading IEEE journals (<a href="https://www.webofscience.com/wos/author/record/T-2174-2019">196 verified reviews</a>)</li></ul></li>
<li><strong>Industry Engagement</strong><br>Live private 5G demonstrations at Honeywell User Group (USA and Europe), Mobility Field Days 13 and 14, and an IEEE FNWF 2025 industry panel on private 5G for Industry 4.0/5.0.</li>
<li><strong>Fellowships and Awards</strong><ul><li>NSF-funded post-doctoral fellowship, University of Chicago (2016&ndash;2021)</li><li>MHRD Ph.D. Research Fellowship, Government of India (2011&ndash;2016)</li><li>Best Poster Award, IEEE ICACCI 2018</li></ul></li>
<li><strong>Teaching and Mentorship</strong><br>Adjunct Lecturer at the University of Illinois at Chicago; mentored graduate and undergraduate researchers who went on to Ph.D. programs and to Amazon, Microsoft and Morgan Stanley.</li>
</ul>
'''

# ---------- PUBLICATIONS
by = lambda k: [p for p in PUBS if p['k'] == k]
pb = '<div class="wordwrap">You can also find my articles on <a href="https://scholar.google.com/citations?user=sLoGMYAAAAAJ&amp;hl=en">my Google Scholar profile</a>. Click <b>PDF</b> to open a free copy of the paper where one is available; <i class="fas fa-link"></i> opens the Google Scholar entry.</div>\n'
pb += '<h2>Book Chapters</h2><hr><ol>' + ''.join(cite(p) for p in by('chapter')) + '</ol>\n'
pb += '<h2>Patents</h2><hr><ol>'
from urllib.parse import quote
for t in PATENTS:
    t2 = re.sub(r'(R\. )?V\. Sathya', lambda m: f'<strong>{m.group(0)}</strong>', e(t.rstrip('.')))
    ttl = next((x for x in t.split(', ') if len(x.split()) > 4 and not x.startswith('and ') and 'Patent' not in x), t)
    pb += f'<li>{t2}. <a class="pi" href="https://patents.google.com/?q={quote(chr(34)+ttl+chr(34))}" title="Google Patents" aria-label="Google Patents"><i class="fas fa-link"></i></a></li>'
pb += '</ol>\n<h2>White Papers and Datasets</h2><hr><ol>' + ''.join(cite(p, i not in (1, 2)) for i, p in enumerate(by('whitepaper') + by('dataset'))) + '</ol>\n'
pb += '<h2>Journals and Conference Publications</h2><hr><p>Please click a year to view the corresponding publications.</p>\n'
main = [p for p in PUBS if p['k'] in ('journal', 'conference', 'preprint', 'poster') and p.get('y')]
years = sorted({p['y'] for p in main}, reverse=True)
pb += '<div class="pub-years" role="group" aria-label="Choose a year">' + ' <span class="sep">|</span> '.join(f'<button type="button" data-y="{y}" aria-pressed="{"true" if i==0 else "false"}">{y}</button>' for i, y in enumerate(years)) + '</div>\n'
LBL = [('journal', 'Journal Articles'), ('conference', 'Conference Papers'), ('preprint', 'Preprints'), ('poster', 'Short Papers and Posters')]
for i, y in enumerate(years):
    pb += f'<div id="pub-{y}" class="year-publications"{"" if i==0 else " hidden"}><h3 class="pub-heading">Publications in {y}</h3>'
    for k, l in LBL:
        items = [p for p in main if p['y'] == y and p['k'] == k]
        if items: pb += f'<h3>{l}</h3><ol>' + ''.join(cite(p) for p in items) + '</ol>'
    pb += '</div>\n'

# ---------- RESEARCH
def keyp(*frags):
    out = []
    for f in frags:
        p = next((p for p in PUBS if f.lower() in p['t'].lower()), None)
        if p:
            link = f'https://arxiv.org/abs/{p["ax"]}' if p.get('ax') else schl(p)
            pdf = f'https://arxiv.org/pdf/{p["ax"]}' if p.get('ax') else p.get('pdf')
            btn = f' <a class="pdf-btn" href="{e(pdf)}" target="_blank" rel="noopener" title="Free PDF"><i class="fas fa-file-pdf"></i> PDF</a>' if pdf else ''
            out.append(f'<li><a href="{link}">{e(p["t"])}</a>, <i>{venue(p["v"])}</i>.{btn}</li>')
    return '<p><strong>Selected papers</strong></p><ul>' + ''.join(out) + '</ul>' if out else ''
R = [
('Private 5G Networks and Neutral Host', ['At Celona I lead measurement campaigns of commercial private 5G/LTE deployments in refineries, petrochemical plants, warehouses, hospitals and enterprise campuses. These studies compare private cellular with Wi-Fi, DAS and outdoor macro networks on coverage, throughput, roaming, voice and battery life, and turn the results into products, white papers and peer-reviewed publications.', 'A recent focus is the neutral host: one shared indoor network that carries both enterprise traffic and public carrier subscribers over shared spectrum. With the University of Notre Dame we compared real neutral-host deployments against macro and Wi-Fi, showing how shared infrastructure can fix indoor cellular coverage.'],
 ('neutral-host networks over shared spectrum', 'Neutral-Hosts In The Shared Mid-Bands', 'Private networks: Evolution', 'Indoor Performance Comparison between Outdoor Macro', 'Roaming Performance Analysis')),
('Private 5G Use Cases: IT/OT, AMRs and Industry 5.0', ['I take private 5G from the lab into real industrial use cases. In refineries and petrochemical plants, I study how to separate IT and OT traffic on one private network, so that safety and control traffic keeps its latency and reliability while enterprise traffic shares the same radio network. This work led to the IT/OT Engineer&rsquo;s Playbook for private wireless in oil refineries and petrochemical plants, and to live IT/OT demonstrations of real-time OT sensor monitoring and safety alerts.', 'In warehouses and factories I evaluate AI-based autonomous mobile robots (AMRs) and AGVs running over private 5G as a step toward Industry 5.0, measuring the coverage, handover and latency they need. Other use cases include smart agriculture, in-building voice and yard management.'],
 ('OT and IT Traffic Separation in Refinery', 'Industry 5.0 Using AI-Based AMRs', 'IT/OT Engineer', 'Measurement of Commercial Outdoor Private Network Deployment in Refinery', 'Warehouse Deployment: A Comparative', 'Private 5G Deployment on Smart Agriculture')),
('Shared Spectrum: CBRS, C-band and the 3 GHz Band', ['Mid-band spectrum is increasingly shared between federal and commercial users. My work characterises indoor and outdoor propagation of commercially deployed networks in shared spectrum and measures adjacent-channel interference between C-band macro networks and CBRS. These results were presented to the NTIA Multi-Stakeholder Forum and the National Spectrum Consortium (PATHSS) as input to 3 GHz band studies.'],
 ('Adjacent Channel Interference between C-band', 'Indoor DAS using CBRS N48', 'A Measurement Campaign of Commercial Private Network')),
('Wi-Fi and Cellular Coexistence in Unlicensed Bands', ['At the University of Chicago, with Prof. <a class="person" href="https://wireless.nd.edu/people/faculty/4493/" target="_blank" rel="noopener">Monisha Ghosh</a> and Prof. <a class="person" href="https://people.ece.uw.edu/roy" target="_blank" rel="noopener">Sumit Roy</a>, I built a real-time LTE/Wi-Fi coexistence testbed on National Instruments hardware and developed analytical models of LAA and Wi-Fi coexistence, including the impact of energy-detection thresholds, CSAT duty cycling and hidden nodes.', 'We then ran the city-scale measurement studies of LAA deployments in Chicago, which found severe degradation of Wi-Fi performance. The work was cited by Cisco in contributions to ETSI BRAN and IEEE 802.11 and recognised at the FCC and the US Congress.'],
 ('Analytical Modeling of Wi-Fi and LTE-LAA', 'Measurement-based coexistence studies of LAA', 'Hidden-Nodes in coexisting', 'Standardization Advances For Cellular and Wi-Fi', 'Machine Learning enabled Spectrum Sharing')),
('Next-Generation Wi-Fi', ['With collaborators at the University of Washington I study Wi-Fi 7 multi-link operation and Wi-Fi 8 multi-AP coordination: coordinated beamforming, access point cluster formation, coordinated spatial reuse and cross-layer channel sounding.'],
 ('IEEE 802.11be Network Throughput', 'Wi-Fi 8 Coordinated Beamforming: A Cross', 'Model Driven Optimization Toward Next-Generation Multi-AP')),
('5G mmWave and Mid-band Performance', ['Using smartphone-based measurement tools, we compared commercial 5G mmWave and mid-band deployments across cities, studied outdoor-to-indoor mmWave coverage and showed how device thermal limits throttle 5G performance.'],
 ('A Comparative Measurement Study of Commercial 5G mmWave', 'comprehensive analysis of the coverage and performance of 4G and 5G', 'Device Thermal Performance')),
('AI for Wireless Network Management', ['I apply machine learning to spectrum sharing and cell selection, and more recently agentic AI for safe, cost-aware management of private 5G/6G networks, including benchmarks for AI agents operating enterprise networks.'],
 ('Optimizing Unlicensed Coexistence Network Performance', 'AgentPN Loop', 'What will enterprise 6G be')),
('Small Cells and Heterogeneous Networks (Ph.D. work)', ['My Ph.D. at IIT Hyderabad, advised by Dr. <a class="person" href="https://people.iith.ac.in/tbr/" target="_blank" rel="noopener">Bheemarjuna Reddy Tamma</a>, addressed indoor LTE users: femtocell placement and power control, decoupled uplink/downlink access, D2D relaying, hybrid-access femtocells and interference coordination.'],
 ('On placement and dynamic power control of femtocells', 'On improving SINR in LTE hetnets with D2D relays', 'Heterogeneous Networks: From small cells')),
]
rb = ''.join(f'<section><h2>{t}</h2>' + ''.join(f'<p>{x}</p>' for x in ps) + keyp(*k) + '</section>' for t, ps, k in R)

# ---------- TEACHING
tb = '''<h2>Teaching Experience</h2><hr><ul class="items">
<li><strong>ECE 436: Computer Communication Networks II</strong><br>Adjunct Lecturer, Department of Electrical and Computer Engineering, University of Illinois at Chicago<br><em>Spring 2020</em></li>
<li><strong>Short Course on Private 5G Networks</strong><br>NIST University, India<br><em>2025</em></li>
<li><strong>Teaching Assistant</strong><br>Department of Computer Science and Engineering, IIT Hyderabad<br><em>2012 &ndash; 2016</em><br>CS 5070 Networked Wireless Systems (2013&ndash;2016), CS 3030 Operating Systems (2012&ndash;2014), CS 3040 Computer Networks (2012), ID 1061 Introduction to Computer Programming (2012).</li>
</ul>
<h2>Invited Lectures and Training Programs</h2><hr><ul>
<li>&ldquo;Wireless Communication: Past, Present, Future&rdquo;, Short Term Training Program, GRIET, Hyderabad, November 2020</li>
<li>&ldquo;5G Wireless Communication and Beyond&rdquo;, webinar, Rohini College of Engineering &amp; Technology, May 2020</li>
<li>&ldquo;Will Spectrum Sharing Quench the Need of Future Wireless (6G)?&rdquo;, University of Illinois at Chicago, January 2020</li>
<li>&ldquo;Open Challenges in IoT&rdquo;, Jansons Institute of Technology, July 2016</li>
<li>&ldquo;Recent Trends in Mobile Communication&rdquo;, Velammal Engineering College, December 2014</li>
</ul>
<h2>Mentoring</h2><hr>
<p>Mentor, Lumiere Research Scholar Program (2022&ndash;2023), and the IIT Hyderabad Alumni Mentorship Program.</p>
<h3>Lumiere Research Scholar Program</h3><ul class="mentees"><li class="mentee"><div class="m-name"><a href="https://scholar.google.com/citations?user=vXwLzRoAAAAJ&amp;hl=en">Onur Sahin</a></div><div class="m-row"><span class="m-lbl">Then</span>Lumiere Research Scholar</div><div class="m-row"><span class="m-lbl now">Now</span>Bocconi University, Italy</div><div class="m-sub">Co-author on private 5G/6G papers</div></li></ul>
<h3>Graduate Interns</h3><ul class="mentees"><li class="mentee"><div class="m-name"><a href="https://mugaizz.com/">Mugahed Izzeldin</a></div><div class="m-row"><span class="m-lbl">Then</span>University of Utah, USA</div><div class="m-row"><span class="m-lbl now">Now</span>Ph.D., Univ. of Utah, USA</div></li><li class="mentee"><div class="m-name">Lyutianyang Zhang</div><div class="m-row"><span class="m-lbl">Then</span>Univ. of Washington, USA</div><div class="m-row"><span class="m-lbl now">Now</span>Researcher, Chongqing Univ., China</div></li><li class="mentee"><div class="m-name">Milind Thilani</div><div class="m-row"><span class="m-lbl">Then</span>IIT Kharagpur, India</div><div class="m-row"><span class="m-lbl now">Now</span>Amazon, USA</div></li><li class="mentee"><div class="m-name">Varsha Venkat</div><div class="m-row"><span class="m-lbl">Then</span>Stony Brook Univ., USA</div><div class="m-row"><span class="m-lbl now">Now</span>Intuit, USA</div></li><li class="mentee"><div class="m-name">Rithi Ramji</div><div class="m-row"><span class="m-lbl">Then</span>Univ. of Florida, USA</div><div class="m-row"><span class="m-lbl now">Now</span>Microsoft, USA</div></li><li class="mentee"><div class="m-name">Keshav Goel</div><div class="m-row"><span class="m-lbl">Then</span>NIT, India</div><div class="m-row"><span class="m-lbl now">Now</span>Amazon, India</div></li><li class="mentee"><div class="m-name">Riddhi Rex</div><div class="m-row"><span class="m-lbl">Then</span>Anna University, India</div><div class="m-row"><span class="m-lbl now">Now</span>Stony Brook Univ., USA</div></li></ul>
<h3>Undergraduate Researchers</h3><ul class="mentees"><li class="mentee"><div class="m-name"><a href="https://ghoshs.github.io">Shrestha Ghosh</a></div><div class="m-row"><span class="m-lbl">Then</span>IIEST Shibpur, India</div><div class="m-row"><span class="m-lbl now">Now</span>Asst. Prof., IIT Kharagpur, India</div><div class="m-sub">Ph.D. MPI Informatics &middot; Postdoc T&uuml;bingen</div></li><li class="mentee"><div class="m-name">Arun Ramamurthy</div><div class="m-row"><span class="m-lbl">Then</span>IIT Bombay, India</div><div class="m-row"><span class="m-lbl now">Now</span>TCS Research, India</div></li><li class="mentee"><div class="m-name">Harsha Vardhan Gudivada</div><div class="m-row"><span class="m-lbl">Then</span>IIT Hyderabad, India</div><div class="m-row"><span class="m-lbl now">Now</span>Morgan Stanley, India</div></li><li class="mentee"><div class="m-name">Hemanth Narayanam</div><div class="m-row"><span class="m-lbl">Then</span>IIT Hyderabad, India</div></li><li class="mentee"><div class="m-name"><a href="https://sites.google.com/view/touheedatif/home">Touheed Anwar Atif</a></div><div class="m-row"><span class="m-lbl">Then</span>IIT Hyderabad, India</div><div class="m-row"><span class="m-lbl now">Now</span>Ph.D., Univ. of Michigan, USA</div></li><li class="mentee"><div class="m-name"><a href="https://akileshbadrinaaraayanan.github.io">Akilesh Badrinaaraayanan</a></div><div class="m-row"><span class="m-lbl">Then</span>IIT Hyderabad, India</div><div class="m-row"><span class="m-lbl now">Now</span>Ph.D., CMU, USA</div></li><li class="mentee"><div class="m-name">Sandeep Kumar</div><div class="m-row"><span class="m-lbl">Then</span>IIT Hyderabad, India</div><div class="m-row"><span class="m-lbl now">Now</span>WiSig Networks, India</div></li></ul>
'''

# ---------- EXPERIENCE
xb = '''<h2>Academic Qualifications</h2><hr><ul class="items">
<li><strong>Ph.D. in Computer Science and Engineering</strong><br>Indian Institute of Technology (IIT) Hyderabad, India<br><em>2011 &ndash; 2016</em><br>Supervisor: Dr. <a class="person" href="https://people.iith.ac.in/tbr/" target="_blank" rel="noopener">Bheemarjuna Reddy Tamma</a><br>Thesis: <a href="https://core.ac.uk/download/pdf/200793797.pdf" target="_blank" rel="noopener">&ldquo;On Improving Data Rates of Indoor Users in LTE Cellular Networks&rdquo;</a> <a class="pdf-btn" href="https://core.ac.uk/download/pdf/200793797.pdf" target="_blank" rel="noopener" title="Full thesis PDF"><i class="fas fa-file-pdf"></i> PDF</a></li>
<li><strong>M.E. in Mobile and Pervasive Computing (Silver Medalist)</strong><br>Anna University, Chennai, India<br><em>2009 &ndash; 2011</em><br>Thesis: &ldquo;Smart Sensor to Locate Fire-Fighters using WSN&rdquo;</li>
<li><strong>B.E. in Computer Science and Engineering</strong><br>Anna University, Chennai, India<br><em>2005 &ndash; 2009</em><br>Project: &ldquo;Implementing QoS for Various Internet Services&rdquo;</li>
</ul>
<h2>Industry Appointments</h2><hr><ul class="items">
<li><strong>Director of Research and Solutions Innovation</strong><br>Celona Inc., Campbell, California, USA<br><em>February 2024 &ndash; Present</em><br>Leads applied research and solution innovation for enterprise and industrial private 5G/LTE, neutral host and Wi-Fi convergence; drives field measurement campaigns in refineries, petrochemical plants, warehouses and enterprise campuses; represents Celona at NTIA, the National Spectrum Consortium (PATHSS), the OnGo Alliance and IEEE; builds university research partnerships and mentors research interns.</li>
<li><strong>Enterprise Deployments and Customer Success</strong><br>Celona Inc., nationwide, USA<br><em>2021 &ndash; Present</em><br>Personally involved in 80+ commercial private 5G/LTE deployments, many of them nationwide multi-site programs, for Fortune 500 customers, together representing about $15 million in projects. Applies Ph.D. and post-doctoral research in indoor coverage, interference management and shared spectrum to networks that run in production.
<ul>
<li><em>Industries:</em> big-box retail, healthcare, universities, oil and gas, chemical plants, energy, distribution centers, warehouses and data centers.</li>
<li><em>End-to-end ownership:</em> RF design and CBRS spectrum planning, on-site validation and performance measurement, and hand-off to operations.</li>
<li><em>New use cases:</em> neutral-host cellular coverage, private 5G for operational technology, AGVs, AMRs and other robotics, with testing to confirm each one works before go-live.</li>
<li><em>Customer success:</em> works directly with customer engineering and executive teams from design through go-live and beyond.</li>
<li><em>Research loop:</em> findings from these sites feed back into peer-reviewed papers, white papers and patents.</li>
</ul></li>
<li><strong>Advisory Board Member</strong><br>Veritus, Osaka, Japan<br><em>July 2025 &ndash; Present</em></li>
<li><strong>Senior Research Engineer, New Technology Initiatives (CTO Office)</strong><br>Celona Inc., Cupertino, California, USA<br><em>October 2021 &ndash; May 2024</em><br>Defined system architecture for end-to-end private 5G (RAN and 5G core), including neutral host and seamless roaming between private 5G, macro and Wi-Fi; built research prototypes and testbeds with academia, industry and government; led verification of 4G LTE and 5G NR/NR-U access points in CBRS, C-band and 6 GHz; filed patents and contributed to 3GPP, IEEE, 5G ACIA, the OnGo Alliance and NSC.</li>
</ul>
<h2>Academic Appointments</h2><hr><ul class="items">
<li><strong>Post-doctoral Scholar, Computer Science</strong><br>The University of Chicago, Chicago, Illinois, USA<br><em>November 2016 &ndash; September 2021</em><br>Advisors: Prof. <a class="person" href="https://wireless.nd.edu/people/faculty/4493/" target="_blank" rel="noopener">Monisha Ghosh</a> (University of Chicago) and Prof. <a class="person" href="https://people.ece.uw.edu/roy" target="_blank" rel="noopener">Sumit Roy</a> (University of Washington)<br>Funded by the National Science Foundation. Built a National Instruments real-time LTE/Wi-Fi coexistence testbed, designed algorithms for fair coexistence in the 5 GHz band, and led city-scale measurement studies of LAA/Wi-Fi coexistence and 5G mmWave and mid-band deployments in Chicago.</li>
<li><strong>Adjunct Lecturer, Electrical and Computer Engineering</strong><br>University of Illinois at Chicago, USA<br><em>January 2020 &ndash; May 2020</em><br>Taught ECE 436, Computer Communication Networks II.</li>
<li><strong>Project Officer, Computer Science and Engineering</strong><br>IIT Hyderabad, India<br><em>August 2016 &ndash; October 2016</em></li>
</ul>
<h2>Past and Current Research Collaborations</h2><hr>
<p>University of Chicago, University of Washington, University of Utah, University of Notre Dame, Johns Hopkins University, North Carolina A&amp;T State University, University of Northern Iowa, Lawrence Berkeley National Laboratory (UC Berkeley), Tiami Networks, Osaka University (Japan), Chongqing University (China), IIT Bhilai, NIT Warangal and NIST University (India).</p>
'''

# ---------- AWARDS
ab = '''<h2>Fellowships</h2><hr><ul class="items">
<li><strong>Post-doctoral Fellowship</strong><br>National Science Foundation (NSF), USA, at the University of Chicago<br><em>2016 &ndash; 2021</em></li>
<li><strong>Ph.D. Research Fellowship</strong><br>Ministry of Human Resource Development (MHRD), Government of India<br><em>2011 &ndash; 2016</em></li>
</ul>
<h2>Awards and Honors</h2><hr><ul class="items">
<li><strong>Recognition at the FCC and the US Congress</strong><br>Spectrum-sharing research findings recognised in US spectrum policy discussions.</li>
<li><strong>Research Cited in Standards Contributions</strong><br>Cisco, in contributions to ETSI BRAN and the IEEE 802.11 standardization committee<br><em>2020</em></li>
<li><strong>Invited Presentation, IEEE 802.11 Coexistence Workshop</strong><br>Real-time LTE/Wi-Fi coexistence results<br><em>2019</em></li>
<li><strong>Best Poster Award</strong><br>IEEE ICACCI 2018, for &ldquo;Exploring the Relationship between Socio-inspired CALM and Network Capacity through Regression Analysis&rdquo;<br><em>2018</em></li>
<li><strong>Top-10 Most Popular Article (6th)</strong><br>IEEE Consumer Electronics Magazine, &ldquo;A Feasible Cellular Internet of Things&rdquo;<br><em>2017</em></li>
<li><strong>Excellence in Research Award</strong><br>IIT Hyderabad<br><em>2013 &ndash; 2014</em></li>
<li><strong>Excellence in Academics Award</strong><br>First rank, Department of Computer Science and Engineering, IIT Hyderabad<br><em>2012 &ndash; 2013</em></li>
<li><strong>Silver Medal</strong><br>M.E. Mobile and Pervasive Computing, Anna University<br><em>2011</em></li>
</ul>
<h2>Travel Grants</h2><hr><ul>
<li>Full travel grant from IIT Hyderabad to present at IEEE ICNC 2015, Anaheim, USA</li>
<li>Travel grants for ACM MobiHoc 2013 and COMSNETS 2013 and 2015</li>
</ul>
'''

# ---------- TALKS
kb = '''<h2>Videos and Webinars</h2><hr><ul class="items">
<li><strong><a href="https://techfieldday.com/video/celona-ap-20-demo-one-access-point-for-private-lte-and-private-5g-networks/">Celona AP 20 Demo: One Access Point for Private LTE and Private 5G Networks</a></strong> <i class="fas fa-video" aria-hidden="true"></i><br>Mobility Field Day 14, with Puneet Shetty (<a href="https://techfieldday.com/appearance/celona-presents-at-mobility-field-day-14/">all Celona sessions</a>)<br><em>May 2026</em><br>A live demo of Celona&rsquo;s AP 20, a single access point that serves both private LTE and private 5G networks.</li>
<li><strong><a href="https://ott.techstrong.tv/mfd13/videos/celona-neutral-host-reliable-performance-in-the-real-world">Celona Neutral Host: Reliable Performance in the Real World</a></strong> <i class="fas fa-video" aria-hidden="true"></i><br>Mobility Field Day 13, Santa Clara, with Mehmet Yavuz (CTO, Celona)<br><em>May 2025 &middot; 29 minutes</em><br>An overview of the neutral host model and performance results from a Stanford Health Care deployment.</li>
<li><strong><a href="https://oilandgasiq.com/connected-worker/webinars/guide-to-ending-connectivity-woes-at-petrochemical-plants-with-private-5g">Guide to Ending Connectivity Woes at Petrochemical Plants with Private 5G</a></strong> <i class="fas fa-video" aria-hidden="true"></i><br>Oil &amp; Gas IQ webinar, with Pradhyum Ramkumar<br><em>April 2025</em></li>
<li><strong><a href="https://celona.wistia.com/s/u1vfh739pi318co">Fixing Indoor Cellular Coverage at Stanford Health Care Tri-Valley with Celona Neutral Host</a></strong> <i class="fas fa-video" aria-hidden="true"></i><br>Celona walkthrough video: side-by-side signal and speed tests inside the hospital, macro network at &minus;110 to &minus;115 dBm vs. neutral host at &minus;89 dBm, giving full AT&amp;T and T-Mobile coverage<br><em>February 2025 &middot; 6 minutes</em></li>
<li><strong><a href="https://celona.io/resources/rf-design-for-a-converged-wi-fi-7-and-private-5g-network">RF Design for a Converged Wi-Fi 7 and Private 5G Network</a></strong> <i class="fas fa-video" aria-hidden="true"></i><br>Celona session: live RF design of a 700,000 sq ft distribution center, moving mission-critical traffic to private 5G and halving the Wi-Fi access points needed<br><em>November 2026</em></li>
<li><strong><a href="https://celona.io/resources/industrial-ot-demo">Industrial OT Demo</a></strong> <i class="fas fa-video" aria-hidden="true"></i><br>Celona live demo, presented by Vanlin Sathya: real-time OT sensor monitoring and safety alerts over industrial private 5G<br><em>August 2026</em></li>
<li><strong><a href="https://celona.io/resources/10-considerations-for-robust-private-5g-wireless-implementation-for-yard-management">10 Considerations for Robust Private 5G Wireless Implementation for Yard Management</a></strong> <i class="fas fa-video" aria-hidden="true"></i><br>Celona architect-led webinar on private 5G for yard operations: real-time tracking, security, worker communication and WMS/YMS/IoT integration<br><em>On demand</em></li>
</ul>
<h2>Blogs and Web Articles</h2><hr><ul class="items">
<li><strong><a href="https://celona.io/resources/converged-wi-fi-7-and-private-5g-warehouse-design">Converged Wi-Fi 7 and Private 5G Warehouse Design</a></strong> <i class="fas fa-pen-nib" aria-hidden="true"></i><br>Celona blog, by Vanlin Sathya<br><em>December 2026</em></li>
<li><strong><a href="https://web.archive.org/web/20260715131549/https://www.celona.io/5g-lan/the-seven-critical-considerations-for-private-5g-in-oil-and-gas">The Seven Critical Considerations for Private 5G in Oil and Gas</a></strong> <i class="fas fa-pen-nib" aria-hidden="true"></i><br>Celona blog, by Vanlin Sathya<br><em>February 2025</em></li>
<li><strong><a href="https://web.archive.org/web/20260418134422/https://www.celona.io/refinery-tour">Refinery Tour</a></strong> <i class="fas fa-pen-nib" aria-hidden="true"></i><br>Celona web feature on private 5G in a refinery</li>
</ul>
<h2>Invited Talks, Panels and Demonstrations</h2><hr><ul>
<li>Live demonstration, &ldquo;IT/OT Convergence over Industrial Private 5G: Real-Time OT Sensor Monitoring and Safety Alerts&rdquo;, Celona Frequency event, San Jose, California, April 2026</li>
<li>Panel organizer and moderator, &ldquo;Private 5G Wireless for Enabling Industry 4.0/5.0&rdquo;, IEEE Future Networks World Forum, Bangalore, India, November 2025</li>
<li>Live private 5G demonstrations, Honeywell User Group, San Antonio, Texas (June 2025) and the Netherlands (November 2025)</li>
<li>&ldquo;Celona AP 20 Demo: One Access Point for Private LTE and Private 5G Networks&rdquo; (with P. Shetty), Mobility Field Day 14, May 2026</li>
<li>&ldquo;Celona Neutral Host &ndash; Reliable Performance in the Real World&rdquo; (with M. Yavuz), Mobility Field Day 13, May 2025</li>
<li>Webinar host, &ldquo;Guide to Ending Connectivity Woes at Petrochemical Plants with Private 5G&rdquo;, Oil &amp; Gas IQ, April 2025</li>
<li>Short course on Private 5G Networks, NIST University, India, 2025</li>
<li>&ldquo;Neutral Host: A Measurement Study on Routing and Mobility Management Between Public and Private Networks&rdquo;, IEEE Industry Connections Open RAN meeting, November 2024</li>
<li>&ldquo;3.5 GHz Indoor and Outdoor Deployment&rdquo;, NTIA Multi-Stakeholder Forum, Washington DC, October 2024</li>
<li>&ldquo;Propagation Characterization of Commercially Deployed Networks in Mid-Band Shared Spectrum in Indoor and Outdoor Environments&rdquo;, NSC PATHSS, Washington DC, July 2024</li>
<li>IEEE Study Group standards meeting on LTE/NR-U and Wi-Fi coexistence, January 2021</li>
<li>Real-time LTE/Wi-Fi coexistence results, IEEE 802.11 Coexistence Workshop, July 2019</li>
<li>Live demo, &ldquo;Association Fairness in LTE/Wi-Fi Coexistence&rdquo;, IEEE ICC 2018, Paris (National Instruments booth)</li>
<li>Live demo, &ldquo;LTE/Wi-Fi Coexistence: Impact of Interference on Real-time Video Streaming over Wi-Fi&rdquo;, IEEE DySPAN 2017, Baltimore</li>
</ul>
<h2>Media Coverage</h2><hr><ul>
<li><a href="https://news.uchicago.edu/story/more-cell-phone-data-use-negatively-affecting-wi-fi-performance-study-finds">&ldquo;More cell phone data use is negatively affecting Wi-Fi performance, study finds&rdquo;</a>, <em>UChicago News</em>, 2021</li>
<li><a href="https://www.fierce-network.com/tech/uc-research-finds-severe-degradation-wi-fi-due-to-laa">&ldquo;University of Chicago research finds &lsquo;severe&rsquo; degradation in Wi-Fi due to LAA&rdquo;</a>, <em>Fierce Wireless</em>, 2021</li>
<li><a href="https://scitechdaily.com/increased-cell-phone-data-use-is-negatively-affecting-wi-fi-performance/">&ldquo;Increased Cell Phone Data Use is Negatively Affecting Wi-Fi Performance&rdquo;</a>, <em>SciTech Daily</em>, 2021</li>
<li><a href="https://www.computerscience.uchicago.edu/news/laa-wifi/">LAA and Wi-Fi coexistence study</a>, <em>UChicago Computer Science</em>, 2021</li>
<li><a href="https://tech.slashdot.org/story/21/07/08/2047210/">Coverage of the Chicago LAA/Wi-Fi study</a>, <em>Slashdot</em>, 2021</li>
</ul>
<h2>Conference Presentations</h2><hr>
<p>Papers presented at IEEE ICNC 2026 (Maui), IEEE FNWF 2025 (Bangalore), IEEE ICNC 2025 (Honolulu), IEEE DySPAN 2024 (Washington DC), IEEE ICNC 2023 (Honolulu), IEEE 5G World Forum 2022 (Montreal), IEEE VTC 2022 (London), IEEE ICNC 2020 (Hawaii), IEEE VTC 2019 (Honolulu), IEEE GLOBECOM 2018 (Abu Dhabi), IEEE WTS 2017 (Chicago), IEEE GLOBECOM 2016 (Washington DC), IEEE WCNC 2016 (Doha), IEEE ICNC 2015 (Anaheim) and others.</p>
'''

# ---------- SERVICE
sb = '''<h2>Editorial Roles</h2><hr><ul>
<li>Editor-in-Chief, <em>EAI Endorsed Transactions on Mobile Communications and Applications</em></li>
<li>Editor, <em>Elsevier Physical Communication (PHYCOM)</em></li>
<li>Guest Editor, <em>MDPI</em>; Editorial Board Member, <em>Future Internet</em></li></ul>
<h2>Technical Program Committees and Session Chair</h2><hr><ul>
<li>TPC Member: IEEE TEMSMET 2026; IEEE ICC 2021, 2022; EuCNC &amp; 6G Summit 2021, 2022; COMNETSAT 2021, 2022; SPCOM 2020; NCC 2018&ndash;2020; COMSNETS Posters 2019</li>
<li>Session Chair: IEEE ICNC 2020 Technical Symposium and CNC Workshop</li></ul>
<h2>Peer Review</h2><hr><ul>
<li><strong>Verified record:</strong> 196 verified peer reviews for 27 journals, recorded on my <a href="https://www.webofscience.com/wos/author/record/T-2174-2019">Web of Science reviewer profile</a> (formerly Publons; ResearcherID T-2174-2019)</li>
<li><strong>Journals:</strong> IEEE Transactions on Wireless Communications, IEEE/ACM Transactions on Networking, IEEE Transactions on Mobile Computing, IEEE Transactions on Communications, IEEE Transactions on Cognitive Communications and Networking, IEEE Transactions on Vehicular Technology, IEEE Transactions on Electromagnetic Compatibility, IEEE Communications Letters, IEEE Wireless Communications Letters, IEEE Networking Letters, IEEE Access, Transactions on Emerging Telecommunications Technologies, Springer Wireless Personal Communications, Elsevier JNCA, Elsevier Computer Networks, Elsevier Computer Communications, Future Internet, EAI Endorsed Transactions</li>
<li><strong>Conferences:</strong> IEEE ICC 2018, 2022; IEEE VTC 2017, 2019, 2020; IEEE 5G World Forum 2020; UBICOMM 2020; NCC 2018&ndash;2020; IEEE ANTS 2014</li></ul>
<h2>Industry, Standards and Policy</h2><hr><ul>
<li>NTIA Multi-Stakeholder Forum (3 GHz band studies)</li><li>National Spectrum Consortium (PATHSS)</li><li>OnGo Alliance (CBRS)</li><li>3GPP, IEEE and 5G ACIA contributions</li></ul>
<h2>Professional Memberships</h2><hr><ul>
<li>IEEE (Communications Society, Young Professionals)</li><li>OnGo Alliance</li><li>National Spectrum Consortium</li></ul>
'''

# ---------- NEWS
N = [
('September 2026', 'Our paper <em>&ldquo;GPS-driven estimation of network quality in private network deployments&rdquo;</em> was published in <em>Springer Wireless Networks</em>.'),
('August 2026', 'Our paper <em>&ldquo;Indoor neutral-host networks over shared spectrum and shared infrastructure: a comparison study of real-world deployments&rdquo;</em> was published in <em>npj Wireless Technology</em>.'),
('May 2026', 'Presented the <a href="https://techfieldday.com/video/celona-ap-20-demo-one-access-point-for-private-lte-and-private-5g-networks/">Celona AP 20 demo</a> at <em>Mobility Field Day 14</em> with Puneet Shetty.'),
('May 2026', 'Two papers on Wi-Fi 8 multi-AP coordination were presented at <em>IEEE ICC 2026</em> in Glasgow, UK.'),
('February 2026', 'Presented two papers on indoor DAS with CBRS n48 and on DAS, Wi-Fi, neutral host and macro performance at <em>IEEE ICNC 2026</em> in Maui, Hawaii.'),
('January 2026', 'Three papers on indoor mid-band sharing and next-generation Wi-Fi channel sounding appeared at <em>IEEE CCNC 2026</em> in Las Vegas.'),
('November 2025', 'Organized and moderated the industry panel <em>&ldquo;Private 5G Wireless for Enabling Industry 4.0/5.0&rdquo;</em> at <em>IEEE FNWF 2025</em> in Bangalore, and presented our paper on IT/OT traffic separation in refineries.'),
('November 2025', 'Gave a live private 5G demonstration at the <em>Honeywell User Group</em> conference in the Netherlands.'),
('August 2025', 'Our survey <em>&ldquo;Private networks: Evolution, ecosystem, use cases, architecture, spectrum, and deployment challenges&rdquo;</em> was published in <em>Computer Communications</em>.'),
('July 2025', 'Joined the advisory board of <em>Veritus</em>, Osaka, Japan.'),
('June 2025', 'Gave a live private 5G demonstration at the <em>Honeywell User Group</em> conference in San Antonio, Texas.'),
('May 2025', 'Presented <a href="https://ott.techstrong.tv/mfd13/videos/celona-neutral-host-reliable-performance-in-the-real-world">Celona Neutral Host: Reliable Performance in the Real World</a> at <em>Mobility Field Day 13</em> with Mehmet Yavuz.'),
('April 2025', 'Hosted the Oil &amp; Gas IQ webinar <a href="https://oilandgasiq.com/connected-worker/webinars/guide-to-ending-connectivity-woes-at-petrochemical-plants-with-private-5g">Guide to Ending Connectivity Woes at Petrochemical Plants with Private 5G</a>.'),
('January 2025', 'Our white paper on <em>3 GHz non-federal low-power indoor deployment</em> was published as part of the NTIA Multi-Stakeholder Forum band studies.'),
('October 2024', 'Presented <em>&ldquo;3.5 GHz Indoor and Outdoor Deployment&rdquo;</em> at the NTIA Multi-Stakeholder Forum in Washington DC.'),
('February 2024', 'Started as <em>Director of Research and Solutions Innovation</em> at Celona.'),
]
nb = ''.join(f'<div class="news-item"><div class="news-date"><strong>{d}:</strong></div><div>{t}</div></div>' for d, t in N)

pages = [('index.html', 'Vanlin Sathya', home), ('publications.html', 'Publications', pb), ('research.html', 'Research', rb),
         ('teaching.html', 'Teaching', tb), ('experience.html', 'Academic and Work Experience', xb), ('awards.html', 'Fellowships and Awards/Honors', ab),
         ('talks.html', 'Talks and Media', kb), ('service.html', 'Professional Service', sb), ('news.html', 'News', nb)]
for f, t, b in pages:
    open(OUT + '/' + f, 'w').write(page(f, t, b))
open(OUT + '/README.md', 'w').write('''# Vanlin Sathya, Ph.D. — academic website

Static site in the AcademicPages layout (left author sidebar, top menu, separate pages). No build step needed to host it:
push this folder to a GitHub repository and enable GitHub Pages, or open index.html locally.

Pages: index (about), publications (by year), research, teaching, experience, awards, talks (videos, talks, media), service, news.
Shared files: style.css, site.js, assets/ (photo and CV PDF).
''')
print('ok', len(years), 'years;', sum(1 for p in main), 'pubs in year view')
