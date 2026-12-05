"""Deux contrôles tirés du plugin Design (accessibility-review), absents de notre fiche :
1. taille des zones tactiles sur téléphone (repère 44 x 44 px ; minimum WCAG 2.2 AA : 24 x 24 px) ;
2. zoom à 200 % (fenêtre de 1280 px vue à 640 px) et largeur de 320 px : pas de défilement horizontal.
Usage : python3 gen/cibles.py http://localhost:8765/
"""
import json
import sys
from playwright.sync_api import sync_playwright
from PIL import Image

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765/"
PAGES = [("entree", ""), ("la-sarmoise", "la-sarmoise/"), ("maison-brevault", "maison-brevault/"),
         ("cap-clair", "cap-clair/"), ("atelier-ormeval", "atelier-ormeval/")]

JS_CIBLES = r"""
() => {
  const sel = 'a[href], button, input:not([type=hidden]), select, textarea, summary, [role="button"], [role="tab"], [role="radio"], [role="checkbox"], [role="slider"], [tabindex]:not([tabindex="-1"])';
  const out = [];
  for (const el of new Set(document.querySelectorAll(sel))) {
    if (el.disabled) continue;
    let cache = false;
    for (let p = el; p && p.nodeType === 1; p = p.parentElement) {
      const c = getComputedStyle(p);
      if (c.display === 'none' || c.visibility === 'hidden' || parseFloat(c.opacity) === 0 || p.hasAttribute('inert') || p.getAttribute('aria-hidden') === 'true' || p.hidden) { cache = true; break; }
      if (p.tagName === 'DETAILS' && !p.open && el !== p.querySelector('summary')) { cache = true; break; }
    }
    if (cache) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) continue;
    let w = r.width, h = r.height;
    if (el.type === 'checkbox' || el.type === 'radio') {
      const lab = el.closest('label') || (el.id && document.querySelector('label[for="' + CSS.escape(el.id) + '"]'));
      if (lab) { const lr = lab.getBoundingClientRect(); w = Math.max(w, lr.width); h = Math.max(h, lr.height); }
    }
    const cs = getComputedStyle(el);
    const af = getComputedStyle(el, '::after');
    if (af.content !== 'none' && af.position === 'absolute' && cs.position !== 'static') {
      const t = parseFloat(af.top), bt = parseFloat(af.bottom), l = parseFloat(af.left), rr = parseFloat(af.right);
      if (t < 0 && bt < 0) h += -t - bt; if (l < 0 && rr < 0) w += -l - rr;
    }
    const par = el.parentElement;
    const dansTexte = el.tagName === 'A' && cs.display.startsWith('inline') && par && par.textContent.trim().length > el.textContent.trim().length + 8;
    const cls = (typeof el.className === 'string' ? el.className : '').slice(0, 36);
    out.push({ tag: el.tagName.toLowerCase(), type: el.type || '', cls,
      txt: (el.getAttribute('aria-label') || el.textContent || el.value || el.name || '').trim().replace(/\s+/g, ' ').slice(0, 46),
      w: Math.round(w), h: Math.round(h), dansTexte });
  }
  return out;
}
"""

JS_LARGEUR = "() => ({sw: document.documentElement.scrollWidth, iw: window.innerWidth})"


def main():
    res = {}
    vignettes = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--lang=fr-FR"])
        for nom, chemin in PAGES:
            url = BASE + chemin
            r = {}
            # 1. zones tactiles, téléphone
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True,
                                has_touch=True, locale="fr-FR", reduced_motion="reduce")
            pg = ctx.new_page()
            pg.goto(url, wait_until="networkidle")
            pg.wait_for_timeout(600)
            cibles = pg.evaluate(JS_CIBLES)
            r["cibles"] = len(cibles)
            r["sous44"] = [c for c in cibles if not c["dansTexte"] and (c["w"] < 44 or c["h"] < 44)]
            r["sous24"] = [c for c in cibles if not c["dansTexte"] and (c["w"] < 24 or c["h"] < 24)]
            r["dansTexte"] = sum(1 for c in cibles if c["dansTexte"])
            ctx.close()
            # 2. largeur 320 px et zoom 200 %
            for etiquette, vw, vh in (("320", 320, 640), ("zoom200", 640, 400)):
                ctx = b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=2, locale="fr-FR",
                                    reduced_motion="reduce")
                pg = ctx.new_page()
                pg.goto(url, wait_until="networkidle")
                pg.wait_for_timeout(600)
                r[etiquette] = pg.evaluate(JS_LARGEUR)
                f = f"/home/claude/demos/gen/_cib_{nom}_{etiquette}.png"
                pg.screenshot(path=f)
                vignettes.append((nom, etiquette, f))
                ctx.close()
            res[nom] = r
        b.close()

    for nom, r in res.items():
        print(f"\n=== {nom} : {r['cibles']} zones actives, dont {r['dansTexte']} liens dans une phrase (exemptés)")
        print(f"  largeur 320 px : page {r['320']['sw']} px pour {r['320']['iw']} px | zoom 200 % : page {r['zoom200']['sw']} px pour {r['zoom200']['iw']} px")
        print(f"  sous 24 px : {len(r['sous24'])} | sous 44 px : {len(r['sous44'])}")
        for c in sorted(r["sous44"], key=lambda c: min(c["w"], c["h"])):
            print(f"    {c['w']:>4} x {c['h']:<4} {c['tag']}{'[' + c['type'] + ']' if c['type'] else ''} .{c['cls']} « {c['txt']} »")

    # planche des premiers écrans à 320 px et à 200 %
    for etiquette in ("320", "zoom200"):
        ims = [Image.open(f) for (n, e, f) in vignettes if e == etiquette]
        h = 640
        ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
        planche = Image.new("RGB", (sum(im.width for im in ims) + 12 * (len(ims) + 1), h + 24), "#ECEFEC")
        x = 12
        for im in ims:
            planche.paste(im, (x, 12))
            x += im.width + 12
        planche.save(f"/home/claude/demos/gen/_cib_planche_{etiquette}.jpg", quality=80)
    json.dump(res, open("/home/claude/demos/gen/_cibles.json", "w"), ensure_ascii=False, indent=1)


main()
