import sys,re; sys.path.insert(0,'/home/claude/demos/gen')
from hp import *
h=open('/home/claude/demos/s1/index.html',encoding='utf-8').read()
h=rep(h,'alt="Le matin : une table dressée sous trois tilleuls, devant une longère aux volets verts."','alt="Le matin : une table dressée pour le petit-déjeuner sous les arbres, devant une longère en pierre aux volets verts."')
h=rep(h,'alt="La maison vue d’en haut : la longère, la grange, la cour et le muret."','alt="La maison en fin de matinée : la longère en pierre, la cour de gravier et les hortensias, vues depuis le verger."')
h=rep(h,'alt="L’après-midi : deux transats et un parasol dans la cour, devant la maison."','alt="L’après-midi dans la chambre des Combles : un lit en lin sous la charpente, un fauteuil et la fenêtre ouverte sur le verger."')
h=rep(h,'alt="Le soir : la table éclairée par une guirlande sous les tilleuls, fenêtres allumées."','alt="Le soir : la table dressée sous une guirlande d’ampoules, devant la maison aux fenêtres éclairées."')
h=rep(h,'<img src="img/nuit.webp" alt="La nuit : la façade, les fenêtres éclairées, la lune au-dessus du toit." loading="lazy">',
 '<img src="img/nuit.webp" alt="La nuit : la maison sous les étoiles, la guirlande encore allumée, deux fenêtres éclairées." loading="lazy"><img class="rm" data-src="img/grange.webp" alt=""><img class="rm" data-src="img/fournil.webp" alt=""><img class="rm" data-src="img/apres.webp" alt="">')
h=rep(h,'<li><b>3</b>chambres dans l’ancienne grange</li>','<li><b>3</b>chambres, toutes différentes</li>')
h=rep(h,'<p>Des transats, une bibliothèque, quatre vélos. Personne ne vous proposera d’activité.</p>','<p>Un fauteuil, un livre, la fenêtre ouverte sur le verger. Personne ne vous proposera d’activité.</p>')
m=re.search(r'<ul class="rooms">(.*?)</ul>',h,flags=re.S); items=re.findall(r'<li><b>(.*?)</b><span>(.*?)</span><small>(.*?)</small></li>',m.group(1)); assert len(items)==3,items
ul='<p class="pick">Choisissez une chambre pour la voir.</p><ul class="rooms">'+''.join('<li><button class="rb" type="button" aria-pressed="false"><b>%s</b><span>%s</span><small>%s</small></button></li>'%it for it in items)+'</ul>'
h=h[:m.start()]+ul+h[m.end():]
css="""
/* ---- v2 : photos, et une photo par chambre ---- */
.pan img.rm{opacity:0;transition:opacity .5s ease,transform 7s ease-out}
.pan img.rm.on{opacity:1}
.rooms li{display:block;padding:0}
.rb{all:unset;box-sizing:border-box;display:grid;grid-template-columns:1fr auto;gap:4px 18px;padding:11px 0;width:100%;cursor:pointer;text-align:left}
.rb:hover b,.rb[aria-pressed="true"] b{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:1.5px}
.rb:focus-visible{outline:3px solid #fff;outline-offset:3px}
.pick{margin:12px 0 0;font-size:15px}
.pan.night.room::after{background:linear-gradient(180deg,rgba(7,13,34,.66),rgba(7,13,34,.2) 36%,rgba(7,13,34,.12) 52%,rgba(7,13,34,.6))}
@media (max-width:820px){.pan[aria-label="8 heures"] img{object-position:24% 50%}.pan[aria-label="16 heures"] img{object-position:60% 50%}.pan[aria-label="20 heures"] img{object-position:82% 50%}.rb{padding:8px 0}.pick{font-size:14px;margin-top:8px}.pan.night.room::after{background:linear-gradient(180deg,rgba(7,13,34,.55),rgba(7,13,34,.08) 24%,rgba(7,13,34,.1) 30%,rgba(7,13,34,.9) 50%,rgba(7,13,34,.95))}}
"""
i=h.index('</style>'); h=h[:i]+css+h[i:]
js="""<script>(function(){var pan=document.querySelector('.pan.night');if(!pan)return;var rms=pan.querySelectorAll('.rm'),bs=pan.querySelectorAll('.rb'),pin=-1;
function load(){rms.forEach(function(m){if(!m.getAttribute('src'))m.src=m.dataset.src})}
function show(i){if(i>=0)load();pan.classList.toggle('room',i>=0);rms.forEach(function(m,k){m.classList.toggle('on',k===i)})}
bs.forEach(function(b,i){b.addEventListener('mouseenter',function(){show(i)});b.addEventListener('mouseleave',function(){show(pin)});b.addEventListener('focus',function(){show(i)});b.addEventListener('blur',function(){show(pin)});
b.addEventListener('click',function(){pin=pin===i?-1:i;bs.forEach(function(o,k){o.setAttribute('aria-pressed',k===pin)});show(pin)})});
if(window.IntersectionObserver)new IntersectionObserver(function(e){if(e[0].isIntersecting)load()},{threshold:.05}).observe(pan)})();</script>
"""
j=h.rindex('</body>'); h=h[:j]+js+h[j:]
h=inject(h,'<span class="lg">Site de démonstration. La Sarmoise est une maison inventée&nbsp;; les photos sont générées par IA. Conçu par Haut Parage.'+BTN+'</span><span class="sm">Démonstration, photos générées par IA.'+BTN.replace('id="hpB"','id="hpB2"')+'</span>',
 'des réservations en direct, sans commission de plateforme.',
 [('Une journée, pas un catalogue.','Le site se parcourt d’heure en heure, de côté. On se projette dans le séjour avant de regarder un prix.'),
  ('Réserver reste sous le pouce.','La barre du bas garde les dates et le prix à l’écran, à toute heure de la journée.'),
  ('Les chambres arrivent à 23&nbsp;h.','On les montre au moment où l’on a envie d’y dormir. Chaque nom affiche sa photo.'),
  ('Le téléphone à un geste.','Pour ceux qui préfèrent appeler, le numéro ne quitte pas le haut de l’écran.')],NOTE)
h=h.replace("b=document.getElementById('hpB');if(!d||!b)return;b.addEventListener('click',function(e){e.stopPropagation();if(d.showModal)d.showModal();else d.setAttribute('open','')});",
 "bb=[document.getElementById('hpB'),document.getElementById('hpB2')];if(!d)return;bb.forEach(function(b){if(b)b.addEventListener('click',function(e){e.stopPropagation();if(d.showModal)d.showModal();else d.setAttribute('open','')})});")
open('/home/claude/demos/b1/index.html','w',encoding='utf-8').write(h); print('b1 ok',len(h))
