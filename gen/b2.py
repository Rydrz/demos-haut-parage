import sys,re; sys.path.insert(0,'/home/claude/demos/gen')
from hp import *
h=open('/home/claude/demos/s2/index.html',encoding='utf-8').read()
# --- fruits derriere le pot (inchange) ---
h=rep(h,'.jar.swap img{opacity:0;transform:scale(.94) rotate(-3deg)}',
 '.jar.swap img{opacity:0;transform:scale(.94) rotate(-3deg)}\n.jar img.fruit{inset:auto;left:50%;bottom:7.5%;width:152%;height:auto;transform:translateX(-50%);object-fit:fill}\n.jar.swap img.fruit{opacity:0;transform:translateX(-50%) translateY(5%) scale(.95)}')
h=rep(h,'<img id="jarImg" src="img/fraise-00.webp"','<img class="fruit" id="fruit" src="img/fruit-fraise.webp" alt="" width="1314" height="531"><img id="jarImg" src="img/fraise-00.webp"')
h=rep(h,"frame=0;img.src=src(f,0);","frame=0;img.src=src(f,0);$('#fruit').src='img/fruit-'+F[f].id+'.webp';")
h=rep(h,"function preload(f){if(loaded[f])return loaded[f];","function preload(f){if(loaded[f])return loaded[f];(new Image()).src='img/fruit-'+F[f].id+'.webp';")
# --- rhubarbe : plus de rose ---
h=rep(h,"bi:'#E9F6D9',jam:'#C9577A'}","bi:'#E9F6D9',jam:'#9A8F33'}")
# --- la fabrication en photos ---
fab='''<section class="sec" id="bassine">
  <div class="wrap">
    <h2>Douze pots par bassine. Pas un de plus.</h2>
    <p class="lead">Une petite bassine de cuivre cuit vite : le fruit garde sa couleur et son goût.</p>
    <ol class="fab">
      <li class="f1"><figure><img src="img/fab-1.webp" alt="Deux mains équeutent des fraises au-dessus d’un saladier, à côté d’une cagette pleine et d’une balance." loading="lazy" width="1200" height="800"><figcaption><b>Le matin, les fruits arrivent.</b><span>Triés à la main, équeutés, pesés.</span></figcaption></figure></li>
      <li class="f2"><figure><img src="img/fab-2.webp" alt="La confiture de fraises bout dans une bassine en cuivre, remuée à la cuillère en bois." loading="lazy" width="1200" height="800"><figcaption><b>Vingt minutes sur le feu.</b><span>Du fruit, du sucre de canne, un filet de citron.</span></figcaption></figure></li>
      <li class="f3"><figure><img src="img/fab-3.webp" alt="Une louche verse la confiture chaude dans un pot à travers un entonnoir, devant la bassine en cuivre et une rangée de pots pleins." loading="lazy" width="1400" height="933"><figcaption><b>Mis en pot avant midi.</b><span>Chaque étiquette porte le numéro de sa bassine.</span></figcaption></figure></li>
    </ol>
  </div>
</section>'''
h,n=re.subn(r'<section class="sec" id="bassine">.*?</section>',lambda m:fab,h,count=1,flags=re.S); assert n==1
# --- le coffret : une caissette et de vrais pots ---
box='''<div class="box" id="box" aria-label="Votre coffret">
        <img class="bl" src="img/box-back.webp" alt="" width="1282" height="477">
        <img class="bl bj" alt=""><img class="bl bj" alt=""><img class="bl bj" alt="">
        <img class="bl" src="img/box-front.webp" alt="" width="1282" height="477">
        <button class="slot" aria-label="Emplacement 1, vide"></button>
        <button class="slot" aria-label="Emplacement 2, vide"></button>
        <button class="slot" aria-label="Emplacement 3, vide"></button>
      </div>'''
h,n=re.subn(r'<div class="box" id="box" aria-label="Votre coffret">.*?</div>',lambda m:box,h,count=1,flags=re.S); assert n==1
h=rep(h,"var slots=[].slice.call(document.querySelectorAll('.slot'));","var slots=[].slice.call(document.querySelectorAll('.slot')),bjs=[].slice.call(document.querySelectorAll('.bj'));")
h=rep(h,"var l=s.firstElementChild;if(f!=null){l.style.setProperty('--c',F[f].t.jam);l.dataset.n=F[f].nom}",
 "var j=bjs[i];if(f!=null){var u='img/box-'+i+'-'+F[f].id+'.webp';if(j.getAttribute('src')!==u){j.classList.remove('in');j.src=u;j.offsetWidth}j.classList.add('in')}else{j.classList.remove('in')}")
# --- la famille, a la fin ---
fam='''<section class="sec" id="famille">
  <div class="wrap fam-grid">
    <figure class="fam-ph">
      <img class="now" src="img/famille.webp" alt="Quatre personnes en tablier devant la porte de l’atelier : Jeanne, Yann, Claire et Lucie, qui tient une cagette de fraises." loading="lazy" width="1400" height="933">
      <img class="then" src="img/archive.webp" alt="Photo en noir et blanc : une jeune femme en tablier derrière un étal de marché couvert de pots de confiture." loading="lazy" width="760" height="506">
      <figcaption>Jeanne au marché en 1971, puis avec Yann, Claire et Lucie devant l’atelier. Famille inventée, images générées par IA.</figcaption>
    </figure>
    <div>
      <h2>Trois générations, la même bassine.</h2>
      <p class="lead">Jeanne a commencé seule, avec les fraises du jardin. Son fils a repris l’atelier, sa petite-fille a ouvert la boutique en ligne. La recette n’a pas bougé.</p>
      <ol class="dates">
        <li><b>1971</b><span>Jeanne Brévault vend ses premiers pots au marché du samedi. La bassine en cuivre lui vient de sa mère.</span></li>
        <li><b>1998</b><span>Yann, son fils, reprend l’atelier avec Claire. L’abricot, la mûre et la rhubarbe rejoignent la fraise des débuts.</span></li>
        <li><b>2022</b><span>Lucie, leur fille, les rejoint et ouvre la boutique en ligne.</span></li>
        <li><b>Aujourd’hui</b><span>Toujours douze pots par bassine. Jeanne goûte encore chaque cuisson.</span></li>
      </ol>
    </div>
  </div>
</section>
</main>'''
assert h.count('</main>')==1; h=h.replace('</main>',fam)
h=rep(h,'<a href="#bassine">La bassine</a>','<a href="#bassine">La bassine</a>\n      <a href="#famille">La famille</a>')
css='''
/* ---- v2 : fabrication en photos, coffret en volume, famille ---- */
.fab{list-style:none;margin:46px 0 0;padding:0;display:grid;grid-template-columns:1fr 1.36fr;gap:26px clamp(18px,2.6vw,36px);counter-reset:s}
.fab li{counter-increment:s;display:flex;min-width:0}
.fab .f3{grid-column:2;grid-row:1/3}
.fab figure{margin:0;display:flex;flex-direction:column;flex:1;min-width:0}
.fab img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:6px}
.fab .f3 img{aspect-ratio:auto;flex:1 1 0;min-height:0;height:0;object-position:64% 50%}
.fab figcaption{display:grid;grid-template-columns:auto 1fr;gap:2px 16px;align-items:start;padding-top:14px}
.fab figcaption::before{content:counter(s);grid-row:1/3;font-weight:800;font-stretch:75%;font-size:58px;line-height:.82;color:var(--copper)}
.fab b{font-size:22px;font-weight:700;line-height:1.2}
.fab span{grid-column:2}
.box-grid{display:block;margin-top:40px}
.box{position:relative;aspect-ratio:1282/477;max-width:920px;margin:0 auto;background:none;padding:0;display:block;border-radius:0;box-shadow:none}
.box .bl{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;user-select:none}
.box .bj{opacity:0;transform:translateY(-18%);transition:transform .5s cubic-bezier(.2,1.25,.4,1),opacity .18s}
.box .bj.in{opacity:1;transform:none}
.box .bj:not([src]){display:none}
.slot{position:absolute;top:0;bottom:0;aspect-ratio:auto;align-self:auto;background:none;box-shadow:none;border-radius:8px;cursor:pointer}
.slot:nth-of-type(1){left:10.22%;width:24.49%}.slot:nth-of-type(2){left:38.3%;width:23.4%}.slot:nth-of-type(3){left:65.29%;width:24.49%}
.slot::before{content:"+";position:absolute;left:50%;top:58%;width:48px;height:48px;margin:-24px 0 0 -24px;border-radius:50%;border:2px dashed rgba(36,21,16,.7);color:var(--brown);display:grid;place-items:center;font-size:28px;line-height:1;font-weight:500}
.slot.full::before{display:none}
.slot.full:hover::after,.slot.full:focus-visible::after{content:"Retirer";position:absolute;left:50%;top:5%;transform:translateX(-50%);background:var(--cream);color:var(--brown);font-size:13px;font-weight:700;padding:4px 10px;border-radius:999px}
.slot:focus-visible{outline:3px solid var(--cream);outline-offset:2px}
.box-grid>div:last-child{max-width:920px;margin:34px auto 0;display:grid;grid-template-columns:1fr auto;gap:26px 44px;align-items:end}
.box-grid .pick{grid-column:1/-1;grid-template-columns:repeat(4,1fr)}
.box-grid .pick button{gap:10px;padding:12px 14px;font-size:17px}
.box-grid .pick span{font-size:14px}
.box-grid .msg,.box-grid .boxbuy{margin-top:0}
.msg input{background:var(--cream);color:var(--brown);border:0;border-radius:3px;padding:14px 16px;transform:rotate(-.6deg);box-shadow:0 10px 22px -12px rgba(0,0,0,.7)}
.msg input::placeholder{color:var(--brown);opacity:.5}
.fam-grid{display:grid;grid-template-columns:1.08fr .92fr;gap:clamp(28px,5vw,84px);align-items:center}
.fam-ph{margin:0;position:relative;padding-bottom:9%}
.fam-ph .now{display:block;width:100%;height:auto;border-radius:6px}
.fam-ph .then{position:absolute;left:-3%;bottom:calc(9% - 4% + 34px);width:38%;height:auto;border:7px solid #fff;box-shadow:0 14px 30px -12px rgba(36,21,16,.55);transform:rotate(-4deg)}
.fam-ph figcaption{font-size:13px;opacity:.78;margin-top:12px;padding-left:38%}
.dates{list-style:none;margin:30px 0 0;padding:0;border-top:2px solid var(--brown)}
.dates li{display:grid;grid-template-columns:150px 1fr;gap:16px;padding:16px 0;border-bottom:1.5px solid rgba(36,21,16,.25);align-items:baseline}
.dates b{font-weight:800;font-stretch:75%;font-size:28px;line-height:1;color:var(--copper)}
@media (max-width:860px){.box-grid>div:last-child{grid-template-columns:1fr}.box-grid .pick{grid-template-columns:1fr}.fab{grid-template-columns:1fr}.fab .f3{grid-column:auto;grid-row:auto}.fab .f3 img{aspect-ratio:3/2;height:auto;flex:none}.fam-grid{grid-template-columns:1fr}.dates li{grid-template-columns:1fr;gap:4px}.slot::before{width:30px;height:30px;margin:-15px 0 0 -15px;font-size:18px;border-width:1.5px}}
'''
i=h.index('</style>'); h=h[:i]+css+h[i:]
h=inject(h,'<span class="hpl">Site de démonstration. Maison Brévault et la famille Brévault sont inventées&nbsp;; rien n’est réellement vendu ici. Photos générées par IA. Conçu par Haut Parage.</span><span class="hps">Démonstration&nbsp;: entreprise inventée, photos générées par IA.</span>'+BTN,
 'vendre des pots en ligne dès le premier écran, et faire revenir le client à chaque saison.',
 [('Le pot au centre, à faire tourner.','On lit l’étiquette, puis la composition au dos, comme on le ferait en boutique.'),
  ('Une couleur et de vrais fruits par parfum.','Derrière le pot, les fruits disent le goût avant le texte. Changer de parfum change toute la page.'),
  ('Le prix dans le bouton.','Ajouter au panier se fait sans faire défiler, avec le stock et le délai d’expédition écrits dessous.'),
  ('La fabrication en trois gestes.','On voit la confiture se faire, de la fraise équeutée à la mise en pot. Le geste rassure plus qu’un adjectif.'),
  ('La famille à la fin.','Une photo, quatre dates&nbsp;: on achète plus volontiers à des gens qu’à une marque.')],NOTE)
h=settitle(h,'Maison Brévault — démonstration boutique en ligne (version 2)')
open('/home/claude/demos/b2/index.html','w',encoding='utf-8').write(h); print('b2 ok',len(h))
