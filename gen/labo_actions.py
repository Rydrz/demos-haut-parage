# Variantes d'essai : bouton d'action propre à chaque démonstration (ne touche pas aux sources).
import sys; sys.path.insert(0,'/home/claude/demos/gen')
from hp import rep
# --- La Sarmoise : la plaque de la maison, au vert de ses volets ---
h=open('/home/claude/demos/b1/index.html',encoding='utf-8').read()
h=rep(h,'--acc:#F4B92F;--acc-ink:#2A2206;--orb:#F4B92F;','--acc:#2F5B4A;--acc-ink:#F4F7EC;--orb:#F4B92F;')
h=rep(h,'.go{border:0;border-radius:999px;background:var(--acc);color:var(--acc-ink);font-weight:700;padding:13px 22px;transition:background-color .6s,color .6s,transform .15s;white-space:nowrap}',
        '.go{border:0;border-radius:7px;background:var(--acc);color:var(--acc-ink);font-weight:700;padding:15px 24px;box-shadow:inset 0 0 0 3px var(--acc),inset 0 0 0 4.5px var(--acc-ink);transition:background-color .6s,color .6s,box-shadow .6s,transform .15s;white-space:nowrap}')
h=rep(h,'.mgo{display:block;border:0;border-radius:999px;background:var(--acc);color:var(--acc-ink);font-weight:700;padding:13px 20px;transition:background-color .6s,color .6s}',
        '.mgo{display:block;border:0;border-radius:7px;background:var(--acc);color:var(--acc-ink);font-weight:700;padding:15px 22px;box-shadow:inset 0 0 0 3px var(--acc),inset 0 0 0 4.5px var(--acc-ink);transition:background-color .6s,color .6s,box-shadow .6s}')
open('/home/claude/demos/b1/labo-action.html','w',encoding='utf-8').write(h)
# --- Atelier Ormeval : l'étiquette de cote, trait rouge du menuisier ---
h=open('/home/claude/demos/b4/index.html',encoding='utf-8').read()
h=rep(h,'.btn{display:inline-block;background:var(--yellow);color:var(--ink);border:2px solid var(--ink);font-weight:800;padding:14px 22px;text-decoration:none;box-shadow:5px 5px 0 var(--ink);transition:transform .12s,box-shadow .12s}\n.btn:hover{transform:translate(2px,2px);box-shadow:3px 3px 0 var(--ink)}\n.btn:active{transform:translate(5px,5px);box-shadow:none}',
 '.btn{position:relative;display:inline-block;background:#fff;color:var(--ink);border:2px solid var(--ink);font:inherit;font-weight:800;padding:13px 30px 21px;text-decoration:none;cursor:pointer;transition:background-color .15s,color .15s}\n'
 '.btn::before{content:"";position:absolute;left:14px;right:14px;bottom:11px;height:2px;background:var(--red);transition:left .18s,right .18s,background-color .15s}\n'
 '.btn::after{content:"";position:absolute;left:10px;right:10px;bottom:6px;height:12px;background:linear-gradient(115deg,transparent calc(50% - 1.2px),var(--red) calc(50% - 1.2px),var(--red) calc(50% + 1.2px),transparent calc(50% + 1.2px)) left/9px 100% no-repeat,linear-gradient(115deg,transparent calc(50% - 1.2px),var(--red) calc(50% - 1.2px),var(--red) calc(50% + 1.2px),transparent calc(50% + 1.2px)) right/9px 100% no-repeat;transition:left .18s,right .18s}\n'
 '.btn:hover{background:var(--red);color:#fff}\n.btn:hover::before{left:9px;right:9px;background:#fff}\n.btn:hover::after{left:5px;right:5px;filter:brightness(0) invert(1)}\n.btn:active{transform:translateY(1px)}')
h=rep(h,'.dock a{display:block;border:2px solid var(--ink);padding:11px 16px;font-weight:800;text-decoration:none;background:var(--yellow)}','.dock a{display:block;border:2px solid var(--ink);padding:11px 16px;font-weight:800;text-decoration:none;background:var(--red);color:#fff}')
h=rep(h,'.dock a+a{background:var(--dust);border-left:0}','.dock a+a{background:var(--dust);color:var(--ink);border-left:0}')
open('/home/claude/demos/b4/labo-action.html','w',encoding='utf-8').write(h)
print('ok')
