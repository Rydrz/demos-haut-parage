# Calque Haut Parage commun aux quatre demos : bouton dans le bandeau + panneau "Pourquoi ce site est fait ainsi"
import re
CSS = """
/* ---- calque Haut Parage (hors du site fictif) ---- */
.hpb{font:inherit;color:inherit;background:none;border:0;padding:0 0 0 .5em;text-decoration:underline;text-underline-offset:3px;cursor:pointer;white-space:nowrap}
.hpb:hover{text-decoration-thickness:2px}
.demo .hps{display:none}
@media (max-width:760px){.demo .hpl{display:none}.demo .hps{display:inline}}
.hp{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-size:16px;line-height:1.5;color:#17130f;background:#fff;border:0;border-radius:6px;padding:0;width:min(600px,calc(100vw - 28px));max-height:calc(100vh - 28px);max-height:calc(100dvh - 28px);overflow:auto;box-shadow:0 30px 80px rgba(0,0,0,.35);text-align:left;letter-spacing:0}
.hp::backdrop{background:rgba(12,12,12,.6)}
.hp .hpi{padding:30px clamp(20px,5vw,40px) 34px}
.hp .hpx{position:sticky;top:0;float:right;margin:12px 12px 0 0;font:inherit;font-size:14px;color:#17130f;background:#fff;border:1px solid #17130f;border-radius:999px;padding:6px 14px;cursor:pointer}
.hp .hpx:hover{background:#17130f;color:#fff}
.hp .hpk{margin:0 0 6px;font-size:14px;color:#5b534b}
.hp h2{font-family:inherit;font-size:clamp(24px,4.4vw,30px);line-height:1.15;font-weight:700;letter-spacing:-.01em;margin:0 0 14px;color:#17130f;text-transform:none}
.hp .hpo{margin:0 0 22px;padding:12px 14px;background:#f3f1ec;border-left:3px solid #17130f;max-width:none}
.hp ul{list-style:none;margin:0;padding:0}
.hp li{padding:14px 0;border-top:1px solid #dcd7ce;font-size:16px;line-height:1.5}
.hp li b{display:block;font-weight:700;margin-bottom:2px}
.hp .hpn{margin:18px 0 0;font-size:14px;color:#5b534b;max-width:none}
.hp :focus-visible{outline:3px solid #17130f;outline-offset:2px}
"""
JS = """<script>(function(){var d=document.getElementById('hp'),b=document.getElementById('hpB');if(!d||!b)return;b.addEventListener('click',function(e){e.stopPropagation();if(d.showModal)d.showModal();else d.setAttribute('open','')});d.addEventListener('click',function(e){if(e.target===d)d.close()})})();</script>"""
def dialog(objective, choices, note):
    lis=''.join('<li><b>%s</b>%s</li>'%(a,b) for a,b in choices)
    return ('<dialog class="hp" id="hp" aria-labelledby="hpT"><form method="dialog"><button class="hpx">Fermer</button></form>'
            '<div class="hpi"><p class="hpk">Note de Haut Parage, qui a conçu cette démonstration</p><h2 id="hpT">Pourquoi ce site est fait ainsi</h2>'
            '<p class="hpo"><b>L’objectif&nbsp;:</b> %s</p><ul>%s</ul><p class="hpn">%s</p></div></dialog>'%(objective,lis,note))+JS
def inject(html, ribbon_inner, objective, choices, note):
    n=len(re.findall(r'<div class="demo">.*?</div>',html,flags=re.S)); assert n==1,n
    html=re.sub(r'<div class="demo">.*?</div>',lambda m:'<div class="demo">'+ribbon_inner+'</div>',html,count=1,flags=re.S)
    i=html.index('</style>'); html=html[:i]+CSS+html[i:]
    j=html.rindex('</body>'); html=html[:j]+dialog(objective,choices,note)+'\n'+html[j:]
    return html
NOTE='Chaque site part de son objectif, puis du métier. Rien n’est repris d’un client à l’autre.'
BTN='<button class="hpb" id="hpB" type="button">Les choix de ce site</button>'
def rep(html, old, new, count=1):
    assert html.count(old)>=1, 'introuvable: '+old[:60]
    if count==1: assert html.count(old)==1, 'ambigu (%d): %s'%(html.count(old),old[:60])
    return html.replace(old,new)

def settitle(html,t):
    return re.sub(r'<title>.*?</title>',lambda m:'<title>'+t+'</title>',html,count=1,flags=re.S)
