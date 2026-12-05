# Onglet « Banque d'idées » du cockpit : liste des remplacements (mêmes textes envoyés à l'artefact et appliqués à la copie locale).
CSS = """/* Banque d'idées */
.idea{border:1px solid var(--line);border-left:4px solid var(--muted);border-radius:8px;background:var(--bg);padding:14px;display:flex;flex-direction:column;gap:10px;min-width:0}
.idea-g{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(240px,1fr);gap:16px;align-items:start}
@media (max-width:860px){.idea-g{grid-template-columns:1fr}}
.idea-dl{margin:0;display:grid;gap:9px;font-size:14px}
.idea-dl dt{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.03em}
.idea-dl dd{margin:2px 0 0;max-width:72ch;white-space:pre-wrap}
.idea-side{display:flex;flex-direction:column;gap:8px;align-items:flex-start}
.avis{border:1px solid var(--line);border-radius:8px;background:var(--panel);padding:10px 12px;margin:0;display:flex;flex-direction:column;gap:7px;width:100%;min-width:0}
.avis legend{font-family:var(--f-display);font-size:14px;font-weight:600;padding:0 4px}
"""
SECTION = """<!-- IDEES -->
<section class="view" id="v-idees">
  <div class="grid g-kpi" id="ideaKpis"></div>
  <div class="card">
    <div class="card-h"><h2>Banque d'idées de création</h2>
      <div class="tools"><select id="f_ietat" aria-label="Filtrer par état"><option value="">Tous les états</option><option value="a_juger">À juger par toi</option><option value="testee">Testées</option><option value="retenue">Retenues</option><option value="imaginee">Imaginées, à tester</option><option value="reperee">Repérées</option><option value="prise">Prises par un site</option><option value="ecartee">Écartées</option></select><select id="f_imetier" aria-label="Filtrer par métier"></select></div></div>
    <p class="small muted">Chaque idée dit d'où elle vient et pourquoi elle sert l'objectif du site. Coche ton avis et écris pourquoi : l'atelier le relit avant chaque création. Une idée que tu refuses est écartée. Une idée utilisée par un site est « prise » : elle ne sert pas à la création suivante.</p>
    <div id="ideaList" class="grid" style="gap:14px"></div>
  </div>
</section>

"""
JS = """/* ---------- Banque d'idées ---------- */
const ID_ETATS=[["testee","Testée","p-acc"],["retenue","Retenue","p-good"],["imaginee","Imaginée, à tester","p-warn"],["reperee","Repérée","p-mut"],["prise","Prise par un site","p-mut"],["ecartee","Écartée","p-bad"]];
const idEtat=k=>ID_ETATS.find(e=>e[0]===k)||ID_ETATS[3];
const aJuger=i=>!i.avis&&(i.etat==="testee"||i.etat==="retenue");
function ideaCard(i){
 const et=idEtat(i.etat),u=safeUrl(i.essai),src=safeUrl(i.source);
 const row=(l,v)=>v?`<div><dt>${l}</dt><dd>${esc(v)}</dd></div>`:"";
 return `<article class="idea ${i.avis==="oui"?"s-good":i.avis==="non"?"s-bad":aJuger(i)?"s-acc":""}">
  <div class="card-h"><h3>${esc(i.title||"Idée sans titre")}</h3><span class="pill ${et[2]}">${et[1]}</span>${i.metier?`<span class="pill p-mut">${esc(i.metier)}</span>`:""}${i.prisePar?`<span class="small muted">Utilisée par ${esc(i.prisePar)}</span>`:""}</div>
  <div class="idea-g"><dl class="idea-dl">${row("Ce que c'est",i.quoi)}${row("D'où vient l'idée",i.inspiration)}${row("Pourquoi elle sert l'objectif",i.raisonnement)}${row("Essai et contrôle",[i.poids,i.controle].filter(Boolean).join(" "))}</dl>
  <div class="idea-side"><div class="tools">${u?`<a class="btn sm" href="${esc(u)}" target="_blank" rel="noopener">Voir l'essai</a>`:""}${src?`<a class="btn sm" href="${esc(src)}" target="_blank" rel="noopener">Voir la source</a>`:""}</div>
   <fieldset class="avis"><legend>Ton avis</legend>
    <label class="chk"><input type="checkbox" data-avis="${esc(i.id)}" value="oui"${i.avis==="oui"?" checked":""}><span>Je valide cette idée</span></label>
    <label class="chk"><input type="checkbox" data-avis="${esc(i.id)}" value="non"${i.avis==="non"?" checked":""}><span>Je ne la valide pas</span></label>
    <label class="f">Pourquoi c'est bien, ou ce qui ne va pas<textarea data-avistxt="${esc(i.id)}" rows="2">${esc(i.avisTexte||"")}</textarea></label>
    ${i.avisDate?`<span class="small muted">Avis du ${fr(i.avisDate)}</span>`:""}</fieldset></div></div></article>`;
}
function renderIdees(){
 const ae=document.activeElement;if(ae&&ae.dataset&&ae.dataset.avistxt){renderIdees.later=1;return;}
 const fe=$("#f_ietat"),fm=$("#f_imetier"),L=S.idees,cm=fm.value;
 const mets=[...new Set(L.map(i=>i.metier).filter(Boolean))].sort();
 fm.innerHTML=`<option value="">Tous les métiers</option>`+mets.map(m=>`<option>${esc(m)}</option>`).join("");fm.value=mets.includes(cm)?cm:"";
 const n=k=>L.filter(i=>i.etat===k).length;
 $("#ideaKpis").innerHTML=kpi("À juger par toi",L.filter(aJuger).length,"testées ou retenues, sans ton avis")+kpi("Validées par toi",L.filter(i=>i.avis==="oui").length,L.filter(i=>i.avis==="non").length+" refusée(s)")+kpi("À tester",n("imaginee")+n("reperee"),n("imaginee")+" imaginée(s), "+n("reperee")+" repérée(s)")+kpi("Déjà prises",n("prise"),"elles ne servent plus ailleurs");
 const ord=i=>aJuger(i)?0:({testee:1,retenue:1,imaginee:2,reperee:3,prise:4,ecartee:5})[i.etat]??3;
 const list=L.filter(i=>(!fe.value||(fe.value==="a_juger"?aJuger(i):i.etat===fe.value))&&(!fm.value||i.metier===fm.value)).sort((a,b)=>ord(a)-ord(b)||String(b.updated||"").localeCompare(String(a.updated||""))||String(a.title||"").localeCompare(String(b.title||"")));
 $("#ideaList").innerHTML=list.map(ideaCard).join("")||`<p class="empty">Aucune idée ici pour l'instant. L'atelier en ajoute à chaque séance.</p>`;
}
document.addEventListener("focusout",e=>{const t=e.target;if(t&&t.dataset&&t.dataset.avistxt&&renderIdees.later){renderIdees.later=0;setTimeout(renderIdees,0);}});

"""
EDITS = [
 (".seo-prof dd{margin:0}\n</style>", ".seo-prof dd{margin:0}\n"+CSS+"</style>"),
 ('<a href="#agents" data-v="agents">Agents &amp; tâches</a>', '<a href="#agents" data-v="agents">Agents &amp; tâches</a>\n      <a href="#idees" data-v="idees">Banque d\'idées</a>'),
 ("<!-- CONNAISSANCE -->", SECTION+"<!-- CONNAISSANCE -->"),
 ('const COLS=["prospects","clients","finance","tasks","agents","kb","journal","partners"];', 'const COLS=["prospects","clients","finance","tasks","agents","kb","journal","partners","idees"];'),
 ("const S={prospects:[],clients:[],finance:[],tasks:[],agents:[],kb:[],journal:[],partners:[],settings:{...DEF_SETTINGS}};", "const S={prospects:[],clients:[],finance:[],tasks:[],agents:[],kb:[],journal:[],partners:[],idees:[],settings:{...DEF_SETTINGS}};"),
 ("renderAgents();renderKb();renderSystem();\n}", "renderAgents();renderKb();renderSystem();renderIdees();\n}"),
 (' S.tasks.filter(t=>t.status==="review").forEach(t=>it.push({o:0,pill:["p-warn","À valider"],open:"task:"+t.id,t:t.title,s:agentName(t.agent)+(refLabel(t.ref)?" · "+refLabel(t.ref):"")}));',
  ' S.tasks.filter(t=>t.status==="review").forEach(t=>it.push({o:0,pill:["p-warn","À valider"],open:"task:"+t.id,t:t.title,s:agentName(t.agent)+(refLabel(t.ref)?" · "+refLabel(t.ref):"")}));\n {const nj=S.idees.filter(aJuger).length;if(nj)it.push({o:1,pill:["p-acc","Ton avis"],href:"#idees",t:nj+" idée"+(nj>1?"s":"")+" de création à juger",s:"Banque d\'idées : coche ton avis et dis pourquoi"});}'),
 ('const VIEWS=["cockpit","prospects","clients","finances","partenariats","referencement","agents","connaissance","systeme"];', JS+'const VIEWS=["cockpit","prospects","clients","finances","partenariats","referencement","agents","idees","connaissance","systeme"];'),
 (' if(t.id==="f_pcat"){renderPartners();return;}',
  ' if(t.id==="f_pcat"){renderPartners();return;}\n if(t.id==="f_ietat"||t.id==="f_imetier"){renderIdees();return;}\n if(t.dataset.avis){const i=S.idees.find(x=>x.id===t.dataset.avis);if(i){const v=t.checked?t.value:"";const n={...i,avis:v,avisDate:v?today():""};if(v==="non"){if(i.etat!=="ecartee")n.etatAvant=i.etat;n.etat="ecartee";}else{if(i.etat==="ecartee"&&i.etatAvant)n.etat=i.etatAvant;if(v==="oui"&&n.etat==="testee")n.etat="retenue";}put("idees",n);toast(v==="oui"?"Idée validée.":v==="non"?"Idée refusée : elle est écartée.":"Avis retiré.");}return;}\n if(t.dataset.avistxt){const i=S.idees.find(x=>x.id===t.dataset.avistxt);if(i&&(i.avisTexte||"")!==t.value.trim())put("idees",{...i,avisTexte:t.value.trim(),avisDate:i.avisDate||today()});return;}'),
]
if __name__=='__main__':
    import json
    h=open('avant.html',encoding='utf-8').read()
    for a,b in EDITS:
        assert h.count(a)==1,(h.count(a),a[:60]); h=h.replace(a,b)
    open('index.html','w',encoding='utf-8').write(h)
    json.dump([{'old_text':a,'new_text':b} for a,b in EDITS],open('edits.json','w',encoding='utf-8'),ensure_ascii=False)
    print('ok',len(h),'octets ; remplacements',len(EDITS),'; total ancien texte',sum(len(a) for a,_ in EDITS))
