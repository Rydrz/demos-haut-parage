import sys; sys.path.insert(0,'/home/claude/demos/gen')
from hp import *
h=open('/home/claude/demos/s4/index.html',encoding='utf-8').read()
h=rep(h,'.cmp{position:relative;margin-top:44px;aspect-ratio:16/10;','.cmp{position:relative;margin-top:44px;aspect-ratio:3/2;max-width:min(100%,calc((100vh - 250px)*1.5));')
h=rep(h,'.pic{border:2px solid var(--ink);overflow:hidden;aspect-ratio:16/10;','.pic{border:2px solid var(--ink);overflow:hidden;aspect-ratio:3/2;')
h=rep(h,'.doors li::after{content:"";display:block;aspect-ratio:16/10;','.doors li::after{content:"";display:block;aspect-ratio:3/2;')
h=rep(h,"var DIM={escalier:{h:[22,87,90,'3,40 m'],v:[9,84,18,'2,60 m']},placard:{h:[23,81,85,'3,90 m'],v:[17,79,19,'2,50 m']},agencement:{h:[16.5,77.5,85,'4,40 m'],v:[20,79,13,'2,50 m']}};",
 "var DIM={escalier:{h:[13.58,78.88,97.2,'4,05 m'],v:[27.77,95.18,6.2,'2,80 m']},placard:{h:[7.61,94.03,94.6,'4,00 m'],v:[8.17,89.14,3.8,'2,50 m']},agencement:{h:[6.04,95.15,93.6,'4,30 m'],v:[9.41,87.46,3.0,'2,50 m']}};")
h=rep(h,'<p>Treize marches en chêne massif sur deux limons, palier et garde-corps à barreaux d’acier.</p>','<p>Quinze marches et un palier en chêne massif, limons en chêne, garde-corps à barreaux d’acier noir.</p>')
h=rep(h,'<dd>Hauteur à monter 2,60 m, largeur 95 cm</dd>','<dd>Hauteur à monter 2,80 m, soit 16 hauteurs de 17,5 cm. Reculement 4,05 m, soit 15 girons de 27 cm. Largeur 95 cm.</dd>')
h=rep(h,'<p>Six portes du sol au plafond, penderie au centre, niches hautes pour les valises.</p>','<p>Six portes du sol au plafond, sans poignées, et une niche ouverte au centre pour les livres et les objets.</p>')
h=rep(h,'<dd>3,90 m de large, 2,50 m de haut</dd>','<dd>4,00 m de large, 2,50 m de haut</dd>')
h=rep(h,'<p>Cinq travées, des meubles bas laqués, une niche pour s’asseoir et une échelle pour le dernier rayon.</p>','<p>Trois travées en chêne, des meubles bas laqués bleu nuit et une niche pour s’asseoir, éclairée par le haut.</p>')
h=rep(h,'<dd>4,40 m de large, 2,50 m de haut</dd>','<dd>4,30 m de large, 2,50 m de haut</dd>')
h=rep(h,'alt="Le placard posé : six portes en chêne, penderie ouverte."','alt="Le placard posé : six portes en chêne, niche ouverte au centre."')
h=rep(h,'alt="Mur de placards en chêne, six portes, penderie centrale ouverte."','alt="Mur de placards en chêne, six portes, niche ouverte au centre."')
h=rep(h,'alt="Bibliothèque murale en chêne avec banquette, meubles bas bleus et échelle."','alt="Bibliothèque murale en chêne avec banquette et meubles bas bleu nuit."')
h=rep(h,'Chaque projet est d’abord dessiné en trois dimensions, à vos cotes. Vous validez le plan. Ensuite seulement, on fabrique. Faites glisser le curseur.','Chaque projet est d’abord dessiné à vos cotes. Vous validez le plan. Ensuite seulement, on fabrique. Faites glisser le curseur&nbsp;: le plan et la pose sont au même cadrage.')
h=rep(h,'Vous voyez le projet en 3D avant qu’on coupe une planche.','Vous voyez le plan coté avant qu’on coupe une planche.')
h=inject(h,'<span class="hpl">Site de démonstration. L’Atelier Ormeval est une entreprise inventée&nbsp;; les photos sont générées par IA. Conçu par Haut Parage.</span><span class="hps">Démonstration&nbsp;: entreprise inventée, photos générées par IA.</span>'+BTN,
 'recevoir des demandes de devis déjà cadrées, de la part de gens qui savent ce qu’ils veulent faire fabriquer.',
 [('Du plan à la pose, au même cadrage.','Le curseur fait passer du dessin coté à l’ouvrage posé. C’est la preuve du métier&nbsp;: ce qui est dessiné est ce qui est livré.'),
  ('Des cotes, des délais et un prix de départ.','Le visiteur se situe avant d’écrire. Les demandes arrivent avec un ordre de grandeur réaliste.'),
  ('Un mètre pliant mesure la page.','Un geste d’atelier à la place d’une barre de défilement, et rien d’autre qui bouge.'),
  ('Le devis sous 48 h et le téléphone restent en bas d’écran.','L’action est à portée de pouce à tout moment, sur téléphone d’abord.')],NOTE)
open('/home/claude/demos/b4/index.html','w',encoding='utf-8').write(h); print('b4 ok',len(h))
