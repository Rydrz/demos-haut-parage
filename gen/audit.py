import re
# Corrections de l'audit du 05/12/2026 (priorites hautes, plus objections, garantie,
# captation et pages legales), demandees par Corentin le 05/12/2026.
LK = ('<a href="/mentions/">Mentions légales</a> · <a href="/mentions/#cgv">Conditions de vente</a> · '
      '<a href="/mentions/#confidentialite">Confidentialité</a>')

def qa(items, cls='qa'):
    return ''.join('<details class="%s"><summary>%s</summary><p>%s</p></details>' % (cls, q, a) for q, a in items)

# ---------------- La Sarmoise ----------------
SAR_Q = [
 ('Et si je dois annuler ?', 'L’annulation est gratuite jusqu’à 7 jours avant l’arrivée. Après, l’acompte est conservé.'),
 ('À quelle heure arriver et partir ?', 'Les chambres sont prêtes à 17 h. Départ avant 11 h, plus tard si la chambre n’est pas reprise.'),
 ('Comment se fait le paiement ?', 'Un acompte de 30 % par carte en ligne, le solde sur place : carte, espèces ou chèques-vacances.'),
 ('Les enfants, les chiens ?', 'Les Combles accueillent une famille de quatre, lit bébé prêté. Les chiens sont les bienvenus dans la Grange.'),
 ('Y a-t-il du réseau ?', 'Le wi-fi passe dans la maison. Dans la Grange, presque rien : beaucoup de voyageurs le choisissent pour ça.'),
]
SAR_BLOCK = '''<div class="more3">
      <div><h3>Réserver ici plutôt qu’ailleurs</h3><ul class="direct"><li>Pas de frais de service, contrairement aux plateformes.</li><li>Le panier du verger offert dans la chambre.</li><li>Annulation gratuite jusqu’à 7 jours avant.</li></ul></div>
      <div><h3>Avant de réserver</h3>''' + qa(SAR_Q) + '''</div>
      <form class="lastmin" id="lastmin"><h3><label for="lm">Les nuits libres de dernière minute</label></h3><p>Un e-mail quand une chambre se libère, rien d’autre.</p><div class="lmrow"><input type="email" id="lm" placeholder="Votre e-mail" autocomplete="email" required><button>Me prévenir</button></div><p class="lmok" id="lmok" role="status"></p></form>
    </div>
    <p class="legal" id="legal">'''
SAR = [
 ('<div><h3>Réserver</h3><p>Choisissez vos dates dans la barre du bas. Réponse dans la journée.</p>',
  '<div><h3>Réserver</h3><p>Vos dates dans la barre du bas : confirmation tout de suite, sans frais de service, annulation gratuite jusqu’à 7 jours avant.</p>'),
 ('<p class="legal" id="legal">', SAR_BLOCK),
 ('Site d’exemple conçu par Haut Parage.</p>\n', 'Site d’exemple conçu par Haut Parage.</p>\n    <p class="legal lk">' + LK + '</p>\n'),
 ('<ul id="list"></ul>', '<p class="terms">Confirmation immédiate · acompte de 30 %, le solde sur place · annulation gratuite jusqu’à 7 jours avant · taxe de séjour payée sur place.</p>\n  <ul id="list"></ul>'),
 ("'<button type=\"button\">Demander cette chambre</button>'", "'<button type=\"button\">Réserver cette chambre</button>'"),
 ("$('#msg').textContent='Démonstration\u00a0: sur un vrai site, votre demande pour '+r[0]+' ('+n+' nuit'+(n>1?'s':'')+', '+(r[1]*n)+' €) partirait à la maison. Ici, rien n’est envoyé.'",
  "$('#msg').textContent='Démonstration : sur un vrai site, vous paieriez ici l’acompte de '+Math.round(r[1]*n*.3)+' € et '+r[0]+' serait réservée aussitôt ('+n+' nuit'+(n>1?'s':'')+', '+(r[1]*n)+' €). Ici, rien n’est payé.'"),
 ("var gest=false,gt=0;day.addEventListener('wheel',function(e){",
  "var gest=false,gt=0;day.addEventListener('wheel',function(e){var sc=e.target.closest&&e.target.closest('.last');if(sc&&((e.deltaY>0&&sc.scrollTop+sc.clientHeight<sc.scrollHeight-2)||(e.deltaY<0&&sc.scrollTop>0)))return;"),
 ("addEventListener('load',resized);sync();resized();",
  "var LP=document.querySelector('.last');LP.addEventListener('scroll',function(){LP.classList.toggle('scrolled',LP.scrollTop>8)},{passive:true});\n$('#lastmin').addEventListener('submit',function(e){e.preventDefault();$('#lm').value='';$('#lmok').textContent='C’est noté. (Démonstration : rien n’est envoyé ni enregistré.)'});\naddEventListener('load',resized);sync();resized();"),
]
SAR += [
 ('<li><b>6</b>voyageurs au plus, jamais davantage</li>', '<li><b>8</b>voyageurs au plus, jamais davantage</li>'),
 ('<option>4</option><option>5</option><option>6</option></select>', '<option>4</option></select>'),
 ('<button class="ghost" id="gift">Offrir la Sarmoise</button>', '<button class="ghost" id="gift">Offrir la Sarmoise</button><p class="giftok" id="giftok" role="status"></p>'),
 ("$('#gift').onclick=function(){$('#legal').textContent='Démonstration\u00a0: sur un vrai site, ce bouton ouvrirait l’achat d’un bon cadeau. Maison, chambres, prix et numéro inventés. Site d’exemple conçu par Haut Parage.'};",
  "$('#gift').onclick=function(){$('#giftok').textContent='Démonstration : sur un vrai site, l’achat du bon cadeau s’ouvrirait ici.'};"),
 ('<label>Départ<input type="date" id="m2"></label></div>', '<label>Départ<input type="date" id="m2"></label><label>Voyageurs<select id="m3"><option>1</option><option selected>2</option><option>3</option><option>4</option></select></label></div>'),
 ("r[2]<pp?'Deux personnes au plus.'", "r[2]<pp?'Jusqu’à '+r[2]+' personnes.'"),
 ("'</small></div><span>'+(ok?(r[1]*n)+' €':'')+'</span>'", "'</small></div><span>'+(ok?(r[1]*n)+' €<small>acompte '+Math.round(r[1]*n*.3)+' €</small>':'')+'</span>'"),
 ("function sheet(o){var s=$('#sheet');if(o)fill();", "$('#m3').onchange=function(){$('#pp').value=this.value;fill()};$('#pp').addEventListener('change',function(){$('#m3').value=this.value;if($('#sheet').classList.contains('open'))fill()});\nfunction sheet(o){var s=$('#sheet');if(o){$('#m3').value=$('#pp').value;fill()}"),
]
SAR_CSS = '''
/* audit du 05/12 */
.last .cols,.last .more3,.last .gb,.last h2,.last .legal{text-shadow:0 1px 14px rgba(22,18,48,.85)}
.giftok{font-size:14px;margin:10px 0 0;min-height:1.2em}
.sheet .mf select{font:inherit;font-size:16px;padding:10px;border-radius:10px;border:1.5px solid currentColor;background:transparent;color:inherit;width:100%}
.sheet li span small{display:block;font-size:13px;font-weight:400;opacity:.8;text-align:right}
.last.scrolled{-webkit-mask-image:linear-gradient(to bottom,transparent 0,transparent 112px,#000 168px);mask-image:linear-gradient(to bottom,transparent 0,transparent 112px,#000 168px)}
.more3{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px clamp(20px,3vw,48px);max-width:820px;margin-top:34px;padding-top:26px;border-top:1px solid rgba(255,243,220,.35)}
.more3 h3{font-family:"Newsreader",serif;font-weight:500;font-size:22px;margin:0 0 10px}
.direct{list-style:none;margin:0;padding:0}.direct li{padding:6px 0 6px 18px;position:relative;font-size:15.5px}.direct li::before{content:"";position:absolute;left:0;top:15px;width:7px;height:7px;border-radius:50%;background:currentColor}
.qa{border-bottom:1px solid rgba(255,243,220,.3)}
.qa summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:600;font-size:15.5px;list-style:none}
.qa summary::-webkit-details-marker{display:none}.qa summary::after{content:"+";margin-left:auto;padding-left:12px;font-size:20px}.qa[open] summary::after{content:"–"}
.qa p{margin:0 0 12px;font-size:15px}
.lastmin{grid-column:1}.lastmin h3{margin-top:6px}.lastmin p{margin:0 0 10px;font-size:15px}
.lmrow{display:flex;gap:8px}.lmrow input{flex:1;min-width:0;font:inherit;font-size:16px;border-radius:999px;border:1.5px solid currentColor;background:rgba(255,255,255,.1);color:inherit;padding:10px 16px}
.lmrow input::placeholder{color:inherit;opacity:.7}
.lmrow button{border:1.5px solid currentColor;border-radius:999px;background:transparent;color:inherit;font-weight:600;padding:10px 16px;min-height:44px}
.lmok{font-size:14px}
.legal.lk{margin-top:6px}.legal.lk a{color:inherit;padding-block:12px;margin-block:-12px;display:inline-block}
.sheet .terms{font-size:14px;margin:0 0 12px}
@media (max-width:820px){.more3{grid-template-columns:1fr;gap:22px}}
'''

# ---------------- Maison Brevault ----------------
BRE_Q = [
 ('Combien de temps se garde un pot ?', 'Fermé, deux ans dans un placard. Ouvert, trois semaines au frais.'),
 ('Pourquoi 65 % de fruits ?', 'Parce qu’on goûte le fruit avant le sucre. Moins sucrée, une confiture se garde moins longtemps : c’est notre équilibre.'),
 ('Où livrez-vous, et en combien de temps ?', 'Partout en France métropolitaine, en point relais ou à domicile. Expédiée sous 48 h, puis deux à trois jours de transport. Livraison 4,90 €, offerte dès 35 €.'),
 ('Et si un pot arrive cassé ?', 'Envoyez une photo : nous renvoyons le pot, sans le renvoyer d’abord.'),
 ('Les pots livrés sont-ils consignés ?', 'Non : la consigne de 50 centimes ne vaut qu’au marché, où nous reprenons les pots.'),
 ('Comment payer ?', 'Par carte bancaire, sur une page de paiement sécurisée.'),
]
BRE_SEC = '''<section class="sec" id="cuisson" aria-labelledby="cuissonT">
  <div class="wrap">
    <h2 id="cuissonT">La prochaine cuisson, avant tout le monde.</h2>
    <p class="lead">Quatre fois par an, une saison s’ouvre à l’atelier. Deux façons de ne pas la manquer.</p>
    <div class="ways">
      <form class="way" id="alert"><h3>Être prévenu</h3><p>Un e-mail le jour où la cuisson commence. Un par saison, pas plus.</p><div class="wrow"><input type="email" id="amail" placeholder="Votre e-mail" aria-label="Votre e-mail, pour être prévenu de chaque cuisson" autocomplete="email" required><button>Me prévenir</button></div></form>
      <div class="way"><h3>La boîte des saisons</h3><p>Trois pots de la saison qui s’ouvre, chez vous quatre fois par an. 21 € l’envoi, livraison offerte aux abonnés. Payé à chaque envoi, sans engagement : on arrête en un e-mail.</p><button class="btn" id="subs" type="button">M’abonner</button></div>
    </div>
    <p class="wayok" id="wayok" role="status"></p>
    <h3 class="qah">Vos questions</h3>
    <div class="qas">''' + qa(BRE_Q) + '''</div>
  </div>
</section>
<section class="sec" id="famille">'''
BRE = [
 ('<div><b>48 h</b>Expédiée dans un colis calé, pot par pot.</div>', '<div><b>48 h</b>Expédiée dans un colis calé, pot par pot. Un pot cassé à l’arrivée est renvoyé.</div>'),
 ('<section class="sec" id="famille">', BRE_SEC),
 ('<div class="big" aria-hidden="true"></div>', '<p class="lk">' + LK + '</p>\n  <div class="big" aria-hidden="true"></div>'),
 ('<div class="tot"><span>Total</span>', '<div class="free" aria-hidden="true"><i id="freeFill"></i></div>\n  <div class="tot"><span>Total</span>'),
 ("$('#orderNote').textContent=tot&&tot<35?'Encore '+eur(35-tot)+' pour la livraison offerte.'",
  "$('#freeFill').style.width=Math.min(100,tot/35*100)+'%';$('#orderNote').textContent=tot&&tot<35?'Encore '+eur(35-tot)+' pour la livraison offerte'+(35-tot<=7.9?' : un pot de plus suffit.':' : un coffret de trois pots fait 21 €.')"),
 ('<small class="ship" id="ship" role="status">', '<p class="ingr" id="ingr"></p>\n    <small class="ship" id="ship" role="status">'),
 ("$('#txt').textContent=f.txt;", "$('#txt').textContent=f.txt;$('#ingr').textContent='Ingrédients : '+f.ing.join(' ')+' Après ouverture : au frais, trois semaines.';"),
 ("$('#notify').addEventListener('submit',",
  "$('#alert').addEventListener('submit',function(e){e.preventDefault();$('#amail').value='';$('#wayok').textContent='C’est noté. (Démonstration : rien n’est envoyé ni enregistré.)'});$('#subs').addEventListener('click',function(){$('#wayok').textContent='Démonstration : sur un vrai site, l’abonnement s’ouvrirait ici. Rien n’est enregistré.'});\n$('#notify').addEventListener('submit',"),
]
BRE += [
 ('<div><b>Offerte dès 35 €</b>Livraison en point relais ou à domicile.</div>', '<div><b>Offerte dès 35 €</b>En point relais ou à domicile ; 4,90 € en dessous.</div>'),
 ('<p id="boxNote">21 € les trois, au lieu de 23,70 €.</p>', '<p id="boxNote">21 € les trois pots, quels qu’ils soient.</p>'),
 ("c.fillText('rien d’autre.',d,204);", "c.fillText('un trait de citron.',d,204);"),
 ('Au dos : des fruits, du sucre, rien d’autre.', 'Au dos : des fruits, du sucre, un trait de citron.'),
 ("h+='<li><span>'+q+' × confiture '+f.de+f.nom+'</span><span>'+eur(q*f.prix)+'</span></li>'",
  "h+='<li><span>'+q+' × confiture '+f.de+f.nom+'</span><span class=\"qt\"><button type=\"button\" data-d=\"'+f.id+'\" aria-label=\"Retirer un pot '+f.de+f.nom+'\">−</button><button type=\"button\" data-i=\"'+f.id+'\" aria-label=\"Ajouter un pot '+f.de+f.nom+'\">+</button></span><span>'+eur(q*f.prix)+'</span></li>'"),
 ("h+='<li><span>'+boxes+' × coffret de trois pots</span><span>'+eur(boxes*21)+'</span></li>'",
  "h+='<li><span>'+boxes+' × coffret de trois pots</span><span class=\"qt\"><button type=\"button\" data-d=\"box\" aria-label=\"Retirer un coffret\">−</button></span><span>'+eur(boxes*21)+'</span></li>'"),
 ("$('#order').addEventListener('click',", "$('#cartList').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var id=b.dataset.d||b.dataset.i,dv=b.dataset.d?-1:1;if(id==='box')boxes=Math.max(0,boxes+dv);else cart[id]=Math.max(0,(cart[id]||0)+dv);renderCart()});\n$('#order').addEventListener('click',"),
 ("$('#freeFill').style.width=", "$('#order').disabled=!tot;$('#freeFill').style.width="),
]
BRE_CSS = '''
/* audit du 05/12 */
.drawer li{align-items:center}
.qt{display:flex;gap:6px;margin-left:auto}.qt button{min-width:44px;min-height:44px;border:1.5px solid var(--brown);border-radius:4px;background:transparent;font-size:20px;font-weight:700;color:var(--brown)}
#order:disabled{opacity:.45;cursor:not-allowed}
.drawer.open ~ .toast{opacity:0}
.ingr{font-size:13.5px;line-height:1.45;margin:10px 0 0;opacity:.9}
.drawer .free{height:8px;border-radius:4px;background:rgba(36,21,16,.15);overflow:hidden;margin-top:8px}
.drawer .free i{display:block;height:100%;width:0;background:var(--copper);transition:width .4s}
.ways{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:34px}
.way{border:2px solid var(--brown);border-radius:5px;padding:24px;background:#F3E6CF}
.way h3{font-weight:800;font-stretch:75%;font-size:30px;line-height:1;margin:0 0 10px;color:var(--word)}
.way p{margin:0 0 16px}
.wrow{display:flex;gap:8px;flex-wrap:wrap}.wrow input{flex:1 1 160px;min-width:0;font:inherit;font-size:16px;color:var(--brown);background:#fff;border:1.5px solid var(--brown);border-radius:4px;padding:12px}
.wrow button{border:0;border-radius:4px;background:var(--copper);color:#FFF6E6;font-weight:700;padding:12px 14px;min-height:44px}
.wayok{min-height:1.4em;font-size:15px}
.qah{font-weight:800;font-stretch:75%;font-size:34px;margin:40px 0 8px}
.qas{max-width:760px}
.qa{border-bottom:1.5px solid rgba(36,21,16,.25)}
.qa summary{cursor:pointer;min-height:48px;display:flex;align-items:center;font-weight:700;list-style:none}
.qa summary::-webkit-details-marker{display:none}.qa summary::after{content:"+";margin-left:auto;padding-left:12px;font-size:22px;color:var(--copper)}.qa[open] summary::after{content:"–"}
.qa p{margin:0 0 14px}
.foot .lk{max-width:1180px;margin:24px auto 0;font-size:14px}.foot .lk a{color:inherit;display:inline-block;padding-block:12px;margin-block:-12px}
@media (max-width:760px){.ways{grid-template-columns:1fr}}
'''

# ---------------- Cap Clair ----------------
CAP_Q = [
 ('Combien coûte l’accompagnement, en tout ?', 'La séance découverte, 60 €, déduite si vous continuez. Le parcours, 780 €, payable en trois fois. Rien d’autre.'),
 ('Est-ce finançable par le CPF ?', 'Non : ce parcours n’est pas un bilan de compétences certifié. Certains employeurs le prennent en charge : je fais alors le devis à leur nom.'),
 ('Mon employeur saura-t-il ce qu’on se dit ?', 'Je ne lui transmets rien sans votre accord, même s’il paie : il reçoit la facture, pas le contenu des séances. Le bilan écrit est à vous.'),
 ('Comment marche le remboursement ?', 'Dites-le-moi par e-mail dans les sept jours qui suivent la séance : je rembourse les 60 €, sans avoir à vous justifier. Si vous continuez, la séance est déduite du parcours.'),
 ('Et si je ne sais vraiment pas ce que je veux ?', 'C’est le cas de beaucoup de gens au départ. La première séance sert justement à trouver par où commencer.'),
 ('En visio ou au cabinet, quelle différence ?', 'Aucune : même durée, même prix. Vous pouvez changer d’une séance à l’autre.'),
]
CAP_SEC = '''<section id="questions" aria-labelledby="questionsT">
  <div class="col">
    <h2 id="questionsT">Ce qu’on me demande avant de réserver.</h2>
    <div class="qas">''' + qa(CAP_Q) + '''</div>
  </div>
</section>

<section id="creneau">'''
CAP = [
 ('<section id="creneau">', CAP_SEC),
 ('    <li><a href="#creneau">Un créneau</a></li>', '    <li><a href="#questions">Vos questions</a></li>\n    <li><a href="#creneau">Un créneau</a></li>'),
 ('<small>Séance découverte\u00a0: 60 €, déduite si vous continuez.</small>', '<small>Séance découverte : 60 €, remboursée si elle ne vous apporte rien.</small>'),
 ('Vous racontez, je vous dis si je peux vous aider. Déduite du parcours si vous continuez.</p>',
  'Vous racontez, je vous dis si je peux vous aider. Déduite du parcours si vous continuez, remboursée si elle ne vous a rien apporté.</p>'),
 ('<p>Une minute. Rien n’est enregistré.</p>', '<p>Une minute. Rien n’est enregistré, sauf si vous demandez à recevoir votre résultat.</p>'),
 ('<button class="again" id="again">Recommencer</button></div>',
  '<button class="again" id="again">Recommencer</button></div>\n        <form class="keep" id="keep"><label for="kmail">Recevoir ce résultat par e-mail, avec la fiche « Trois questions avant de bouger »</label><div class="krow"><input type="email" id="kmail" placeholder="Votre e-mail" autocomplete="email" required><button class="pill">Me l’envoyer</button></div><p id="kok" role="status"></p></form>'),
 ('<div class="acts"><a class="pill" href="#depart">Trouver mon point de départ</a><a href="#creneau">Réserver directement une séance</a></div>',
  '<div class="acts"><a class="pill" href="#depart">Trouver mon point de départ</a><a href="#creneau">Réserver directement une séance</a></div>\n    <p class="next" id="next"></p>'),
 ('<p>Maud, fondatrice de Cap Clair</p>', '<p>Maud, fondatrice de Cap Clair. Quinze ans de recrutement, 140 personnes accompagnées depuis 2019.</p>'),
 ('<p>Entreprise, personnes et avis inventés pour la démonstration. Site d’exemple conçu par Haut Parage.</p>',
  '<p>Entreprise, personnes et avis inventés pour la démonstration. Site d’exemple conçu par Haut Parage.</p>\n  <p class="lk">' + LK + '</p>'),
 ("function sum(){if(sel)$('#sum').textContent='Séance découverte, '+sel+', '+mode+'. 45 minutes, 60 €.'}",
  "function sum(){if(sel)$('#sum').textContent='Séance découverte, '+sel+', '+mode+'. 45 minutes, 60 €, remboursée si elle ne vous apporte rien.'}\n(function(){for(var i=0;i<25;i++){if(!taken[i]){var d=new Date(d0);d.setDate(d0.getDate()+Math.floor(i/5));$('#next').textContent='Prochain créneau libre : '+J[Math.floor(i/5)]+' '+d.getDate()+' '+M[d.getMonth()]+' à '+H[i%5]+'.';break}}})();\n$('#keep').addEventListener('submit',function(e){e.preventDefault();$('#kmail').value='';$('#kok').textContent='C’est noté. (Démonstration : rien n’est envoyé ni enregistré.)'});"),
]
CAP += [
 ('Trois mois, c’est court : je vous proposerais une séance par semaine.', 'Trois mois, c’est court mais tenable : les six séances, une toutes les deux semaines.'),
 ('Un an laisse le temps de tester avant de sauter : une séance toutes les deux semaines suffit.', 'Un an laisse le temps de tester avant de sauter : les six séances, puis le point un mois après.'),
 ('<button class="pill coral">Réserver ce créneau</button>', '<p class="pay">Rien à payer maintenant : les 60 € se règlent après la séance. Une confirmation part par e-mail.</p>\n      <button class="pill coral">Réserver ce créneau</button>'),
 ('<p class="avnote">Personnes, parcours et avis inventés pour la démonstration.</p>', '<p class="avnote">Chaque parcours est différent : ces récits ne sont pas une promesse de résultat. Personnes, parcours et avis inventés pour la démonstration.</p>'),
]
CAP_CSS = '''
/* audit du 05/12 */
.pay{font-size:15px;margin:6px 0 14px}
.next{margin-top:18px;font-weight:600;font-size:17px}
.keep{margin-top:26px;padding-top:22px;border-top:1.5px solid rgba(15,34,51,.14)}
.keep label{display:block;font-size:16px;margin-bottom:10px}
.krow{display:flex;gap:8px;flex-wrap:wrap}.krow input{flex:1;min-width:200px;font:inherit;font-size:16px;border:1.5px solid var(--ink);border-radius:999px;padding:12px 18px;background:#fff;color:var(--ink)}
#kok{font-size:15px;margin:10px 0 0}
.qas{margin-top:30px;border-top:2px solid var(--ink)}
.qa{border-bottom:2px solid var(--ink)}
.qa summary{cursor:pointer;min-height:56px;display:flex;align-items:center;font-family:"Gloock",serif;font-size:clamp(19px,1.8vw,23px);list-style:none;padding:8px 0}
.qa summary::-webkit-details-marker{display:none}.qa summary::after{content:"+";margin-left:auto;padding-left:16px;font-family:"Hanken",system-ui,sans-serif;font-size:26px}.qa[open] summary::after{content:"–"}
.qa p{margin:0 0 18px;max-width:40em}
footer .lk a{color:inherit;display:inline-block;padding-block:12px;margin-block:-12px}
'''

# ---------------- Atelier Ormeval ----------------
ORM_Q = [
 ('Combien de temps entre la demande et la pose ?', 'Pour un chantier courant, six semaines en tout, de la prise de cotes au réglage : la frise plus haut le montre semaine par semaine.'),
 ('Quelles essences de bois ?', 'Chêne, frêne, hêtre et noyer, de scieries de Bretagne et des Pays de la Loire. Le panneau laqué est possible pour les placards.'),
 ('La pose est-elle comprise ?', 'Oui, toujours, comme le réglage à un mois. Le prix du devis est le prix posé.'),
 ('Travaillez-vous en logement habité ?', 'Oui. Un escalier se pose en général en deux jours, et nous protégeons les sols et les murs.'),
 ('Et au-delà de 60 km ?', 'Demandez quand même : au-delà, nous ajoutons les frais de déplacement, écrits dans le devis.'),
]
ORM_RECENT = [('Escalier droit, frêne', 'Cesson-Sévigné', 'novembre'), ('Bibliothèque sur mesure', 'Rennes', 'novembre'),
 ('Placards d’entrée', 'Bruz', 'octobre'), ('Escalier quart tournant, chêne', 'Saint-Grégoire', 'octobre'),
 ('Comptoir de boulangerie', 'Fougères', 'septembre'), ('Dressing sous pente', 'Betton', 'septembre'),
 ('Escalier hélicoïdal, hêtre', 'Liffré', 'juillet'), ('Cuisine en chêne massif', 'Montfort-sur-Meu', 'juin')]
ORM_SEC = '''<section id="faq" aria-labelledby="faqT">
  <div class="wrap twoc">
    <div>
      <h2 id="faqT">Les questions qu’on nous pose.</h2>
      <div class="qas">''' + qa(ORM_Q) + '''</div>
    </div>
    <div>
      <h3 class="rch">Les derniers chantiers</h3>
      <ol class="recent">''' + ''.join('<li><b>%s</b><span>%s · %s</span></li>' % r for r in ORM_RECENT) + '''</ol>
      <p class="avnote">Chantiers inventés pour la démonstration.</p>
    </div>
  </div>
</section>

<section id="devis">'''
ORM = [
 ('<section id="devis">', ORM_SEC),
 ('<label><input type="radio" name="q" value="plus tard"><span>Plus tard, je me renseigne</span></label></div></fieldset>',
  '<label><input type="radio" name="q" value="plus tard"><span>Plus tard, je me renseigne</span></label></div></fieldset>\n        <fieldset><legend><i>4</i>Quel budget ?</legend><div class="ch">'
  '<label><input type="radio" name="b" value="moins de 5 000 €"><span>Moins de 5 000 €</span></label><label><input type="radio" name="b" value="5 000 à 10 000 €"><span>5 000 à 10 000 €</span></label><label><input type="radio" name="b" value="plus de 10 000 €"><span>Plus de 10 000 €</span></label><label><input type="radio" name="b" value="budget à définir" checked><span>Je ne sais pas encore</span></label></div></fieldset>'),
 ('<h2>Votre devis commence par trois questions.</h2>', '<h2>Votre devis commence par quatre questions.</h2>'),
 ('<li><b>Le réglage à un mois</b>Compris dans le prix.</li>',
  '<li><b>Le réglage à un mois</b>Compris dans le prix.</li>\n          <li><b>Le paiement</b>30 % à la commande, le solde à la pose.</li>\n          <li><b>L’atelier</b>Prochaine place en fabrication : mi-janvier.</li>'),
 ("q=(document.querySelector('input[name=q]:checked')||{}).value,",
  "q=(document.querySelector('input[name=q]:checked')||{}).value,bg=(document.querySelector('input[name=b]:checked')||{}).value,"),
 ("'+cp+', '+q+') partirait", "'+cp+', '+q+', '+bg+') partirait"),
 ('<p><b>Atelier Ormeval</b><br>', '<p><b>Atelier Ormeval</b>, depuis 2009<br>'),
 ('<br>Site d’exemple conçu par Haut Parage.</p>\n</footer>', '<br>Site d’exemple conçu par Haut Parage.</p>\n  <p class="lk">' + LK + '</p>\n</footer>'),
]
ORM += [
 ('<li><b>Le devis sous 48 h et le téléphone restent en bas d’écran.</b>', '<li><b>Le rappel sous deux jours et le téléphone restent en bas d’écran.</b>'),
 ("if(!/^\\d{5}$/.test(cp)){", "if(!$('#ct').value.trim()){$('#note').textContent='Indiquez un téléphone ou un e-mail : c’est par là que nous vous rappelons.';$('#ct').focus();return}\n if(!/^\\d{5}$/.test(cp)){"),
 ("partirait à l’atelier, qui vous rappellerait pour la prise de cotes. Ici, rien n’est envoyé.'", "partirait à l’atelier, qui vous rappellerait pour la prise de cotes.'+(/^35/.test(cp)?'':' Hors d’Ille-et-Vilaine, l’atelier vérifie la distance : au-delà de 60 km, des frais de déplacement s’ajoutent au devis.')+' Ici, rien n’est envoyé.'"),
]
ORM_CSS = '''
/* audit du 05/12 */
.twoc{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(28px,5vw,80px)}
.qas{border-top:2px solid var(--ink);margin-top:26px}
.qa{border-bottom:2px solid var(--ink)}
.qa summary{cursor:pointer;min-height:56px;display:flex;align-items:center;font-family:"Besley",serif;font-weight:800;font-size:20px;list-style:none;padding:8px 0}
.qa summary::-webkit-details-marker{display:none}.qa summary::after{content:"+";margin-left:auto;padding-left:16px;font-size:26px;color:var(--red)}.qa[open] summary::after{content:"–"}
.qa p{margin:0 0 18px}
.rch{font-family:"Besley",serif;font-weight:800;font-size:24px;margin:8px 0 14px}
.recent{list-style:none;margin:0;padding:0;border:2px solid var(--ink);background:#fff}
.recent li{display:flex;flex-direction:column;padding:12px 16px}.recent li+li{border-top:2px dashed var(--ink)}
.recent b{font-size:16px}.recent span{font-size:14px}
footer .lk{flex-basis:100%;margin:0;font-size:14px}footer .lk a{color:inherit;display:inline-block;padding-block:12px;margin-block:-12px}
@media (max-width:900px){.twoc{grid-template-columns:1fr}}
'''

AUDIT = {'la-sarmoise': (SAR, SAR_CSS), 'maison-brevault': (BRE, BRE_CSS), 'cap-clair': (CAP, CAP_CSS), 'atelier-ormeval': (ORM, ORM_CSS)}
for _k, (_r, _c) in list(AUDIT.items()):
    AUDIT[_k] = ([(a, re.sub(r'(\d) (\d{3})', '\\1\u00a0\\2', b.replace(' :', '\u202f:').replace(' ;', '\u202f;').replace(' ?', '\u202f?').replace(' €', '\u00a0€').replace(' %', '\u00a0%'))) for a, b in _r], _c)

MENTIONS = '''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pages légales des démonstrations — Haut Parage</title><meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg">
<style>body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-size:17px;line-height:1.6;color:#17130f;background:#fff}
main{max-width:680px;margin:0 auto;padding:56px 22px 80px}h1{font-size:34px;line-height:1.15;margin:0 0 18px}h2{font-size:22px;margin:40px 0 8px}a{color:inherit}
.back{display:inline-block;padding-block:12px}</style></head>
<body><main>
<h1>Pages légales des sites de démonstration</h1>
<p>Les entreprises présentées sur les quatre sites de démonstration sont inventées : on n’y vend rien et aucune donnée n’y est collectée. Sur le site d’un vrai client, Haut Parage rédige ces pages avec lui, à partir de sa situation, et les fait relire si besoin.</p>
<h2 id="mentions">Mentions légales</h2>
<p>Sur un vrai site : le nom de l’entreprise, son statut, son numéro SIREN, son adresse, le nom du responsable de la publication et l’hébergeur du site.</p>
<p>Ici : éditeur, Haut Parage, Corentin Lebreton, entrepreneur individuel, SIREN 890 158 892, 200 rue de la Croix Nivert, 75015 Paris, corentin@hautparage.fr. Hébergeur : GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
<h2 id="cgv">Conditions de vente</h2>
<p>Sur un vrai site : les prix, le paiement, la livraison ou l’exécution de la prestation, le droit de rétractation quand il s’applique, les garanties et la façon de réclamer.</p>
<p>Ici : rien n’est vendu, aucun paiement n’est possible.</p>
<h2 id="confidentialite">Confidentialité</h2>
<p>Sur un vrai site : les données collectées, pourquoi, combien de temps, qui les reçoit, et comment exercer ses droits.</p>
<p>Ici : les formulaires ne transmettent et n’enregistrent rien.</p>
<p><a class="back" href="https://www.hautparage.fr/">Retour à Haut Parage</a></p>
</main></body></html>
'''
