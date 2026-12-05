# Assemble la page Maison Brévault, version 3 : premier écran de l'essai validé le 02/12/2026 + sections de la V2 (inchangées).
import re, os, shutil
ROOT='/home/claude/demos'; G=ROOT+'/gen/b2v3'; OLD=ROOT+'/b2-v2-archive/index.html'; OUT=ROOT+'/b2'
rd=lambda p: open(p,encoding='utf-8').read()
v2=rd(OLD)
def once(h,a,b):
    assert h.count(a)==1,(h.count(a),a[:70]); return h.replace(a,b)
i=v2.index('<main>'); j=v2.index('<script>',i)
body=v2[i:j]
# le coffret : une photo de la boîte, trois pots qui tombent dedans, le devant de la boîte par-dessus
a=body.index('<div class="box" id="box"'); b=body.index('<div>',a)
box='''<div class="box" id="box" role="group" aria-label="Votre coffret">
        <div class="bx">
          <img class="bl" src="img/coffret.webp" srcset="img/coffret-s.webp 880w, img/coffret.webp 1320w" sizes="(max-width:920px) 100vw, 920px" alt="Un coffret en carton kraft ouvert, garni de frisure de papier, sur la table de l’atelier, devant la bassine en cuivre." loading="lazy" width="1320" height="880">
          <img class="bl bj" alt=""><img class="bl bj" alt=""><img class="bl bj" alt="">
          <img class="bl" src="img/coffret-devant.webp" alt="" loading="lazy" width="1320" height="880">
          <button class="slot" type="button" aria-label="Emplacement 1, vide"></button>
          <button class="slot" type="button" aria-label="Emplacement 2, vide"></button>
          <button class="slot" type="button" aria-label="Emplacement 3, vide"></button>
        </div>
      </div>
      '''
body=body[:a]+box+body[b:]
body=once(body,'<div class="big" aria-hidden="true">Brévault</div>','<div class="big" aria-hidden="true"></div>')
body=once(body,'<button class="btn" id="boxAdd" disabled>','<button class="btn" id="boxAdd" type="button" disabled>')
body=once(body,'<button class="btn" id="barAdd">','<button class="btn" id="barAdd" type="button">')
body=once(body,'<button id="cartClose">','<button id="cartClose" type="button">')
body=once(body,'<button class="btn" id="order">','<button class="btn" id="order" type="button">')
body=once(body,'<aside class="drawer" id="drawer" role="dialog" aria-label="Votre panier" aria-hidden="true">','<div class="drawer" id="drawer" role="dialog" aria-label="Votre panier" aria-hidden="true">')
body=once(body,'</aside>','</div>')
body=once(body,'<section class="sec" style="padding-top:0">','<section class="sec" style="padding-top:0" aria-label="Livraison et consigne">')
for n,w,big in [('fab-1',720,1200),('fab-2',720,1200),('fab-3',760,1400)]:
    body=once(body,'<img src="img/%s.webp"'%n,'<img src="img/%s.webp" srcset="img/%s-s.webp %dw, img/%s.webp %dw" sizes="(max-width:860px) 92vw, 46vw"'%(n,n,w,n,big))
body=once(body,'<img class="now" src="img/famille.webp"','<img class="now" src="img/famille.webp" srcset="img/famille-s.webp 800w, img/famille.webp 1400w" sizes="(max-width:860px) 92vw, 50vw"')
geo=__import__('json').load(open(ROOT+'/gen/coffret_geo.json'))
slots=''.join('.slot:nth-of-type(%d){left:%.2f%%;width:%.2f%%}'%(k+1,(s['L']-8)/13.20,(s['R']-s['L']+16)/13.20) for k,s in enumerate(geo['slots']))
css=rd(G+'/style.css').replace('.slot::before{','%s\n.slot::before{'%slots,1)
head='''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Maison Brévault — démonstration boutique en ligne (version 3)</title>
<link rel="preload" as="image" href="img/champ-fraise.webp" media="(min-width:761px)">
<link rel="preload" as="image" href="img/champ-fraise-s.webp" media="(max-width:760px)">
<link rel="preload" as="font" type="font/woff2" href="fonts/bricolage.woff2" crossorigin>
<style>
'''+css+'''</style>
</head>
<body>
'''
html=head+rd(G+'/hero.html')+'\n'+body+'<script>\n'+rd(G+'/app.js')+'</script>\n'+rd(G+'/dialog.html')+'</body>\n</html>\n'
os.makedirs(OUT+'/img',exist_ok=True)
open(OUT+'/index.html','w',encoding='utf-8').write(html)
print('page',len(html),'octets')
