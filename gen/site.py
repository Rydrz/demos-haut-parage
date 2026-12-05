# Dossier d'hebergement des quatre demos V2 : /home/claude/demos/site
# - copie b1..b4 dans un sous-dossier par demo, sans toucher aux sources ni aux artefacts
# - ajoute noindex, icone, titre public, lien de retour vers Haut Parage et vers les autres demos
# - ecrit la page d'entree, la page 404, le fichier de domaine, les licences des polices
# Usage : python3 gen/site.py demos   puis (apres les captures)   python3 gen/site.py index
import os, re, shutil, sys, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from avis import AVIS
from audit import AUDIT, MENTIONS
from telephone import TEL
import typo
ROOT=os.environ.get('DEMOS_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT=ROOT+'/site'
HP='https://www.hautparage.fr/'
DOMAIN='demos.hautparage.fr'
DEMOS=[
 dict(src='b1',slug='la-sarmoise',name='La Sarmoise',trade='Maison d’hôtes',
      title='La Sarmoise — démonstration maison d’hôtes, par Haut Parage',
      goal='des réservations en direct, sans commission de plateforme.',
      alt='Premier écran du site de démonstration La Sarmoise : une maison de pierre au matin, avec la barre de réservation.'),
 dict(src='b2',slug='maison-brevault',name='Maison Brévault',trade='Boutique en ligne',
      title='Maison Brévault — démonstration boutique en ligne, par Haut Parage',
      goal='vendre des pots en ligne dès le premier écran, et faire revenir le client à chaque saison.',
      alt='Premier écran du site de démonstration Maison Brévault : un pot de confiture de fraise photographié au bord d’un champ de fraisiers, avec son prix, le bouton d’achat et deux labels.'),
 dict(src='b3',slug='cap-clair',name='Cap Clair',trade='Coach',
      title='Cap Clair — démonstration coach, par Haut Parage',
      goal='obtenir des prises de rendez-vous pour un premier échange, de la part de personnes qui hésitent encore.',
      alt='Premier écran du site de démonstration Cap Clair : une question posée au visiteur, sur un paysage de brume.'),
 dict(src='b4',slug='atelier-ormeval',name='Atelier Ormeval',trade='Menuiserie',
      title='Atelier Ormeval — démonstration menuiserie, par Haut Parage',
      goal='recevoir des demandes de devis déjà cadrées, de la part de gens qui savent ce qu’ils veulent faire fabriquer.',
      alt='Premier écran du site de démonstration Atelier Ormeval : trois grands mots qui servent de menu sur un fond de plan bleu, et une photo d’escalier.'),
]
FONTS={'archivo':'Archivo','besley':'Besley','bricolage-grotesque':'Bricolage Grotesque','hanken-grotesk':'Hanken Grotesk',
       'instrument-sans':'Instrument Sans','newsreader':'Newsreader','public-sans':'Public Sans','gloock':'Gloock'}
BLASON=open(os.path.join(ROOT,'gen','blason-haut-parage.svg'),encoding='utf-8').read()

# ---- correctifs du 03/12/2026 : zones tactiles (44 px) et largeur de 320 px ----
FIXC='\n/* zones tactiles et petits ecrans */\n.hpb{display:inline-block;padding-block:13px;margin-block:-13px}\n'
FIX={
 'la-sarmoise':'.links button,.links a{padding-block:11px;margin-block:-11px}\n#line button{padding-inline:14px;margin-inline:-14px}\n.hint{padding-block:10px;margin-bottom:-4px;margin-top:16px}\n.mark{padding-block:1px}\n@media (max-width:340px){.head{padding-inline:14px}.links{gap:10px}.mark{font-size:24px}}\n',
 'maison-brevault':'.row .st.no{padding-block:12px;margin-block:-12px}\n.turn::after{content:"";position:absolute;inset:-6px}\n.cart{min-height:44px}\n.brand{display:inline-block;padding-block:4px;margin-block:-4px}\n',
 'cap-clair':'.logo{padding-block:11px;margin-block:-11px}\n.pill{min-height:44px}\n.acts a:not([class]){display:inline-block;padding-block:8px;margin-block:-8px}\n',
 'atelier-ormeval':'.tel{padding-block:9px;margin-block:-9px}\n.acts a:not([class]){display:inline-block;padding-block:9px;margin-block:-9px}\n@media (max-width:900px){.hero{grid-template-columns:minmax(0,1fr)}}\n@media (max-width:370px){.door{font-size:11.5vw}}\n',
}
FIXI='\n/* zones tactiles */\n.site{display:inline-block;padding-block:11px;margin-block:-11px}\n.brand{padding-block:6px;margin-block:-6px}\n'

ORMAP='<figure class="map"><svg viewBox="0 0 320 300" role="img" aria-label="Carte dessinée : un cercle de 60 km autour de l’atelier, à Rennes, qui passe par Vitré, Fougères, Dinan, Ploërmel, Redon et Châteaubriant."><rect width="320" height="300" fill="#EEF0E8"/><path d="M0 0h70l-22 46 18 40-30 30-36-8z" fill="#DCE8D2"/><path d="M250 190l44-16 26 22v60l-52 6-26-34z" fill="#DCE8D2"/><path d="M96 20l40-10 18 26-30 22-30-12z" fill="#DCE8D2"/><path d="M320 138c-34 6-58 10-86 14-30 4-50-8-74-2-26 6-38 30-50 56-10 22-16 38-22 52" fill="none" stroke="#A9CBE8" stroke-width="5" stroke-linecap="round"/><g fill="none" stroke="#C9CCC4" stroke-width="7" stroke-linecap="round"><path d="M160 150L320 158"/><path d="M160 150L168 0"/><path d="M160 150L176 300"/><path d="M160 150L0 118"/><path d="M160 150L0 232"/><path d="M160 150L290 0"/></g><g fill="none" stroke="#fff" stroke-width="4.4" stroke-linecap="round"><path d="M160 150L320 158"/><path d="M160 150L168 0"/><path d="M160 150L176 300"/><path d="M160 150L0 118"/><path d="M160 150L0 232"/><path d="M160 150L290 0"/></g><circle cx="160" cy="150" r="17" fill="none" stroke="#fff" stroke-width="4"/><path d="M146 141l12-9 16 3 8 12-6 14-16 5-13-8z" fill="#D5D3CC"/><g fill="#6F6E69"><circle cx="232" cy="155" r="3"/><circle cx="231" cy="91" r="3"/><circle cx="156" cy="78" r="2.4"/><circle cx="86" cy="86" r="3"/><circle cx="50" cy="170" r="3"/><circle cx="96" cy="250" r="3"/><circle cx="204" cy="250" r="3"/><circle cx="188" cy="186" r="2.4"/></g><g font-size="10.5" font-weight="600" fill="#3A3935"><text x="238" y="169">Vitré</text><text x="238" y="84">Fougères</text><text x="162" y="74">Combourg</text><text x="48" y="76">Dinan</text><text x="24" y="192">Ploërmel</text><text x="68" y="266">Redon</text><text x="211" y="246">Châteaubriant</text><text x="194" y="198">Janzé</text></g><circle cx="160" cy="150" r="120" fill="rgba(216,52,42,.07)" stroke="#1B1A17" stroke-width="2" stroke-dasharray="6 5"/><path d="M160 150l-9-22a9.5 9.5 0 1118 0z" fill="#D8342A" stroke="#fff" stroke-width="1.6"/><circle cx="160" cy="124.500" r="3.4" fill="#fff"/><text x="160" y="168" text-anchor="middle" font-size="13" font-weight="800" fill="#1B1A17" stroke="#EEF0E8" stroke-width="3" paint-order="stroke">Rennes</text><path d="M160 284h120" stroke="#1B1A17" stroke-width="2"/><path d="M160 279v10M280 279v10" stroke="#1B1A17" stroke-width="2"/><text x="220" y="278" text-anchor="middle" font-size="10" font-weight="700" fill="#1B1A17">60 km</text></svg><figcaption><b>60 km autour de l’atelier.</b> Carte dessinée pour la démonstration.</figcaption></figure>'

def once(h,old,new):
    assert h.count(old)==1,(h.count(old),old[:70]); return h.replace(old,new)

def ormeval(h):
    h=once(h,'<div class="zone"><span>60 km autour<br>de l’atelier</span></div>',ORMAP)
    h=once(h,'<h2>Un devis en trois questions.</h2>','<h2>Votre devis commence par trois questions.</h2>')
    h=once(h,'<p class="intro">Réponse en deux jours ouvrés, par la personne qui fabriquera.</p>','<p class="intro">Nous vous rappelons sous deux jours ouvrés pour convenir de la prise de cotes, gratuite. Le devis suit, chiffré sur vos mesures, avec son plan 3D.</p>')
    h=once(h,'<div class="row"><label class="f">Votre nom<input type="text" id="nm" autocomplete="name"></label>','<label class="f more">Votre projet en quelques mots <span>(facultatif)</span><textarea id="pj" rows="3" placeholder="Dimensions approximatives, essence de bois, contraintes du lieu…"></textarea></label><label class="f more">Photos du lieu ou plan <span>(facultatif)</span><input type="file" id="ph" accept="image/*,.pdf" multiple></label><div class="row"><label class="f">Votre nom<input type="text" id="nm" autocomplete="name"></label>')
    h=once(h,'Recevoir mon devis <span class="jj">en deux jours</span>','Être rappelé <span class="jj">sous deux jours</span>')
    h=once(h,'Devis <span class="jj">en deux jours</span>','Devis : rappel <span class="jj">sous deux jours</span>')
    h=once(h,'partirait à l’atelier. Ici, rien n’est envoyé.','partirait à l’atelier, qui vous rappellerait pour la prise de cotes. Ici, rien n’est envoyé.')
    h=once(h,'<p class="lead">Dessiné à vos cotes, fabriqué à l’atelier, posé chez vous. Vous voyez le plan coté avant qu’on coupe une planche.</p>','<p class="lead">Trois exemples : chaque ouvrage est unique, dessiné à vos cotes et à votre goût, fabriqué à l’atelier, posé chez vous. Vous voyez le plan coté avant qu’on coupe une planche.</p>')
    h=once(h,'<legend><i>1</i>Quel projet ?</legend>','<legend><i>1</i>Quel projet ?</legend><p class="surm">Ce sont des exemples : chaque ouvrage se dessine pour votre lieu, votre bois, votre budget.</p>')
    h=once(h,'<span>Autre chose</span>','<span>Autre ouvrage sur mesure</span>')
    h=once(h,'<ul class="doors" id="doors">','<p class="exs">Trois exemples d’ouvrages. Le vôtre se dessine pour vous.</p><ul class="doors" id="doors">')
    return h

def demos():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    for d in DEMOS:
        dst=OUT+'/'+d['slug']; shutil.copytree(ROOT+'/'+d['src'],dst)
        p=dst+'/index.html'; h=open(p,encoding='utf-8').read()
        assert 'robots' not in h
        h=once(h,'<meta name="viewport" content="width=device-width, initial-scale=1">',
               '<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n<link rel="icon" href="../favicon.svg" type="image/svg+xml">')
        n=len(re.findall(r'<title>.*?</title>',h,flags=re.S)); assert n==1,n
        h=re.sub(r'<title>.*?</title>',lambda m:'<title>'+d['title']+'</title>',h,count=1,flags=re.S)
        h=once(h,'Conçu par Haut Parage.','Conçu par <a href="%s">Haut Parage</a>.'%HP)
        h=once(h,'Rien n’est repris d’un client à l’autre.</p>',
               'Rien n’est repris d’un client à l’autre.</p><p class="hpn hpa"><a href="../">Voir les trois autres démonstrations</a><a href="%s">Aller sur hautparage.fr</a></p>'%HP)
        css='\n/* ---- version hebergee : liens de retour ---- */\n.demo a{color:inherit;text-decoration:underline;text-underline-offset:3px}\n.hp .hpa{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:14px}\n.hp .hpa a{color:#17130f;font-weight:600;text-underline-offset:3px}\n'
        css+=FIXC+FIX[d['slug']]
        if d['slug']=='atelier-ormeval': h=ormeval(h); css+='.map{margin:22px 0 0}\n.map svg{display:block;width:100%;height:auto;border:2px solid var(--ink);font-family:inherit}\n.map figcaption{font-size:15px;margin-top:8px}\n.f.more{display:block;margin:0 0 18px}\n.f.more textarea,.f.more input{display:block;margin-top:6px}\n.f.more span{font-weight:400}\n.surm{margin:-4px 0 12px;font-size:16px}\n.exs{margin:0 0 10px;font-size:16px;font-weight:600}\n.f textarea{font:inherit;font-weight:400;border:2px solid var(--ink);background:#fff;padding:12px 14px;color:inherit;border-radius:0;resize:vertical}\n.f input[type=file]{padding:9px 10px;font-size:15px;min-height:48px;width:100%;min-width:0;box-sizing:border-box}\n.f textarea{width:100%;box-sizing:border-box}\n'
        for a,b in AVIS[d['slug']][0]: h=once(h,a,b)
        css+=AVIS[d['slug']][1]
        for a,b in AUDIT[d['slug']][0]:
            if h.count(a)!=1:
                mm=re.findall(re.escape(a).replace('\\ ','[ \u00a0\u202f]'),h); assert len(mm)==1,(len(mm),a[:70]); a=mm[0]
            h=once(h,a,b)
        css+=AUDIT[d['slug']][1]
        for a,b in TEL.get(d['slug'],([],''))[0]: h=once(h,a,b)
        css+=TEL.get(d['slug'],([],''))[1]
        i=h.index('</style>'); h=h[:i]+css+h[i:]
        h=typo.html(h)
        open(p,'w',encoding='utf-8').write(h)
        print('ok',d['slug'],len(h))
    os.makedirs(OUT+'/mentions',exist_ok=True); open(OUT+'/mentions/index.html','w',encoding='utf-8').write(typo.html(MENTIONS))
    open(OUT+'/favicon.svg','w',encoding='utf-8').write(BLASON)
    open(OUT+'/CNAME','w').write(DOMAIN+'\n')
    open(OUT+'/.nojekyll','w').write('')
    os.makedirs(OUT+'/fonts'); os.makedirs(OUT+'/licences'); os.makedirs(OUT+'/img')
    shutil.copy(ROOT+'/node_modules/@fontsource-variable/archivo/files/archivo-latin-wght-normal.woff2',OUT+'/fonts/archivo.woff2')
    for pkg,name in FONTS.items():
        base=ROOT+'/node_modules/'+('@fontsource/' if pkg=='gloock' else '@fontsource-variable/')+pkg
        shutil.copy(base+'/LICENSE',OUT+'/licences/'+pkg+'.txt')
    open(OUT+'/README.md','w',encoding='utf-8').write(README)

README='''# Démonstrations Haut Parage

Quatre sites de démonstration conçus par [Haut Parage](https://www.hautparage.fr/), servis sur https://demos.hautparage.fr/.

| Dossier | Site | Métier |
| --- | --- | --- |
| `la-sarmoise/` | La Sarmoise | Maison d'hôtes |
| `maison-brevault/` | Maison Brévault | Boutique en ligne |
| `cap-clair/` | Cap Clair | Coach |
| `atelier-ormeval/` | Atelier Ormeval | Menuiserie |

Ces quatre entreprises sont inventées. Leurs photos sont générées par IA. Rien n'est vendu, réservé ni envoyé depuis ces pages.

Les pages portent une balise `noindex` : elles ne sont pas faites pour apparaître dans les moteurs de recherche.

Les fichiers sont produits par un script et poussés tels quels. Une modification faite à la main ici serait écrasée à la mise à jour suivante.

Polices : Archivo, Besley, Bricolage Grotesque, Gloock, Hanken Grotesk, Instrument Sans, Newsreader et Public Sans, sous licence SIL Open Font License 1.1 (textes dans `licences/`).
'''

CSS_BASE='''@font-face{font-family:"Archivo";src:url(fonts/archivo.woff2) format("woff2");font-weight:100 900;font-display:swap}
:root{--bg:#E9EEEA;--ink:#0F1512;--green:#0B6B43;--gold:#F4C20D;--pale:#FDF6D8;--t2:#2E3B34;--t3:#45554C;--rule:#B9C4BC}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Archivo",system-ui,-apple-system,"Segoe UI",sans-serif;font-size:18px;line-height:1.5}
a{color:inherit}
:focus-visible{outline:3px solid var(--green);outline-offset:4px;border-radius:4px}
.w{width:min(1180px,100% - 40px);margin-inline:auto}
header.top{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:22px 0}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:800;font-size:21px;letter-spacing:-.02em}
.brand svg{width:26px;height:auto;display:block}
.top a.site{font-weight:600;font-size:16px;text-underline-offset:4px}
'''

def index():
    cards=''.join('''<li><a class="card" href="%(slug)s/">
<span class="frame"><span class="bar" aria-hidden="true"><i></i><i></i><i></i></span><img src="img/%(slug)s.webp" width="1120" height="700" alt="%(alt)s"%(lazy)s></span>
<h2 class="name">%(name)s</h2><p class="goal"><b>%(trade)s.</b> Son objectif&nbsp;: %(goal)s</p></a></li>
'''%dict(d,lazy=('' if k<2 else ' loading="lazy"')) for k,d in enumerate(DEMOS))
    blason=re.sub(r' width="200" height="250"','',BLASON).strip()
    html='''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Quatre sites de démonstration — Haut Parage</title>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<style>
'''+CSS_BASE+'''h1{font-weight:800;font-size:clamp(38px,6.6vw,84px);line-height:1;letter-spacing:-.03em;margin:clamp(28px,5vw,64px) 0 0;max-width:13.5em;text-wrap:balance}
.lead{margin:24px 0 0;max-width:58ch;color:var(--t2);font-size:clamp(18px,1.5vw,21px)}
ul.grid{list-style:none;margin:clamp(40px,6vw,80px) 0 0;padding:0;display:grid;grid-template-columns:1fr;gap:clamp(44px,6vw,72px) clamp(28px,4vw,56px)}
@media (min-width:860px){ul.grid{grid-template-columns:1fr 1fr}}
.card{display:block;text-decoration:none}
.frame{display:block;border:2px solid var(--ink);border-radius:12px;overflow:hidden;background:#fff;box-shadow:10px 10px 0 var(--ink);transition:transform .14s ease-out,box-shadow .14s ease-out}
.bar{display:flex;gap:6px;align-items:center;height:30px;padding:0 12px;border-bottom:2px solid var(--ink);background:#fff}
.bar i{width:9px;height:9px;border-radius:50%;border:2px solid var(--ink)}
.frame img{display:block;width:100%;height:auto;aspect-ratio:1120/700;object-fit:cover;object-position:top}
.card:hover .frame,.card:focus-visible .frame{transform:translate(4px,4px);box-shadow:6px 6px 0 var(--ink)}
.name{font-weight:800;font-size:clamp(28px,3.2vw,40px);line-height:1.05;letter-spacing:-.03em;margin:32px 0 0;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px;text-decoration-color:transparent}
.card:hover .name,.card:focus-visible .name{text-decoration-color:var(--ink)}
.goal{margin:10px 0 0;color:var(--t2);max-width:46ch}
.goal b{font-weight:600;color:var(--ink)}
.ask{margin-top:clamp(64px,9vw,120px);background:var(--pale);border-top:2px solid var(--ink);border-bottom:2px solid var(--ink)}
.ask .w{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,4vw,48px);align-items:center;padding:clamp(36px,6vw,64px) 0}
.ask svg{width:clamp(64px,9vw,104px);height:auto;display:block}
.ask h2{font-weight:800;font-size:clamp(28px,4vw,48px);line-height:1;letter-spacing:-.03em;margin:0;max-width:16em;text-wrap:balance}
.ask p{margin:14px 0 0;color:var(--t2);max-width:52ch}
.btn{display:inline-block;margin-top:24px;background:var(--green);color:#fff;font-weight:600;text-decoration:none;padding:14px 22px;border:2px solid var(--ink);border-radius:10px;box-shadow:6px 6px 0 var(--ink);transition:transform .14s ease-out,box-shadow .14s ease-out}
.btn:hover,.btn:focus-visible{transform:translate(3px,3px);box-shadow:3px 3px 0 var(--ink)}
footer{padding:28px 0 44px;color:var(--t3);font-size:16px}
footer p{margin:0;max-width:74ch}
@media (max-width:600px){.w{width:calc(100% - 32px)}.frame{box-shadow:6px 6px 0 var(--ink)}.card:hover .frame,.card:focus-visible .frame{transform:translate(2px,2px);box-shadow:4px 4px 0 var(--ink)}.name{margin-top:24px}.ask .w{grid-template-columns:1fr}.top a.site{font-size:15px}}
@media (prefers-reduced-motion:reduce){.frame,.btn{transition:none}}
</style>
</head>
<body>
<div class="w"><header class="top"><a class="brand" href="'''+HP+'''">'''+blason+'''Haut Parage</a><a class="site" href="'''+HP+'''">hautparage.fr</a></header>
<main>
<h1>Quatre métiers, quatre sites qui ne se ressemblent pas.</h1>
<p class="lead">Chaque site part de l’objectif de l’entreprise, puis de son métier. Ces quatre entreprises sont inventées et leurs photos sont générées par IA&nbsp;: elles servent à montrer la méthode.</p>
<ul class="grid">
'''+cards+'''</ul>
</main></div>
<section class="ask" aria-labelledby="ask-t"><div class="w">'''+blason+'''<div><h2 id="ask-t">Et votre site, il part de quel objectif&nbsp;?</h2><p>Tout commence par une demande de maquette, sur le site de Haut&nbsp;Parage.</p><a class="btn" href="'''+HP+'''">Demander une maquette</a></div></div></section>
<div class="w"><footer><p>Démonstrations conçues par Haut Parage. Entreprises inventées, photos générées par IA. Rien n’est vendu, réservé ni envoyé depuis ces pages.</p></footer></div>
</body>
</html>
'''
    i=html.index('</style>'); html=html[:i]+FIXI+html[i:]
    open(OUT+'/index.html','w',encoding='utf-8').write(typo.html(html))
    e404='''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page introuvable — Haut Parage</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
'''+CSS_BASE.replace('url(fonts/','url(/fonts/')+'''h1{font-weight:800;font-size:clamp(38px,6.6vw,84px);line-height:1;letter-spacing:-.03em;margin:clamp(28px,5vw,64px) 0 0;max-width:12em}
p{margin:24px 0 0;max-width:58ch;color:var(--t2)}
.btn{display:inline-block;margin-top:28px;background:var(--green);color:#fff;font-weight:600;text-decoration:none;padding:14px 22px;border:2px solid var(--ink);border-radius:10px;box-shadow:6px 6px 0 var(--ink)}
</style>
</head>
<body>
<div class="w"><header class="top"><a class="brand" href="'''+HP+'''">'''+blason+'''Haut Parage</a><a class="site" href="'''+HP+'''">hautparage.fr</a></header>
<main><h1>Cette page n’existe pas.</h1><p>L’adresse a peut-être changé. Les quatre sites de démonstration sont à l’accueil.</p><a class="btn" href="/">Voir les démonstrations</a></main></div>
</body>
</html>
'''
    open(OUT+'/404.html','w',encoding='utf-8').write(typo.html(e404))
    print('index ok',len(html))

def shots():
    """captures du premier écran de chaque démonstration hébergée, pour la page d'entrée et pour la vitrine (1120 x 700)"""
    import asyncio
    from playwright.async_api import async_playwright
    from PIL import Image
    async def run():
        async with async_playwright() as p:
            # --lang : les champs de date s'affichent au format français (jj/mm/aaaa), comme chez le visiteur
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files','--lang=fr-FR'],env={**os.environ,'LANG':'fr_FR.UTF-8','LANGUAGE':'fr'})
            ctx=await b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce',locale='fr-FR'); pg=await ctx.new_page()
            for d in DEMOS:
                await pg.goto('file://'+OUT+'/'+d['slug']+'/index.html'); await pg.wait_for_timeout(2600)
                await pg.screenshot(path='/tmp/shot.png')
                Image.open('/tmp/shot.png').convert('RGB').resize((1120,700),Image.LANCZOS).save(OUT+'/img/'+d['slug']+'.webp',quality=80,method=6)
                print('capture',d['slug'],os.path.getsize(OUT+'/img/'+d['slug']+'.webp')//1024,'Ko')
            await b.close()
    asyncio.run(run())

if __name__=='__main__':
    {'demos':demos,'index':index,'shots':shots}[sys.argv[1]]()
