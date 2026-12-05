# Correctifs pour téléphone du 05/12/2026, demandés par Corentin (fil « Finir les démonstrations »).
# Cap Clair : sous 600 px, la grille des créneaux (5 jours côte à côte) débordait et se coupait à droite.
# On la remplace par une rangée de 5 onglets de jour (avec le nombre de créneaux libres), puis les
# heures du jour choisi sur 3 colonnes. Au-dessus de 600 px, rien ne change.
CAP_JS = '''// téléphone : un onglet par jour, puis les heures du jour choisi
(function(){var ds=$('#days'),cols=$$('.day'),started=false;J.forEach(function(j,i){var d=new Date(d0);d.setDate(d0.getDate()+i);var free=H.filter(function(h,k){return !taken[i*5+k]}).length;
 var b=document.createElement('button');b.type='button';b.setAttribute('aria-controls','week');b.innerHTML='<span class="dj">'+j.slice(0,3)+'.</span><span class="dn">'+d.getDate()+'</span><span class="dl">'+(free?free+'\\u00a0libre'+(free>1?'s':''):'complet')+'</span>';
 if(!free){var p=document.createElement('p');p.className='full';p.textContent='Complet ce jour-là : choisissez un autre jour.';cols[i].appendChild(p)}
 b.onclick=function(){$$('#days button').forEach(function(o,n){o.setAttribute('aria-pressed',n===i)});cols.forEach(function(c,n){c.classList.toggle('on',n===i)});if(started)$('#dayLive').textContent=j+' '+d.getDate()+' '+M[d.getMonth()]+' : '+(free?free+' créneau'+(free>1?'x':'')+' libre'+(free>1?'s':''):'complet')+'.'};ds.appendChild(b)});
 var first=0;for(var i=0;i<5;i++){if(taken.slice(i*5,i*5+5).indexOf(0)>=0){first=i;break}}ds.children[first].click();started=true})();
'''
CAP = [
 ('<div class="week" id="week"></div>', '<div class="days" id="days" role="group" aria-label="Jour de la séance"></div><p class="vh" id="dayLive" role="status"></p>\n    <div class="week" id="week"></div>'),
 ('function sum(){', CAP_JS + 'function sum(){'),
]
CAP_CSS = '''
/* téléphone : onglets de jour au lieu de la semaine coupée (05/12/2026) */
.days,.full{display:none}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:0}
@media (max-width:600px){
 .days{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin-top:28px}
 .days button{display:grid;justify-items:center;gap:2px;min-height:64px;padding:8px 2px;border:1.5px solid var(--ink);border-radius:12px;background:rgba(255,255,255,.6);color:inherit;font:inherit;font-size:14px;font-weight:600;line-height:1.1}
 .days .dn{font-family:"Gloock",serif;font-weight:400;font-size:24px}
 .days .dl{font-size:11.5px;font-weight:500;opacity:.8;white-space:nowrap}
 .days button[aria-pressed="true"]{background:var(--ink);color:#fff}
 .week{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:14px;overflow:visible;padding-bottom:0}
 .day{display:none}
 .day.on{display:contents}
 .day.on h3{display:none}
 .day button{margin:0;min-height:48px}
 .day.on .full{display:block;grid-column:1/-1;margin:0;font-weight:600}
}
'''
# La Sarmoise : les grandes heures « 8 h » ne se coupent pas entre le chiffre et le h.
SAR_CSS = '\n.hr{white-space:nowrap}\n'
TEL = {'cap-clair': (CAP, CAP_CSS), 'la-sarmoise': ([], SAR_CSS)}
