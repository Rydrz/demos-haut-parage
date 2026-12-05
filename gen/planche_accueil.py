# Planche de contrôle : section « quatre démonstrations » de l'accueil, captures du Designer Webflow.
import sys
from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-tool-results/f415a118-a6d8-52ed-b5e2-ad6583ef8552/'
src=dict(
 d1=D+'mcp-claude-in-chrome-blob-1796224469127-wgb8cu-09b7d67d.png',
 d2=D+'mcp-claude-in-chrome-blob-1796224469128-j5vflp-239f68f5.png',
 p1=D+'mcp-claude-in-chrome-blob-1796224492031-zjqvnf-72879f45.png',
 p2=D+'mcp-claude-in-chrome-blob-1796224492032-u6ple9-332aa0aa.png',
 p3=D+'mcp-claude-in-chrome-blob-1796224492033-w1rrm6-4e4605a1.png')
im={k:Image.open(v).convert('RGB') for k,v in src.items()}
for k,v in im.items(): print(k,v.size)
BG=(233,238,234); INK=(15,21,18); MUTED=(69,85,76)
def font(size,bold=True):
    try:
        f=ImageFont.truetype('/home/claude/demos/site/fonts/archivo.woff2',size)
        try: f.set_variation_by_axes([800 if bold else 500])
        except Exception as e:
            try: f.set_variation_by_axes([800 if bold else 500,100])
            except Exception as e2: print('axes',e2)
        return f
    except Exception as e:
        print('police de repli',e)
        return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
# ordinateur : deux captures recollées
a=im['d1'].crop((0,60,1176,738)); b=im['d2'].crop((0,256,1176,792))
desk=Image.new('RGB',(1176,a.height+b.height),BG); desk.paste(a,(0,0)); desk.paste(b,(0,a.height))
# téléphone : deux colonnes
x0,x1=12,405
c1=im['p1'].crop((x0,52,x1,1238))
c2a=im['p2'].crop((x0,248,x1,1212)); c2b=im['p3'].crop((x0,222,x1,318))
c2=Image.new('RGB',(x1-x0,c2a.height+c2b.height),BG); c2.paste(c2a,(0,0)); c2.paste(c2b,(0,c2a.height))
M=56; GAP=40; LAB=64; TOP=150
W=M+desk.width+GAP+c1.width+GAP+c2.width+M
H=TOP+LAB+max(desk.height,c1.height,c2.height)+M
S=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(S)
d.rectangle((0,0,W,TOP-34),fill=INK)
d.text((M,30),'Accueil : la section des quatre démonstrations',font=font(38),fill=(255,255,255))
d.text((M,80),'Rendu dans le Designer Webflow, 2 décembre 2026. Rien n’est publié.',font=font(20,False),fill=(233,238,234))
y=TOP
d.text((M,y),'Ordinateur',font=font(26),fill=INK)
xp=M+desk.width+GAP
d.text((xp,y),'Téléphone, 393 px de large (deux colonnes pour la planche)',font=font(26),fill=INK)
y+=LAB
for img,x in ((desk,M),(c1,xp),(c2,xp+c1.width+GAP)):
    S.paste(img,(x,y)); d.rectangle((x-1,y-1,x+img.width,y+img.height),outline=INK,width=2)
out='/home/claude/envoi/haut-parage-accueil-quatre-demos.png'
S.save(out,optimize=True); print(out,S.size)
