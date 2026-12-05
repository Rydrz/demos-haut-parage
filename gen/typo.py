# Espaces insécables du français, posés sur le texte visible des démos (05/12/2026, fil « Finir les démonstrations »).
# Ne touche que le texte entre les balises et les chaînes entre apostrophes droites des scripts :
# jamais les balises, les attributs, le CSS ni le code lui-même.
import re
FINE = ' '   # espace fine insécable : avant ; : ! ? », après «, entre les milliers
INS = ' '    # espace insécable : entre un nombre et son unité, un jour et son mois
MOIS = 'janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre'
UNITES = (r'€|%|h\b|min\b|minutes?\b|km\b|cm\b|mm\b|m\b|g\b|kg\b|jours?\b|ans?\b|nuits?\b|mois\b|semaines?\b'
          r'|personnes?\b|séances?\b|pots?\b|places?\b|chambres?\b|questions?\b|' + MOIS)

def texte(t):
    t = re.sub(r'(?<=\S)[  ](?=[;:!?»](?:[\s\'"<)]|$))', FINE, t)
    t = re.sub(r'«[  ]', '«' + FINE, t)
    t = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', FINE, t)
    t = re.sub(r'(?<=\d) (?=(?:' + UNITES + '))', INS, t)
    t = re.sub(r'(?<=\d' + INS + r'h) (?=\d)', INS, t)          # 16 h 30
    t = re.sub(r'\b(N°|n°|p\.|art\.) (?=\d)', r'\1' + INS, t)
    return t

def html(h):
    out = []
    for part in re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', h, flags=re.S):
        if part.startswith('<script'):
            # une chaîne qui ressemble à du code (police de canvas, CSS, sélecteur) n'est pas du texte
            code = re.compile(r'\d(px|em|rem|vw|vh)\b|[{}]|^\s*$|\bserif\b|\bsans-serif\b')
            part = re.sub(r"'(?:[^'\\\n]|\\.)*'", lambda m: m.group(0) if code.search(m.group(0)[1:-1]) else texte(m.group(0)), part)
            part = part.replace("+' '+M[", "+'\\u00a0'+M[")   # « 7 décembre » écrit par le script
        elif not part.startswith('<'):
            part = texte(part)
            part = re.sub(r'\be-mail(s?)\b', r'<span style="white-space:nowrap">e-mail\1</span>', part)
        out.append(part)
    return ''.join(out)
