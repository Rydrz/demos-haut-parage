# Avis d'exemple ajoutes le 05/12/2026 (demande de Corentin) : une section d'avis par demo,
# dans l'identite de chaque site, toujours signalee comme inventee pour la demonstration.
NOTE='Avis, prénoms et notes inventés pour la démonstration.'

SAR_HTML='''<div class="gb" aria-label="Livre d’or">
      <p class="gbh"><span class="gbn">4,9</span> sur 5, sur 62 avis de voyageurs</p>
      <ul>
        <li><q>On est arrivés à 19 h, épuisés. Le lendemain, petit-déjeuner sous les tilleuls jusqu’à 11 h, et personne ne nous a pressés.</q><span>Camille et Antoine · Le Fournil · juillet</span></li>
        <li><q>La table d’hôtes du vendredi vaut le détour : tomates du potager, poulet de la ferme d’à côté. On a réservé le samedi aussi.</q><span>Hélène · Les Combles · septembre</span></li>
        <li><q>Seul bémol : presque pas de réseau dans la Grange. Au bout d’une journée, on ne s’en plaignait plus.</q><span>Marc · La Grange · mai</span></li>
      </ul>
    </div>
    '''
SAR=[('<h2>Et demain, vous restez\u202f?</h2>','<h2>Et demain, vous restez\u202f?</h2>\n    '+SAR_HTML),
     ('<div class="price">dès <b>128 €</b> la nuit<br>petit-déjeuner compris</div>',
      '<div class="price">dès <b>128 €</b> la nuit<br>petit-déjeuner compris<br><button type="button" class="rt" data-go="5">4,9 sur 5 · 62 avis</button></div>'),
     ('Maison, chambres, prix et numéro inventés pour la démonstration.','Maison, chambres, prix, avis et numéro inventés pour la démonstration.')]
SAR_CSS='''
/* avis d'exemple */
.last{overflow-y:auto;padding-bottom:calc(var(--bar-h) + 24px)}
@media (min-width:821px){.last{padding-top:clamp(96px,14vh,150px)}.last h2{margin-bottom:18px}}
.gb{max-width:980px;margin:0 0 30px}
.gbh{margin:0 0 14px;font-size:16px}
.gbn{font-family:"Newsreader",serif;font-size:34px;font-weight:500;margin-right:6px}
.gb ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(18px,2.6vw,40px)}
.gb li{border-left:1.5px solid rgba(255,243,220,.55);padding-left:16px}
.gb q{display:block;font-family:"Newsreader",serif;font-style:italic;font-size:18px;line-height:1.35;quotes:"«\\00a0" "\\00a0»"}
.gb li span{display:block;margin-top:8px;font-size:13px;opacity:.85}
.price .rt{border:0;background:none;padding:14px 0;margin:-14px 0;line-height:1.2;font-size:13px;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
@media (max-width:820px){.gb ul{grid-template-columns:1fr;gap:14px}.gb q{font-size:16px}.gbn{font-size:28px}.gb{margin-bottom:22px}}
'''

BRE_HTML='''<section class="sec" id="avis" aria-labelledby="avisT">
  <div class="wrap">
    <h2 id="avisT">Ce qu’on nous en dit.</h2>
    <p class="lead">Au marché, on l’entend. En ligne, on le lit : <b>4,8 sur 5</b>, sur 214 avis de clients.</p>
    <ul class="tags">
      <li><b>Fraise</b><span class="st" aria-label="5 sur 5">★★★★★</span><q>On sent le fruit avant le sucre. Ma fille la mange à la cuillère, alors je cache le pot.</q><small>Sophie, Nantes</small></li>
      <li><b>Le coffret</b><span class="st" aria-label="5 sur 5">★★★★★</span><q>Offert à ma mère, avec mon mot glissé dedans. Reçu trois jours après la commande, les pots calés un par un, aucun cassé.</q><small>Inès, Lyon</small></li>
      <li><b>Rhubarbe</b><span class="st" aria-label="4 sur 5">★★★★<i>★</i></span><q>Acidulée comme je l’aime. Une étoile de moins : j’aurais voulu un plus grand pot.</q><small>Gérard, au marché du samedi</small></li>
      <li><b>Abricot</b><span class="st" aria-label="5 sur 5">★★★★★</span><q>Des morceaux entiers. On a recommandé dès la fin du premier pot, et on attend la mûre.</q><small>Paul, Lille</small></li>
    </ul>
    <p class="avnote">'''+NOTE+'''</p>
  </div>
</section>

<section class="sec" id="bassine">'''
BRE=[('<section class="sec" id="bassine">',BRE_HTML),
     ('<small class="ship" id="ship" role="status">','<a class="rate" href="#avis"><span aria-hidden="true">★★★★★</span> 4,8 sur 5 · 214 avis</a>\n    <small class="ship" id="ship" role="status">'),
     ('Entreprise et produits inventés pour la démonstration.','Entreprise, produits et avis inventés pour la démonstration.')]
BRE_CSS='''
/* avis d'exemple */
.tags{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.tags li{background:#F3E6CF;border:2px solid var(--brown);border-radius:5px;padding:22px 20px 20px;position:relative}
.tags li:nth-child(odd){transform:rotate(-.6deg)}.tags li:nth-child(even){transform:rotate(.5deg)}
.tags b{display:block;font-weight:800;font-stretch:75%;font-size:30px;line-height:1;color:var(--word)}
.tags .st{display:block;color:var(--copper);letter-spacing:2px;margin:8px 0 10px}.tags .st i{font-style:normal;opacity:.3}
.tags q{display:block;quotes:"«\\00a0" "\\00a0»";font-size:17px}
.tags small{display:block;margin-top:12px;color:var(--soft);font-size:14px}
.avnote{margin:22px 0 0;font-size:14px;color:var(--soft)}
.rate{display:block;margin:10px 0 0;font-size:14px;color:var(--brown);text-underline-offset:3px;padding-block:12px;margin-block:-2px -12px}
.rate span{color:var(--copper);letter-spacing:1px}
@media (max-width:1040px){.tags{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.tags{grid-template-columns:1fr}.tags li{transform:none!important}}
'''

CAP_HTML='''<section id="recits" aria-labelledby="recitsT">
  <div class="col">
    <h2 id="recitsT">Ils sont partis du même brouillard.</h2>
    <p><b>4,9 sur 5</b>, sur 47 avis. Trois parcours, racontés par ceux qui les ont faits.</p>
    <ol class="tales">
      <li><b>Julie, 38 ans</b><p><span>Au départ</span>Comptable depuis douze ans, je n’arrivais plus à ouvrir mon ordinateur le lundi.</p><p><span>Six mois après</span>Responsable administrative dans une association d’insertion. Le même métier, avec un sens que je n’avais plus.</p></li>
      <li><b>Karim, 45 ans</b><p><span>Au départ</span>Je voulais tout quitter pour ouvrir un restaurant.</p><p><span>Six mois après</span>À la quatrième séance, on a regardé les chiffres ensemble. J’ai gardé mon poste et je fais traiteur le week-end. Je dors mieux.</p></li>
      <li><b>Élodie, 29 ans</b><p><span>Au départ</span>Je pensais n’être bonne nulle part.</p><p><span>Six mois après</span>Les trois personnes appelées à la deuxième séance m’ont dit la même chose. Je suis cheffe de projet depuis mars.</p></li>
    </ol>
    <p class="avnote">Personnes, parcours et avis inventés pour la démonstration.</p>
  </div>
</section>

<section id="creneau">'''
CAP=[('<section id="creneau">',CAP_HTML),
     ('    <li><a href="#creneau">Un créneau</a></li>','    <li><a href="#recits">Ils sont passés par là</a></li>\n    <li><a href="#creneau">Un créneau</a></li>'),
     ('Entreprise et personne inventées pour la démonstration.','Entreprise, personnes et avis inventés pour la démonstration.')]
CAP_CSS='''
/* avis d'exemple */
.tales{list-style:none;margin:40px 0 0;padding:0;border-top:2px solid var(--ink)}
.tales li{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1fr) minmax(0,1fr);gap:12px 32px;padding:26px 0;border-bottom:2px solid var(--ink)}
.tales b{font-family:"Gloock",serif;font-weight:400;font-size:clamp(24px,2.4vw,32px);line-height:1.1}
.tales p{margin:0;font-size:17px}
.tales p span{display:block;font-weight:700;font-size:14px;margin-bottom:4px}
.tales p+p{font-family:"Gloock",serif;font-size:19px;line-height:1.35}
.tales p+p span{font-family:"Hanken",system-ui,sans-serif}
.avnote{margin-top:18px;font-size:14px}
@media (max-width:920px){.tales li{grid-template-columns:1fr}}
'''

ORM_HTML='''<section id="avis" aria-labelledby="avisT">
  <div class="wrap">
    <h2 id="avisT">À la réception du chantier.</h2>
    <p class="intro" style="margin-bottom:40px">Ce que nos clients ont écrit, ouvrage par ouvrage : <b>4,9 sur 5</b> sur 38 avis.</p>
    <div class="recs">
      <article class="rec"><div class="rh"><b>Escalier quart tournant, chêne</b><span>Saint-Grégoire · 9 km de l’atelier · mars</span></div><p>Le plan 3D, c’était exactement l’escalier posé, au centimètre. Un mois après, ils sont revenus régler une marche qui grinçait, sans qu’on ait à le demander.</p><div class="rf"><span class="st" aria-label="5 sur 5">★★★★★</span>Famille Le Goff</div></article>
      <article class="rec"><div class="rh"><b>Placards sous pente</b><span>Vitré · 37 km · janvier</span></div><p>Deux autres devis proposaient du standard recoupé. Ici, ils ont dessiné autour de la cheminée. Plus cher de 15 %, et ça se voit tous les jours.</p><div class="rf"><span class="st" aria-label="5 sur 5">★★★★★</span>Nathalie R.</div></article>
      <article class="rec"><div class="rh"><b>Agencement de librairie</b><span>Dinan · 55 km · octobre</span></div><p>Pose faite un lundi, jour de fermeture, comme promis. L’atelier a pris une semaine de plus que prévu, mais on a été prévenus tôt.</p><div class="rf"><span class="st" aria-label="4 sur 5">★★★★<i>★</i></span>Thomas, libraire</div></article>
    </div>
    <p class="avnote">Clients, chantiers et avis inventés pour la démonstration.</p>
  </div>
</section>

<section class="site" id="chantier">'''
ORM=[('<section class="site" id="chantier">',ORM_HTML),
     ('<li><b>Le réglage à un mois</b>Compris dans le prix.</li>','<li><b>Le réglage à un mois</b>Compris dans le prix.</li>\n          <li><b>4,9 sur 5</b><a href="#avis">38 avis de clients</a></li>'),
     ("dock.classList.toggle('on',!seen.haut&&!seen.devis)","dock.classList.toggle('on',(innerWidth<=900||!seen.haut)&&!seen.devis)"),
     ('Entreprise, projets, prix et numéro inventés pour la démonstration.','Entreprise, projets, prix, avis et numéro inventés pour la démonstration.')]
ORM_CSS='''
/* avis d'exemple */
.recs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border:2px solid var(--ink);background:#fff}
.rec{padding:24px 24px 20px;display:flex;flex-direction:column}
.rec+.rec{border-left:2px solid var(--ink)}
.rec .rh{border-bottom:2px dashed var(--ink);padding-bottom:12px;margin-bottom:14px}
.rec .rh b{display:block;font-family:"Besley",serif;font-weight:800;font-size:22px;line-height:1.1}
.rec .rh span{display:block;font-size:14px;margin-top:6px}
.rec p{margin:0 0 16px;flex:1}
.rec .rf{font-weight:700;font-size:15px}
.rec .st{display:block;color:var(--red);letter-spacing:2px;font-weight:400}.rec .st i{font-style:normal;opacity:.3}
.avnote{margin-top:16px;font-size:14px}
.trust li a{color:inherit}
@media (max-width:900px){.dock{left:12px;right:30px}.dock a{white-space:nowrap;font-size:15px;padding:12px 10px}.dock a:first-child{flex:1}}
@media (max-width:900px){.recs{grid-template-columns:1fr}.rec+.rec{border-left:0;border-top:2px solid var(--ink)}}
'''
AVIS={'la-sarmoise':(SAR,SAR_CSS),'maison-brevault':(BRE,BRE_CSS),'cap-clair':(CAP,CAP_CSS),'atelier-ormeval':(ORM,ORM_CSS)}

for _k,(_r,_c) in list(AVIS.items()):
    AVIS[_k]=([(a,b.replace(' :','\u202f:').replace(' ;','\u202f;')) for a,b in _r],_c)
