import re, json, html, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pathlib import Path
from growth_content import PACKAGES, PKG_FAQ
SITE=Path(__file__).resolve().parent.parent / 'site'; O='https://www.jpandcotech.com'
base=(SITE/'approach/index.html').read_text()
head=re.search(r'<head>(.*?)</head>',base,re.S).group(1)
ORG={"@id":O+"/#organization"}; FOUNDER={"@id":O+"/#founder"}
def crumbs(*items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":O+u} for i,(n,u) in enumerate(items)]}
def seed(path, url, title, desc, graph, ogtype="website"):
    h=head
    old_t=re.search(r'<title>(.*?)</title>',h).group(1); old_d=re.search(r'<meta name="description" content="(.*?)"',h).group(1)
    T=html.escape(title, quote=True); D=html.escape(desc, quote=True)
    h=h.replace(old_t,T).replace(old_d,D)
    h=h.replace('https://www.jpandcotech.com/approach/',O+url)
    h=h.replace('<meta property="og:type" content="website" />',f'<meta property="og:type" content="{ogtype}" />')
    ld={"@context":"https://schema.org","@graph":graph}
    h=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',h,flags=re.S)
    p=SITE/path; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text('<!doctype html>\n<html lang="en">\n  <head>'+h+'</head>\n  <body></body>\n</html>\n')
    print('seeded',path,len(title),len(desc))
def webpage(url,title,desc,typ="WebPage"):
    return {"@type":typ,"@id":O+url+"#webpage","name":title,"description":desc,"inLanguage":"en-IN","isPartOf":{"@id":O+"/#website"},"about":ORG,"url":O+url}

t="Fixed-Scope AI, UX & Software Packages | JP & Co. Technologies"
d="Six fixed-scope packages with set timelines: AI workflow pilot, AI knowledge assistant, AI feature sprint, UX audit, discovery sprint and MVP build."
offers=[{"@type":"Offer","name":k["name"],"url":O+"/packages/#"+k["slug"],"itemOffered":{"@type":"Service","name":k["name"],"description":k["line"]+" "+k["for"],"provider":ORG,"areaServed":["US","CA","GB","EU","AE","SA","IN"],"serviceType":k["name"]}} for k in PACKAGES]
seed('packages/index.html','/packages/',t,d,[webpage('/packages/',t,d),crumbs(("Home","/"),("Packages","/packages/")),
  {"@type":"OfferCatalog","@id":O+"/packages/#catalog","name":"JP & Co. Technologies packages","provider":ORG,"itemListElement":offers},
  {"@type":"FAQPage","@id":O+"/packages/#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in PKG_FAQ]}])
t="Guides on AI Automation, Product Design & Outsourcing | JP & Co."
d="Plain guides for buyers: what AI workflow automation costs, and how to outsource MVP development to India without losing control of scope or code."
seed('guides/index.html','/guides/',t,d,[webpage('/guides/',t,d,"CollectionPage"),crumbs(("Home","/"),("Guides","/guides/"))])
G=[("ai-automation-cost","AI Workflow Automation Cost in 2026: What Small Businesses Pay","Build costs, running costs and what moves the price of AI workflow automation for small businesses in 2026, with sourced ranges and vendor questions.","How much does AI workflow automation cost in 2026?"),
   ("outsource-mvp-india","Outsourcing MVP Development to India: A Buyer's Checklist (2026)","Rates, contract terms, time zones and warning signs for founders in the US, UK, Europe and the Gulf building an MVP with a team in India.","Outsourcing MVP development to India: a buyer's checklist")]
for s,t,d,h1 in G:
    url=f'/guides/{s}/'
    seed(f'guides/{s}/index.html',url,t+" | JP & Co.",d,[webpage(url,t,d),crumbs(("Home","/"),("Guides","/guides/"),(h1,url)),
      {"@type":"Article","@id":O+url+"#article","headline":h1,"description":d,"author":FOUNDER,"publisher":ORG,"datePublished":"2026-12-03","dateModified":"2026-12-03","inLanguage":"en-IN","mainEntityOfPage":{"@id":O+url+"#webpage"},"image":O+"/og-image-1200x630.jpg"}],"article")
