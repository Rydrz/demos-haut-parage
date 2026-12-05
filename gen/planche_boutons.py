# Planche avant/après des boutons d'action des quatre démonstrations (captures 1440x900 dans /tmp).
from PIL import Image, ImageDraw, ImageFont
def font(size,bold=True):
    f=ImageFont.truetype('/home/claude/demos/site/fonts/archivo.woff2',size)
    try: f.set_variation_by_axes([800 if bold else 500,100])
    except Exception: f.set_variation_by_axes([800 if bold else 500])
    return f
INK=(15,21,18); GREY=(69,85,76)
CW,CH=800,200
rows=[
 ('La Sarmoise','/tmp/or-b1-1440.png',(640,720,1440,900),'/tmp/la1-1440.png',(640,720,1440,900),
  'En ligne : pastille jaune. Le même jaune sert au devis d’Ormeval et à l’or de la vitrine.','Essai : une plaque de maison, au vert des volets. Elle change de teinte avec l’heure.'),
 ('Atelier Ormeval','/tmp/or-b4-1440.png',(0,690,800,890),'/tmp/la4-1440.png',(0,690,800,890),
  'En ligne : ce jaune encore, avec le bord noir et l’ombre dure de la vitrine.','Essai : une étiquette de plan et son trait de cote rouge. Le jaune reste au mètre pliant.'),
 ('Maison Brévault','/tmp/or-b2-1440.png',(640,690,1440,890),'/tmp/bc6-1440.png',(640,290,1440,490),
  'En ligne : pastille crème sur l’aplat rouge.','Essai : une étiquette de prix, bouton au cuivre du couvercle.'),
 ('Cap Clair','/tmp/or-b3-1440.png',(0,640,800,840),None,None,
  'Inchangé : bleu nuit pour avancer, corail pour réserver. Ces deux couleurs ne servent nulle part ailleurs.',''),
]
M=56; G=40; LAB=44; CAP=58
W=M+CW+G+CW+M; H=150+len(rows)*(LAB+CH+CAP+26)+M
S=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(S)
d.rectangle((0,0,W,112),fill=INK)
d.text((M,24),'Un bouton d’action par site, tiré de son métier',font=font(38),fill=(255,255,255))
d.text((M,74),'À gauche, ce qui est en ligne. À droite, l’essai. Rien n’est changé en ligne tant que tu n’as pas choisi.',font=font(20,False),fill=(233,238,234))
y=140
for name,fa,ca,fb,cb,ta,tb in rows:
    d.text((M,y),name,font=font(27),fill=INK); y+=LAB
    a=Image.open(fa).convert('RGB').crop(ca).resize((CW,CH),Image.LANCZOS); S.paste(a,(M,y)); d.rectangle((M-1,y-1,M+CW,y+CH),outline=INK,width=2)
    d.text((M,y+CH+12),ta,font=font(19,False),fill=GREY)
    if fb:
        b=Image.open(fb).convert('RGB').crop(cb).resize((CW,CH),Image.LANCZOS); S.paste(b,(M+CW+G,y)); d.rectangle((M+CW+G-1,y-1,M+CW+G+CW,y+CH),outline=INK,width=2)
        d.text((M+CW+G,y+CH+12),tb,font=font(19,False),fill=GREY)
    y+=CH+CAP+26
out='/home/claude/envoi/haut-parage-boutons-action.png'
S=S.crop((0,0,W,y+10)); S.save(out,optimize=True); print(out,S.size)
