"""Builds index.html and blog/index.html. Run from any folder: python build/build.py

Add resume.pdf next to index.html and build again: the resume viewer switches on by itself."""
import re,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(HERE)); sys.path.insert(0,HERE)
N=dict(typescript='TypeScript',python='Python',go='Go',java='Java',kotlin='Kotlin',c='C',cpp='C++',react='React',nextjs='Next.js',nodejs='Node.js',tailwind='Tailwind CSS',spring='Spring Boot',fastapi='FastAPI',pytorch='PyTorch',cuda='CUDA',postgresql='PostgreSQL',redis='Redis',docker='Docker',kubernetes='Kubernetes',aws='AWS',terraform='Terraform',linux='Linux',javascript='JavaScript',rust='Rust',lua='Lua',solidity='Solidity',assembly='Assembly',express='Express',firebase='Firebase',vite='Vite',sklearn='scikit-learn',opencv='OpenCV',kafka='Kafka',prometheus='Prometheus',grafana='Grafana',actions='GitHub Actions',langchain='LangChain',langgraph='LangGraph',huggingface='Hugging Face',onnx='ONNX',helm='Helm',yolo='YOLO',streamlit='Streamlit')
# group, projects that show it, tools
STACK=[('Full stack','Assay, CampusSign, Rink9','typescript java react nextjs nodejs spring'),
('AI','Assay, NanoServe, Quatarly','python pytorch langgraph langchain huggingface fastapi'),
('Systems and data','Tatkal, Seki, ccml','go cpp cuda postgresql redis kafka'),
('Infrastructure','Seki, Assay, CampusSign','aws docker kubernetes terraform actions prometheus')]
SITE='https://siddhesh-dev30.vercel.app'
RESUME=os.path.exists('resume.pdf')
G='https://github.com/Siddhesh-source/'
img=lambda f,a,w=1280,h=800:f'<img src="images/{f}.webp" width="{w}" height="{h}" alt="{a}" loading="lazy">'
def chart(title,rows,note):
    m=max(v for _,v,_ in rows)
    return f'<figure class="chart"><figcaption>{title}</figcaption>'+''.join(f'<div class="bar{" best" if i==len(rows)-1 else ""}"><span>{l}</span><b>{t}</b><i style="width:{v/m*100:.1f}%"></i></div>' for i,(l,v,t) in enumerate(rows))+f'<small>{note}</small></figure>'
phones='<div class="phones">'+''.join(img(f'whispr-{a}',t,560,1214) for a,t in(('home','Whispr chat list'),('chat','A Whispr conversation'),('call','An incoming encrypted call')))+'</div>'
def steps(title,xs): return f'<figure class="chart flow"><figcaption>{title}</figcaption><ol>'+''.join(f'<li>{x}</li>' for x in xs)+'</ol></figure>'
code=lambda title,x:f'<figure class="chart code"><figcaption>{title}</figcaption><pre>{x}</pre></figure>'
from projects import projects
P=projects(img,chart,steps,phones,code); F=P[:4]
ext=' target="_blank" rel="noopener"'
tech=lambda t:'<ul class="tech">'+''.join(f'<li><img src="icons/{x}.svg" width="20" height="20" alt="">{N[x]}</li>' for x in t.split())+'</ul>'
stats=lambda p:'<dl class="stats">'+''.join(f"<div><dt>{l}</dt><dd>{v}</dd></div>" for v,l in p['st'])+'</dl>'
def links(p,more):
    a=[f'<button class="btn solid" type="button" data-open="{p["id"]}">View details</button>'] if more else []
    a+=[f'<a class="btn{"" if a else " solid"}" href="{u}"{ext}>{l}</a>' for l,u in p['l'] if more or not u.endswith('.mp4')]
    a.append(f'<a class="btn{"" if a else " solid"}" href="{G}{p["r"]}"{ext}>{"GitHub" if more else "View on GitHub"}</a>')
    return '<div class="links">'+''.join(a)+'</div>'
slides=''.join(f'''
      <article class="slide card" id="p-{i}" aria-label="{p['n']}">
        <div class="media">{p['v']}</div>
        <div class="info">
          <div><h3>{p['n']}</h3><p class="kind">{p['k']}</p></div>
          <p>{p['d']}</p>
          {stats(p)}
          {links(p,True)}
        </div>
      </article>''' for i,p in enumerate(F))
cells=''.join(f'''
      <li data-tags="{p['g']}" style="view-transition-name:c-{p['id']}"><a class="cell" href="{G}{p['r']}" data-open="{p['id']}">
        <div class="shot">{p['v']}</div>
        <div class="cap"><h3>{p['n']}</h3><span class="btn">View details</span></div>
        <p>{p['s']}</p></a></li>''' for p in P[4:])
tags=[('all','All'),('full','Full stack'),('ai','AI'),('systems','Systems')]
filters=''.join(f'<button type="button" data-filter="{t}" aria-pressed="{"true" if t=="all" else "false"}">{l} <span>{sum(t=="all" or t in p["g"].split() for p in P[4:])}</span></button>' for t,l in tags)
VIDEO='<video controls muted playsinline preload="none" poster="images/assay-overview.webp" aria-label="An 89 second demo of Assay, without sound"><source src="media/assay-demo.mp4" type="video/mp4"></video>'
big=lambda p:VIDEO if p['id']=='assay' else p['v'].replace(' loading="lazy"','')
part=lambda title,x:f'<div><h3>{title}</h3><p>{x}</p></div>' if x else ''
details=''.join(f'''
<template id="d-{p['id']}">
  <div class="shot">{big(p)}</div>
  <div class="body"><div><h2 id="panel-title" tabindex="-1">{p['n']}</h2><p class="kind">{p['k']}</p></div>
    {links(p,False)}
    {stats(p)}
    <div><h3>The problem</h3><p>{p['p']}</p></div>
    <div><h3>How it works</h3><ul class="points">{"".join(f"<li>{x}</li>" for x in p['h'])}</ul></div>
    {part('The hardest problem',p.get('hard'))}{part("What I'd change next",p.get('next'))}
    <div><h3>Built with</h3>{tech(p['t'])}</div>{f'<p class="measured">How it was measured: {p["m"]}</p>' if p.get('m') else ''}</div>
</template>''' for p in P)
stack=''.join(f'<div class="stackrow"><div><h3>{a}</h3><p>{w}</p></div><ul>'+''.join(f'<li><img src="icons/{x}.svg" width="36" height="36" alt="" loading="lazy">{N[x]}</li>' for x in t.split())+'</ul></div>' for a,w,t in STACK)
I=dict(mail='<path d="M3 6h18v12H3z"/><path d="m3 7 9 6 9-6"/>',link='<path d="M4 9v11M4 4v.5M9 20V9m0 5a4 4 0 0 1 8 0v6"/>',git='<path d="M8 6 3 12l5 6M16 6l5 6-5 6"/>',x='<path d="m4 4 16 16M20 4 4 20"/>',sun='<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4 19 5"/>',prev='<path d="m15 5-7 7 7 7"/>',next='<path d="m9 5 7 7-7 7"/>',close='<path d="m5 5 14 14M19 5 5 19"/>')
svg=lambda k:f'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'
C=[('git','GitHub','Siddhesh-source','https://github.com/Siddhesh-source'),('link','LinkedIn','siddhesh-chaudhari3011','https://www.linkedin.com/in/siddhesh-chaudhari3011'),('x','X','@csiddhesh3011','https://x.com/csiddhesh3011')]
contacts=''.join(f'<li><a class="btn" href="{u}"{ext}>{svg(k)}{a}</a></li>' for k,a,v,u in C)
ROLES='full stack, AI, systems and infrastructure'
viewer='<iframe title="Resume of Siddhesh Chaudhari" data-src="resume.pdf"></iframe>' if RESUME else '<div class="empty"><h3>The latest version is being finished</h3><p>Email me and I will send it to you as soon as it is ready.</p><a class="btn solid" href="mailto:csiddhesh3011@gmail.com?subject=Resume%20request">Ask for my résumé</a></div>'
pdf='<a class="btn" href="resume.pdf" target="_blank" rel="noopener">Open PDF</a><a class="btn" href="resume.pdf" download="Siddhesh-Chaudhari-Resume.pdf">Download</a>' if RESUME else ''
icon='<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%230c0d0f%22/%3E%3Ctext x=%2216%22 y=%2221.5%22 font-family=%22Arial%22 font-weight=%22700%22 font-size=%2215%22 fill=%22%23fff%22 text-anchor=%22middle%22%3ESC%3C/text%3E%3C/svg%3E">'
# place, role, dates, results
JOBS=[('InnovateMore','Software Engineering Intern','June 2026 to present','Sped up core workflows in the Rink9 web and mobile apps, cutting task time by <b>30%</b>. Stricter data validation and over 40 test cases reduced production bugs by <b>25%</b>.'),
('ADP and Co','Software Engineering Intern','January 2026 to present','Automated income tax filing from start to finish, taking each return from about <b>20 minutes to under 2</b>. Defined over 15 REST API endpoints, cutting integration rework by <b>40%</b>.'),
('CodeChef VIT Pune','Founder and Technical Lead','','Founded and lead the institute\'s competitive programming chapter. Solved <b>500+</b> problems, and reached the <b>top 10</b> of 300+ at the TechSprint Hackathon.')]
jobs=''.join(f'<li><div><h3>{c}</h3><p>{t}</p></div><p>{x}</p><p class="when">{d}</p></li>' for c,t,d,x in JOBS)
html=f'''<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Siddhesh Chaudhari | Full stack and AI engineer</title>
<meta name="description" content="Full stack engineer building AI products and the high-performance systems that run them.">
<meta property="og:type" content="website">
<meta property="og:title" content="Siddhesh Chaudhari | Full stack and AI engineer">
<meta property="og:description" content="Full stack engineer building AI products and the high-performance systems that run them.">
<meta property="og:url" content="{SITE}/">
<meta property="og:image" content="{SITE}/images/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}/">
{icon}
<meta name="color-scheme" content="dark light">
<script>try{{document.documentElement.dataset.theme=localStorage.theme||"dark"}}catch(e){{}}</script>
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="nav"><div class="wrap">
  <nav aria-label="Main"><a href="#projects">Projects</a><a href="#experience">Experience</a><a href="blog/index.html">Blog</a><a href="#contact">Contact</a></nav>
  <div class="links"><a class="btn mailme" href="mailto:csiddhesh3011@gmail.com">Email me</a><button class="btn solid" type="button" data-resume>Résumé</button><button class="icon" id="theme" type="button" aria-label="Switch between dark and light">{svg("sun")}</button></div>
</div></header>
<main>
<section class="hero wrap">
  <div class="hero-text">
    <h1>Siddhesh Chaudhari</h1>
    <p class="role">Full stack engineer building AI products and the high-performance systems that run them.</p>
    <p>I design, build and ship complete systems: the app people use, the servers behind it, the AI models and the GPU code that makes them fast.</p>
    <p class="open">Open to {ROLES} roles, and happy to explore others.</p>
    <div class="links"><button class="btn solid" type="button" data-resume>View résumé</button><a class="btn" href="#projects">View projects</a></div>
  </div>
  <img src="images/hero.webp" width="735" height="414" alt="Illustration of a developer in headphones coding at two monitors beside a bright window" fetchpriority="high">
</section>

<section class="wrap" id="projects">
  <div class="showcase">
    <div class="head"><h2>Featured projects</h2><a class="btn" href="#all">More projects</a></div>
    <div class="deck" id="deck">{slides}
    </div>
  </div>
  <div class="all" id="all">
    <div class="head"><h2>More projects</h2><div class="filters" id="filters" role="group" aria-label="Filter projects by field">{filters}</div></div>
    <p class="sr" role="status" id="shown"></p>
    <ul class="cells" id="cells">{cells}
    </ul>
    <div class="rest"><button class="btn" type="button" id="more" hidden></button><a href="https://github.com/Siddhesh-source?tab=repositories"{ext}>All repositories on GitHub</a></div>
  </div>
</section>

<section class="wrap" id="experience">
  <div class="head"><h2>Experience</h2></div>
  <ul class="jobs">{jobs}</ul>
  <div class="pair">
    <div class="card slim"><div><h3>Résumé</h3><p>My work, projects and skills on one page.</p></div><button class="btn solid" type="button" data-resume>View résumé</button></div>
    <div class="card slim"><div><h3>Blog</h3><p>The hard parts of my projects, explained.</p></div><a class="btn" href="blog/index.html">Visit blog</a></div>
  </div>
</section>

<section class="wrap" id="stack">
  <div class="head"><h2>What I work with most</h2></div>
  <div class="stack">{stack}</div>
</section>

<section class="wrap" id="contact">
  <div class="contact">
    <div><h2>Get in touch</h2>
      <p>Open to {ROLES} roles, and to a good conversation about anything else. Based in Pune, India.</p></div>
    <div><div class="mail">{svg("mail")}<a href="mailto:csiddhesh3011@gmail.com">csiddhesh3011@gmail.com</a><button class="btn" type="button" id="copy">Copy</button></div>
      <p class="sr" role="status" id="said"></p>
      <ul class="links">{contacts}</ul></div>
  </div>
</section>
</main>
<footer class="wrap">Siddhesh Chaudhari, 2026</footer>
<dialog class="panel" id="panel" aria-labelledby="panel-title">
  <div class="bar-top"><span id="place"></span><button class="icon" type="button" id="prev" aria-label="Previous project">{svg("prev")}</button><button class="icon" type="button" id="next" aria-label="Next project">{svg("next")}</button><button class="icon" type="button" id="close" aria-label="Close">{svg("close")}</button></div>
  <div id="panel-body"></div>
</dialog>
<dialog class="viewer" id="resume" aria-labelledby="resume-title">
  <div class="bar-top"><h2 id="resume-title">Résumé</h2>{pdf}<button class="icon" type="button" data-close aria-label="Close">{svg("close")}</button></div>
  {viewer}
</dialog>{details}
<script src="script.js"></script>
</body>
</html>'''
open('index.html','w',encoding='utf-8',newline='\n').write(html)
blog=f'''<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Blog | Siddhesh Chaudhari</title>
<meta name="description" content="Siddhesh Chaudhari on the hard parts of building software: what broke, what fixed it and what was learned.">
{icon}
<meta name="color-scheme" content="dark light">
<script>try{{document.documentElement.dataset.theme=localStorage.theme||"dark"}}catch(e){{}}</script>
<link rel="stylesheet" href="../styles.css">
</head>
<body>
<header class="nav"><div class="wrap"><nav aria-label="Main"><a href="../index.html">Siddhesh Chaudhari</a><a href="../blog/index.html" aria-current="page">Blog</a></nav></div></header>
<main class="wrap soon">
  <h1>Coming soon</h1>
  <p>I'm writing about the hard parts of my projects: what broke, what fixed it and what I learned.</p>
  <a class="btn solid" href="../index.html">Back to portfolio</a>
</main>
<footer class="wrap">Siddhesh Chaudhari, 2026</footer>
</body>
</html>'''
open('blog/index.html','w',encoding='utf-8',newline='\n').write(blog)
miss=[x for x in re.findall(r'src="([^"]+)"',html) if not os.path.exists(x)]
print('missing files:',miss or 'none','| resume.pdf:','found' if RESUME else 'not added yet')
