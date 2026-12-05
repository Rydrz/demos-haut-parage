(function(){
'use strict';
var $=function(s){return document.querySelector(s)},all=function(s){return [].slice.call(document.querySelectorAll(s))};
var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var SMALL=window.matchMedia('(max-width:760px)');
var NB=' ',TWO=Math.PI*2;
var eur=function(n){return n.toFixed(2).replace('.',',').replace(',00','')+NB+'€'};
var IW=1320,IH=880;                        /* repère des mesures prises sur les photos */
var TW=2400,TH=556;                        /* étiquette déroulée : un tour complet */
var INK='#241510';
var F=[
 {id:'fraise',nom:'fraise',Nom:'Fraise',de:'de ',lieu:'Le champ',ou:'Au bord du champ, fin juin',prix:7.9,stock:41,mois:[4,5],
  alt:'Un pot de confiture de fraise posé sur une caisse en bois, au bord d’un champ de fraisiers, dans la lumière du soir.',
  txt:'Fraises de plein champ, cueillies mûres, cuites le jour même.',
  ink:'#A01228',ing:['Fraises de plein champ 65 %,','sucre de canne, jus de citron.'],
  g:{cx:657.0,R:187.0,t0:315.7,ts:7.2,b0:574.3,bs:18.6},t:{bg:'#D62440',fg:'#FFF4E6',word:'#BD1734',jam:'#9E0B22'}},
 {id:'abricot',nom:'abricot',Nom:'Abricot',de:'d’',lieu:'Le verger',ou:'Sous les abricotiers, mi-juillet',prix:7.9,stock:12,mois:[6,7],
  alt:'Un pot de confiture d’abricot posé sur une vieille caisse, à côté d’abricots ouverts, sous les branches du verger.',
  txt:'Abricots bien mûrs, avec quelques amandes du noyau pour le parfum.',
  ink:'#B4560F',ing:['Abricots 65 %, sucre de canne,','amandes du noyau, jus de citron.'],
  g:{cx:673.5,R:181.5,t0:331.9,ts:1.9,b0:574.6,bs:12.5},t:{bg:'#FFB534',fg:'#3A1C00',word:'#F59A0C',jam:'#D05A00'}},
 {id:'mure',nom:'mûre',Nom:'Mûre',de:'de ',lieu:'Le chemin',ou:'Au bord du chemin creux, fin août',prix:8.4,stock:0,retour:'fin août',mois:[7,8],
  alt:'Un pot de confiture de mûre posé sur un muret de pierre, au bord d’un chemin creux bordé de ronces chargées de mûres.',
  txt:'Mûres sauvages ramassées en bord de chemin, passées au tamis.',
  ink:'#3A1242',ing:['Mûres sauvages 65 %,','sucre de canne, jus de citron.'],
  g:{cx:657.5,R:187.5,t0:315.8,ts:5.4,b0:574.9,bs:17.1},t:{bg:'#3F1A5C',fg:'#F6ECFF',word:'#54277A',jam:'#2A0F40'}},
 {id:'rhubarbe',nom:'rhubarbe',Nom:'Rhubarbe',de:'de ',lieu:'Le potager',ou:'Au bord du potager, en mai',prix:7.4,stock:27,mois:[3,4,5],
  alt:'Un pot de confiture de rhubarbe posé sur une planche, entre des tiges de rhubarbe coupées et un couteau, au bord du potager.',
  txt:'Rhubarbe du jardin, à peine sucrée, encore un peu acidulée.',
  ink:'#5E6A1E',ing:['Rhubarbe du jardin 65 %,','sucre de canne, jus de citron.'],
  g:{cx:652.0,R:204.0,t0:333.3,ts:4.5,b0:568.5,bs:17.3},t:{bg:'#CFE8B0',fg:'#1E3A17',word:'#B5D990',jam:'#9A8F33'}}
];
var cur=0,phi=0,target=0,raf=0,ready=false,tex=document.createElement('canvas');
tex.width=TW;tex.height=TH;
var cv=$('#lab'),cx=cv.getContext('2d'),grab=$('#grab'),scene=$('#scene'),root=document.documentElement;
var BOX={x:0,y:0,w:10,h:10};               /* zone de l'étiquette, recalculée par parfum */
function setBox(g){BOX={x:Math.floor(g.cx-g.R-8),y:Math.floor(g.t0-12),w:Math.ceil(g.R*2+16),h:Math.ceil(g.b0+Math.max(g.bs,0)-g.t0+26)}}

/* --- l'étiquette déroulée : face à TW/2, dos à 0 (et TW), un label sur chaque côté --- */
function tracked(c,str,x,y,sp){var w=0,i;for(i=0;i<str.length;i++)w+=c.measureText(str[i]).width+sp;w-=sp;var p=x-w/2;c.textAlign='left';for(i=0;i<str.length;i++){c.fillText(str[i],p,y);p+=c.measureText(str[i]).width+sp}c.textAlign='center'}
function sealBio(c,x,y,r){c.save();c.translate(x,y);c.lineWidth=r*.07;c.strokeStyle=INK;c.fillStyle=INK;c.beginPath();c.arc(0,0,r,0,7);c.stroke();c.setLineDash([r*.05,r*.09]);c.lineWidth=r*.035;c.beginPath();c.arc(0,0,r*.82,0,7);c.stroke();c.setLineDash([]);
 c.lineWidth=r*.08;c.lineCap='round';c.beginPath();c.moveTo(0,r*.42);c.lineTo(0,-r*.18);c.stroke();
 c.beginPath();c.moveTo(0,-r*.04);c.bezierCurveTo(-r*.3,-r*.02,-r*.4,-r*.2,-r*.4,-r*.4);c.bezierCurveTo(-r*.17,-r*.42,0,-r*.3,0,-r*.04);c.fill();
 c.lineWidth=r*.065;c.beginPath();c.moveTo(0,-r*.18);c.bezierCurveTo(r*.28,-r*.16,r*.38,-r*.33,r*.38,-r*.53);c.bezierCurveTo(r*.15,-r*.55,0,-r*.43,0,-r*.18);c.stroke();
 c.font='800 '+(r*.3)+'px "Bricolage"';c.textAlign='center';tracked(c,'BIO',0,r*.74,r*.06);c.restore()}
function sealKm(c,x,y,r,col){c.save();c.translate(x,y);c.strokeStyle=INK;c.fillStyle=INK;c.lineWidth=r*.07;c.lineJoin='round';
 var w=r*.5;c.beginPath();c.moveTo(-w,r*.86);c.lineTo(-w,-r*.26);c.arc(0,-r*.26,w,Math.PI,0);c.lineTo(w,r*.86);c.closePath();c.stroke();
 c.save();c.fillStyle=col;c.beginPath();c.moveTo(-w*.94,-r*.2);c.arc(0,-r*.26,w*.94,Math.PI,0);c.lineTo(w*.94,-r*.2);c.closePath();c.fill();c.restore();
 c.font='800 '+(r*.48)+'px "Bricolage"';c.textAlign='center';c.fillText('12',0,r*.38);c.font='600 '+(r*.24)+'px "Bricolage"';tracked(c,'KM',0,r*.68,r*.03);
 c.lineCap='round';c.beginPath();c.moveTo(-r*.72,r*.86);c.lineTo(r*.72,r*.86);c.stroke();c.restore()}
function drawTex(f){var c=tex.getContext('2d');c.clearRect(0,0,TW,TH);c.textBaseline='alphabetic';c.textAlign='center';
 function dos(d){c.fillStyle=INK;c.font='700 46px "Bricolage"';c.fillText('Des fruits, du sucre,',d,150);c.fillText('rien d’autre.',d,204);
  c.font='400 26px "Bricolage"';c.fillText(f.ing[0],d,278);c.fillText(f.ing[1],d,314);
  c.fillRect(d-66,352,132,2.5);
  c.font='400 24px "Bricolage"';c.fillText('Bassine n° 0412 · douze pots à la fois',d,402);
  c.font='500 24px "Bricolage"';c.fillText('À conserver au frais après ouverture.',d,442)}
 var m=TW/2;c.fillStyle=INK;c.font='600 27px "Bricolage"';tracked(c,'MAISON BRÉVAULT',m,112,7.5);
  c.fillStyle=f.ink;c.font='condensed 800 208px "Bricolage"';c.fillText(f.Nom,m,318);
  c.fillStyle=INK;c.font='500 33px "Bricolage"';c.fillText('confiture extra · 250 g',m,388);
  c.fillRect(m-66,420,132,2.5);
  c.font='400 25px "Bricolage"';c.fillText('cuite au chaudron de cuivre',m,468);
 dos(0);dos(TW);                      /* le dos est à cheval sur le raccord */
 sealBio(c,TW*.75,TH*.5,104);
 sealKm(c,TW*.25,TH*.5+4,112,'#9A4A1C')}

/* --- projection de l'étiquette sur le cylindre du pot --- */
function place(){var f=F[cur];setBox(f.g);cv.style.left=(BOX.x/IW*100)+'%';cv.style.top=(BOX.y/IH*100)+'%';cv.style.width=(BOX.w/IW*100)+'%';cv.style.height=(BOX.h/IH*100)+'%';
 grab.style.left=((f.g.cx-f.g.R-14)/IW*100)+'%';grab.style.width=((f.g.R*2+28)/IW*100)+'%';grab.style.top=(130/IH*100)+'%';grab.style.height=(620/IH*100)+'%';
 var r=scene.getBoundingClientRect(),k=(r.width/IW)*(window.devicePixelRatio||1);k=Math.max(.6,Math.min(k,3.2));
 var w=Math.round(BOX.w*k),h=Math.round(BOX.h*k);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}render()}
function render(){if(!ready)return;var g=F[cur].g,W=cv.width,k=W/BOX.w,i,X,u,th,ct,a,sx,sw,y0,y1;
 cx.clearRect(0,0,W,cv.height);cx.imageSmoothingQuality='high';
 for(i=0;i<W;i++){X=BOX.x+(i+.5)/k;u=(X-g.cx)/g.R;if(u<=-.995||u>=.995)continue;th=Math.asin(u);ct=Math.cos(th);
  a=((th-phi)/TWO)%1;if(a<0)a+=1;sx=((a+.5)%1)*TW;sw=TW/TWO/(g.R*ct)/k;if(sw>40)sw=40;
  y0=(g.t0+g.ts*ct-BOX.y)*k;y1=(g.b0+g.bs*ct-BOX.y)*k;
  cx.globalAlpha=Math.min(1,ct*2.6);
  if(sx+sw<=TW)cx.drawImage(tex,sx,0,sw,TH,i,y0,1,y1-y0);else cx.drawImage(tex,sx-TW<0?0:sx-TW,0,sw,TH,i,y0,1,y1-y0)}
 cx.globalAlpha=1}
/* durée fixe : un appareil lent dessine moins d'images, il ne tourne pas plus longtemps */
function go(t,dur){var from=phi,t0=0;target=t;dur=RM?0:(dur||600);if(raf)cancelAnimationFrame(raf);
 raf=requestAnimationFrame(function step(now){if(!t0)t0=now;var k=dur?Math.min(1,(now-t0)/dur):1,e=1-Math.pow(1-k,3);phi=from+(target-from)*e;render();if(k<1)raf=requestAnimationFrame(step);else{raf=0;phi=target;back()}})}

/* --- tourner le pot : doigt, souris, flèches, bouton --- */
var drag=null;
function back(){var n=((phi%TWO)+TWO)%TWO,dos=n>Math.PI/2&&n<Math.PI*1.5,deg=Math.round(n*180/Math.PI)%360,cote=(deg>50&&deg<130)||(deg>230&&deg<310);
 $('#turn').setAttribute('aria-pressed',dos?'true':'false');$('#turnT').textContent=dos?'Revoir la face':'Retourner le pot';
 grab.setAttribute('aria-valuenow',deg);grab.setAttribute('aria-valuetext',cote?'Côté du pot : un label':dos?'Dos du pot : la composition':'Face du pot : le nom')}
grab.addEventListener('pointerdown',function(e){drag={x:e.clientX,p:phi};if(grab.setPointerCapture)grab.setPointerCapture(e.pointerId)});
grab.addEventListener('pointermove',function(e){if(!drag)return;var r=scene.getBoundingClientRect(),R=F[cur].g.R*r.width/IW;phi=target=drag.p+(e.clientX-drag.x)/R;render()});
function up(){if(!drag)return;drag=null;back()}
grab.addEventListener('pointerup',up);grab.addEventListener('pointercancel',up);
grab.addEventListener('keydown',function(e){var k=e.key,s=Math.PI/8;
 if(k==='ArrowLeft'||k==='ArrowDown'){e.preventDefault();go(target-s)}
 else if(k==='ArrowRight'||k==='ArrowUp'){e.preventDefault();go(target+s)}
 else if(k==='Home'){e.preventDefault();go(Math.round(target/TWO)*TWO)}
 else if(k==='End'){e.preventDefault();go(Math.floor(target/TWO)*TWO+Math.PI)}});
$('#turn').addEventListener('click',function(){go((Math.round(target/Math.PI)+1)*Math.PI)});

/* --- textes, prix et couleurs du parfum --- */
function theme(f){var t=F[f].t;root.style.setProperty('--bg',t.bg);root.style.setProperty('--fg',t.fg);root.style.setProperty('--word',t.word)}
function texts(){var f=F[cur],ok=f.stock>0,nom=$('#nom');
 nom.textContent=f.nom;nom.style.setProperty('--k',Math.min(1,6.3/f.nom.length).toFixed(2));$('#de').textContent=f.de;$('#txt').textContent=f.txt;$('#lieu').textContent=f.ou;
 $('#prix').textContent=eur(f.prix);$('#addP').textContent=' — '+eur(f.prix);
 $('#ship').textContent=ok?'Il en reste '+f.stock+'. Expédiée sous 48'+NB+'h.':'La saison est passée. Elle revient '+f.retour+'.';
 $('#buy').classList.toggle('out',!ok);
 $('#barN').textContent=f.Nom;$('#barAdd').textContent=ok?'Ajouter — '+eur(f.prix):'Épuisée';$('#barAdd').disabled=!ok;
 grab.setAttribute('aria-label','Tourner le pot de confiture '+f.de+f.nom);
 $('#etq').textContent='Sur l’étiquette : Maison Brévault, '+f.Nom+', confiture extra, 250 g, cuite au chaudron de cuivre. Au dos : des fruits, du sucre, rien d’autre. '+f.ing.join(' ')+' Bassine n° 0412, douze pots à la fois. À conserver au frais après ouverture. Sur les côtés : les labels bio et circuit court.';
 all('.fl').forEach(function(b,i){b.setAttribute('aria-pressed',i===cur?'true':'false')});
 theme(cur)}

/* --- changer de fruit : changer de paysage --- */
function src(f){return 'img/champ-'+f.id+(SMALL.matches?'-s':'')+'.webp'}
var front=$('#phA'),rear=$('#phB');
function show(n,first){var f=F[n];cur=n;texts();
 if(!SMALL.matches)$('#back').style.backgroundImage='url('+src(f)+')';
 if(first){if(!front.getAttribute('src'))front.src=src(f);front.alt=f.alt;drawTex(f);place();cv.classList.add('on');return}
 cv.classList.remove('on');var im=new Image();
 im.onload=function(){if(cur!==n)return;rear.src=im.src;rear.alt=f.alt;front.alt='';rear.classList.add('on');front.classList.remove('on');var t=front;front=rear;rear=t;
  setTimeout(function(){if(cur!==n)return;drawTex(f);phi=target=0;back();place();cv.classList.add('on')},RM?0:380)};
 im.src=src(f)}
F.forEach(function(f,i){var b=document.createElement('button');b.className='fl';b.type='button';b.setAttribute('aria-pressed',i===0?'true':'false');
 b.innerHTML='<i style="background-image:url(img/vignette-'+f.id+'.webp)"></i><span>'+f.Nom+'<small>'+f.lieu+'</small></span>';
 b.addEventListener('click',function(){if(i!==cur)show(i)});$('#flavours').appendChild(b)});

/* --- panier --- */
var cart={},boxes=0;
function toast(m){var t=$('#toast');t.textContent=m;t.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(function(){t.classList.remove('on')},2600)}
function renderCart(){var n=0,tot=0,h='';
 F.forEach(function(f){var q=cart[f.id]||0;if(q){n+=q;tot+=q*f.prix;h+='<li><span>'+q+' × confiture '+f.de+f.nom+'</span><span>'+eur(q*f.prix)+'</span></li>'}});
 if(boxes){n+=boxes;tot+=boxes*21;h+='<li><span>'+boxes+' × coffret de trois pots</span><span>'+eur(boxes*21)+'</span></li>'}
 $('#cartList').innerHTML=h||'<li>Votre panier est vide.</li>';$('#cartN').textContent=n;$('#cartTot').textContent=eur(tot);
 $('#orderNote').textContent=tot&&tot<35?'Encore '+eur(35-tot)+' pour la livraison offerte.':tot?'Livraison offerte.':''}
function add(){var f=F[cur];if(!(f.stock>0))return;cart[f.id]=(cart[f.id]||0)+1;renderCart();toast('Ajouté : un pot '+f.de+f.nom+'.')}
$('#add').addEventListener('click',add);$('#barAdd').addEventListener('click',add);
function drawer(o){var d=$('#drawer');if(d.classList.contains('open')===o)return;d.classList.toggle('open',o);d.setAttribute('aria-hidden',o?'false':'true');if(o)$('#cartClose').focus();else $('#cartBtn').focus()}
$('#cartBtn').addEventListener('click',function(){drawer(true)});$('#cartClose').addEventListener('click',function(){drawer(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')drawer(false)});
$('#order').addEventListener('click',function(){$('#orderNote').textContent='Site de démonstration : la commande s’arrête ici.'});
$('#notify').addEventListener('submit',function(e){e.preventDefault();$('#mail').value='';$('#ship').textContent='C’est noté. (Démonstration : rien n’est envoyé ni enregistré.)'});

/* --- la saison --- */
(function(){var M=['J','F','M','A','M','J','J','A','S','O','N','D'],L=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],now=new Date().getMonth();
 var h='<div class="months" aria-hidden="true"><span></span>'+M.map(function(m,i){return '<span'+(i===now?' class="now"':'')+'>'+m+'</span>'}).join('')+'<span></span></div>';
 F.forEach(function(f,i){var a=f.mois[0],b=f.mois[f.mois.length-1];
  h+='<div class="row"><span class="n">'+f.Nom+'<span class="sr"> : cuite de '+L[a]+' à '+L[b]+'</span></span><span class="mo" style="grid-column:'+(a+2)+'/'+(b+3)+';background:'+f.t.jam+'"></span>'+(f.stock?'<span class="st">il en reste '+f.stock+'</span>':'<button class="st no" type="button" data-f="'+i+'">épuisée, me prévenir</button>')+'</div>'});
 $('#cal').innerHTML=h;
 var en=F.filter(function(f){return f.mois.indexOf(now)>-1}).map(function(f){return f.nom});
 $('#calnote').textContent=en.length?'En '+L[now]+', on cuit : '+en.join(', ')+'.':'En '+L[now]+', les bassines sont rangées. On vend les pots de l’été jusqu’au dernier.';
 $('#cal').addEventListener('click',function(e){var b=e.target.closest('[data-f]');if(!b)return;show(+b.dataset.f);$('#haut').scrollIntoView();setTimeout(function(){$('#mail').focus({preventScroll:true})},RM?0:700)})})();

/* --- le coffret : trois pots tombent dans la boîte --- */
var slots=all('.slot'),bjs=all('.bj'),box=[];
function renderBox(){slots.forEach(function(s,i){var f=box[i],j=bjs[i];s.classList.toggle('full',f!=null);
  if(f!=null){var u='img/coffret-'+i+'-'+F[f].id+'.webp';if(j.getAttribute('src')!==u){j.classList.remove('in');j.src=u;j.offsetWidth}j.classList.add('in')}else{j.classList.remove('in')}
  s.setAttribute('aria-label','Emplacement '+(i+1)+(f!=null?' : confiture '+F[f].de+F[f].nom+'. Activer pour la retirer.':', vide. Activer pour choisir une confiture.'))});
 var r=3-box.length,b=$('#boxAdd');b.disabled=r>0;b.textContent=r>0?'Encore '+r+' pot'+(r>1?'s':'')+' à choisir':'Ajouter le coffret — 21'+NB+'€';
 all('#pick button').forEach(function(p){p.disabled=r===0||p.dataset.out==='1'})}
F.forEach(function(f,i){var b=document.createElement('button');b.type='button';b.dataset.out=f.stock?'0':'1';
 b.innerHTML='<i style="background:'+f.t.jam+'"></i>'+f.Nom+'<span>'+(f.stock?'Ajouter':'Épuisée')+'</span>';
 b.addEventListener('click',function(){if(box.length<3){box.push(i);renderBox()}});$('#pick').appendChild(b)});
slots.forEach(function(s,i){s.addEventListener('click',function(){if(box[i]!=null){box.splice(i,1);renderBox()}else{var p=$('#pick button:not(:disabled)');if(p)p.focus()}})});
$('#boxAdd').addEventListener('click',function(){boxes++;box=[];renderBox();renderCart();toast('Ajouté : un coffret de trois pots.')});

/* --- barre d'achat sur téléphone : visible quand le bouton du haut est sorti de l'écran --- */
if('IntersectionObserver' in window){new IntersectionObserver(function(en){$('#bar').classList.toggle('on',!en[0].isIntersecting)}).observe($('#buy'))}

/* --- départ : un seul mouvement d'entrée, l'étiquette vient se placer de face --- */
/* le zoom lent s'arrête hors de l'écran, et ne démarre pas sur un appareil modeste */
var MODESTE=(navigator.deviceMemory&&navigator.deviceMemory<=2)||(navigator.hardwareConcurrency&&navigator.hardwareConcurrency<=2);
function start(){ready=true;show(0,true);renderCart();renderBox();if(RM)return;if(MODESTE)return;phi=-1.15;render();go(0,900);scene.classList.add('live');
 if('IntersectionObserver' in window)new IntersectionObserver(function(en){scene.style.animationPlayState=en[0].isIntersecting?'running':'paused'}).observe($('#haut'))}
if(document.fonts&&document.fonts.load){Promise.all([document.fonts.load('800 60px "Bricolage"'),document.fonts.load('condensed 800 60px "Bricolage"'),document.fonts.load('400 20px "Bricolage"'),document.fonts.load('600 20px "Bricolage"')]).then(start,start)}else start();
window.addEventListener('resize',place);
window.__pot={phi:function(){return phi},go:go,set:function(p){phi=target=p;render();back()},show:show,tex:function(i){drawTex(F[i]);var u=tex.toDataURL('image/png');drawTex(F[cur]);return u}};
})();
