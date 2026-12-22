"""Build the two static portfolio pages. No external packages or data sources."""
from pathlib import Path
from html import escape
from urllib.parse import urlparse
import json
import hashlib

ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'projects.json').read_text())
STYLE_VERSION=hashlib.sha256((ROOT/'styles.css').read_bytes()).hexdigest()[:12]
GITHUB='https://github.com/Guernot/'
PAGES='https://guernot.github.io/'
LINKEDIN='https://www.linkedin.com/in/guernot-exantus-02285390/'

COPY={
'en':{
'nav':'Projects','about':'Experience','contact':'Contact','lang':'FR','switch':'fr.html',
'eyebrow':'REVENUE OPERATIONS · FP&A · BUSINESS INTELLIGENCE',
'headline':'From business questions to operational intelligence.',
'intro':'I’m Guernot Exantus, a business and technology professional with 10+ years of experience. I combine commercial operations, performance analytics and automation to build practical decision-support tools.',
'location':'Paris, France · French & English',
'cta':'Explore projects','profile':'GitHub profile','intro_projects':'Selected projects',
'projects_desc':'Six independent case studies, from commercial planning to evidence-led automation. Explore the working demos, methods and documented limits.',
'challenge':'Business challenge','delivery':'Built & demonstrated','limits':'Scope & limits',
'view':'Case study details','source':'Repository & methodology','demo':'Open demo',
'proof':'Synthetic demonstration','showcase':'Public showcase · In development','stats':'Demo reference figures',
'about_title':'Business expertise, technical execution.',
'about_copy':'My background includes international Sales Operations and commercial performance management: forecasting, pipeline governance, budget planning, variance analysis, Salesforce administration and cross-functional process improvement.',
'expert_title':'Core expertise','tools_title':'Tools & technologies','degree_title':'Academic background',
'expert':'Revenue Operations · Sales forecasting · Commercial excellence · FP&A reporting · CRM governance',
'tools':'Salesforce · SAP · Power BI · Excel / Power Query · SQL · Python · JavaScript · Git / GitHub',
'learning':'Exploration: AI agents, API/MCP integrations, workflow automation with n8n and Make.',
'degree':'Master’s Degree in Business Development & Project Management',
'contact_title':'Let’s connect.',
'contact_copy':'Open to professional opportunities, consulting assignments and international collaborations.',
'privacy':'Portfolio analytics use fictional, independently generated data. No employer or customer data, production Oblidia source, credentials or live integrations are published in this site. Demo figures are not business outcomes.',
'footer':'Guernot Exantus · Professional portfolio','updated':'December 2026',
'navlabel':'Main navigation','skip':'Skip to content','linkedin':'LinkedIn','external':'External project website'},
'fr':{
'nav':'Projets','about':'Expérience','contact':'Contact','lang':'EN','switch':'index.html',
'eyebrow':'REVENUE OPERATIONS · FP&A · BUSINESS INTELLIGENCE',
'headline':'De la question métier à l’intelligence opérationnelle.',
'intro':'Je suis Guernot Exantus, professionnel du business et de la technologie avec plus de 10 ans d’expérience. Je combine pilotage commercial, analyse de performance et automatisation pour concevoir des outils concrets d’aide à la décision.',
'location':'Paris, France · Français et anglais',
'cta':'Découvrir les projets','profile':'Profil GitHub','intro_projects':'Projets sélectionnés',
'projects_desc':'Six études de cas indépendantes, de la planification commerciale à l’automatisation fondée sur les preuves. Explorez les démonstrations, les méthodes et leurs limites documentées.',
'challenge':'Enjeu métier','delivery':'Solution et démonstration','limits':'Périmètre et limites',
'view':'Détails de l’étude de cas','source':'Dépôt et méthodologie','demo':'Ouvrir la démo',
'proof':'Démonstration fictive','showcase':'Vitrine publique · En développement','stats':'Chiffres de référence de la démo',
'about_title':'Expertise métier, réalisation technique.',
'about_copy':'Mon parcours en Sales Operations et en pilotage de la performance commerciale à l’international couvre le forecasting, la gouvernance du pipeline, la planification budgétaire, l’analyse d’écarts, l’administration Salesforce et l’amélioration des processus transverses.',
'expert_title':'Domaines d’expertise','tools_title':'Outils et technologies','degree_title':'Formation',
'expert':'Revenue Operations · Prévisions commerciales · Excellence commerciale · Reporting FP&A · Gouvernance CRM',
'tools':'Salesforce · SAP · Power BI · Excel / Power Query · SQL · Python · JavaScript · Git / GitHub',
'learning':'Exploration : agents IA, intégrations API/MCP, automatisation de workflows avec n8n et Make.',
'degree':'Master en Business Development et Management de Projet',
'contact_title':'Échangeons.',
'contact_copy':'Ouvert aux opportunités professionnelles, missions de conseil et collaborations internationales.',
'privacy':'Les démonstrations analytiques utilisent des données fictives générées indépendamment. Aucune donnée d’employeur ou de client, aucun code de production d’Oblidia, aucun identifiant ni intégration réelle ne sont publiés sur ce site. Les chiffres des démos ne sont pas des résultats d’entreprise.',
'footer':'Guernot Exantus · Portfolio professionnel','updated':'Décembre 2026',
'navlabel':'Navigation principale','skip':'Aller au contenu','linkedin':'LinkedIn','external':'Site externe du projet'}
}

def e(x): return escape(str(x),quote=True)
def link(url,label,classes=''):
    if not (url.startswith(('https://','mailto:','#')) or url in ('index.html','fr.html')):
        raise ValueError(url)
    return f'<a class="{e(classes)}" href="{e(url)}">{e(label)}</a>'
def card(p,lang,c):
    d=p[lang]
    links=[link(x['url'],x[lang],'button primary small' if i==0 else 'button small') for i,x in enumerate(p['links'])]
    links.append(link(GITHUB+p['repo'],c['source'],'text-link'))
    metrics=''.join(f'<div class="metric"><strong>{e(m[0])}</strong><span>{e(m[1])}</span></div>' for m in d['metrics'])
    fields=''.join(f'<div><h4>{e(c[k])}</h4><p>{e(d[k])}</p></div>' for k in ['challenge','delivery','limits'])
    flow=''.join(f'<span>{e(x)}</span>' for x in d.get('flow',[]))
    return f'''<article class="project {e(p['theme'])}" id="case-{e(p['id'])}">
    <div class="project-top"><div class="domain">{e(d['domain'])}</div><span class="scope">{e(c['showcase'] if p['id']=='oblidia' else c['proof'])}</span></div>
    <h3>{e(d['title'])}</h3><p class="summary">{e(d['summary'])}</p>
    <div class="evidence" aria-label="{e(c['stats'] if p['id']!='oblidia' else d['domain'])}">{metrics if metrics else '<div class="process">'+flow+'</div>'}</div>
    <div class="stack">{e(d['stack'])}</div>
    <details><summary>{e(c['view'])}</summary><div class="case-details">{fields}</div></details>
    <div class="project-links">{''.join(links)}</div></article>'''
def render(lang):
    c=COPY[lang]
    cards=''.join(card(p,lang,c) for p in DATA)
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Guernot Exantus | {e(c['footer'].split(' · ')[1])}</title>
<meta name="description" content="{e(c['intro'])}"><meta name="color-scheme" content="light">
<link rel="alternate" hreflang="en" href="{PAGES}"><link rel="alternate" hreflang="fr" href="{PAGES}fr.html">
<link rel="stylesheet" href="styles.css?v={STYLE_VERSION}"></head>
<body><a class="skip" href="#main">{e(c['skip'])}</a><header class="header"><nav class="shell nav" aria-label="{e(c['navlabel'])}">
<a class="brand" href="#main"><span class="monogram" aria-hidden="true">GE</span><span>Guernot Exantus</span></a>
<div class="navlinks">{link('#projects',c['nav'])}{link('#about',c['about'])}{link('#contact',c['contact'])}{link(c['switch'],c['lang'],'language')}</div></nav></header>
<main id="main">
<section class="shell hero"><div class="hero-text"><p class="eyebrow">{e(c['eyebrow'])}</p><h1>{e(c['headline'])}</h1><p class="intro">{e(c['intro'])}</p><p class="location">{e(c['location'])}</p>
<div class="hero-buttons">{link('#projects',c['cta'],'button primary')}{link(GITHUB.rstrip('/'),c['profile'],'button')}{link(LINKEDIN,c['linkedin'],'text-link')}</div></div>
<div class="hero-panel"><div class="diagram-title">{e('How I work' if lang=='en' else 'Ma démarche')}</div><div class="pipeline">{''.join(f'<div><span>{e(n)}</span><strong>{e(t)}</strong><p>{e(s)}</p></div>' for n,t,s in ([('01','Business problem','Define the decision and the KPI'),('02','Data & controls','Model, validate and reconcile'),('03','Decision support','Deliver dashboards, evidence and workflows')] if lang=='en' else [('01','Enjeu métier','Définir la décision et les KPI'),('02','Données et contrôles','Modéliser, valider et réconcilier'),('03','Aide à la décision','Livrer tableaux de bord, preuves et workflows')]))}</div></div></section>
<section class="shell projects" id="projects"><div class="section-head"><h2>{e(c['intro_projects'])}</h2><p>{e(c['projects_desc'])}</p></div><div class="project-grid">{cards}</div><p class="privacy">{e(c['privacy'])}</p></section>
<section class="about" id="about"><div class="shell about-grid"><div><p class="eyebrow">{e(c['about'])}</p><h2>{e(c['about_title'])}</h2><p>{e(c['about_copy'])}</p></div><div class="about-list"><div><h3>{e(c['expert_title'])}</h3><p>{e(c['expert'])}</p></div><div><h3>{e(c['tools_title'])}</h3><p>{e(c['tools'])}</p><p class="muted">{e(c['learning'])}</p></div><div><h3>{e(c['degree_title'])}</h3><p>{e(c['degree'])}</p></div></div></div></section>
<section class="shell contact" id="contact"><div><h2>{e(c['contact_title'])}</h2><p>{e(c['contact_copy'])}</p></div><div class="hero-buttons">{link(LINKEDIN,c['linkedin'],'button primary')}{link(GITHUB.rstrip('/'),c['profile'],'button')}</div></section>
</main><footer class="shell footer"><span>{e(c['footer'])}</span><span>{e(c['updated'])}</span></footer>
</body></html>'''
if __name__=='__main__':
    for lang,name in [('en','index.html'),('fr','fr.html')]:
        (ROOT/name).write_text(render(lang),encoding='utf-8')
