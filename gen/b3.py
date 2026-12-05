import sys,re; sys.path.insert(0,'/home/claude/demos/gen')
from hp import *
h=open('/home/claude/demos/s3/index.html',encoding='utf-8').read()
n=len(re.findall(r'<li><a href="#',h[h.index('<nav class="route">'):h.index('</nav>',h.index('<nav class="route">'))])); print('etapes du rail',n)
h=rep(h,"Math.min(1,c*1.9)","Math.min(1,c*1.3)")
h=rep(h,'<section id="maud">\n  <div class="col">','<section id="maud">\n  <div class="duo"><div class="col">')
h=rep(h,'</svg>\n  </div>\n</section>\n</main>','</svg>\n  </div><figure class="walk"><img src="img/marche.webp" alt="Une femme vue de dos marche sur un sentier côtier, par temps clair, vers un cap." loading="lazy" width="1040" height="840"><figcaption>Maud, un matin sans brouillard. Image générée par IA.</figcaption></figure></div>\n</section>\n</main>')
css="""
/* ---- v2 : le sentier photographie, du brouillard au clair ---- */
.sky{background:#DCE3EC url(img/clair.webp) center bottom/cover no-repeat}
.sky i{display:none}
.fog{background:#D2D7E2 url(img/brume.webp) center bottom/cover no-repeat;opacity:calc(1 - var(--c)*1.02)}
.fog::after{opacity:.5}
.rail{background:var(--paper);border-right:2px solid var(--ink);top:0;padding-top:61px}
main section:not(.hero){background:var(--paper)}
main section:not(.hero)+section{margin-top:42vh}
footer{background:var(--paper);margin-top:0}
main section#maud{padding-bottom:clamp(22px,3vw,40px)}
.duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.82fr);gap:clamp(24px,4vw,70px);align-items:center;max-width:1240px}
.walk{margin:0}.walk img{display:block;width:100%;height:auto}.walk figcaption{font-size:13px;margin-top:8px;opacity:.75}
@media (max-width:920px){.duo{grid-template-columns:1fr}main section:not(.hero)+section{margin-top:34vh}}
"""
i=h.index('</style>'); h=h[:i]+css+h[i:]
h=inject(h,'<span class="hpl">Site de démonstration. Cap Clair et Maud sont inventés&nbsp;; aucun rendez-vous n’est pris ici. Photos générées par IA. Conçu par Haut Parage.</span><span class="hps">Démonstration&nbsp;: coach inventée, photos générées par IA.</span>'+BTN,
 'obtenir des prises de rendez-vous pour un premier échange, de la part de personnes qui hésitent encore.',
 [('Le brouillard se lève à mesure qu’on avance.','Le même sentier, d’abord dans la brume puis par temps clair. La promesse du métier se voit, sans photo de bureau ni poignée de main.'),
  ('La route reste à gauche.','Les étapes sont toujours visibles&nbsp;: on sait où l’on en est et ce qu’il reste avant de réserver.'),
  ('Trois questions avant le créneau.','Le visiteur arrive au premier rendez-vous avec un point de départ, et la coach avec un échange déjà préparé.'),
  ('Les tarifs écrits en entier.','Pas de «&nbsp;sur devis&nbsp;»&nbsp;: pour un service à la personne, la confiance se joue là.')],NOTE)
h=settitle(h,'Cap Clair — démonstration coach (version 2)')
open('/home/claude/demos/b3/index.html','w',encoding='utf-8').write(h); print('b3 ok',len(h))
