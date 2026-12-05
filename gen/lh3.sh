#!/bin/bash
# Trois mesures Lighthouse par page, on garde la médiane : bash gen/lh3.sh <url> <nom>
for i in 1 2 3; do CHROME_PATH=/usr/bin/google-chrome npx --no-install lighthouse "$1" --quiet --chrome-flags="--headless=new --no-sandbox" --output=json --output-path=/tmp/lh-$2-$i.json --only-categories=performance,accessibility,best-practices >/dev/null 2>&1; done
python3 - "$2" <<'PY'
import json,sys,statistics as st
n=sys.argv[1]; D=[json.load(open(f'/tmp/lh-{n}-{i}.json')) for i in (1,2,3)]
med=lambda f: st.median([f(d) for d in D])
p=med(lambda d:d['categories']['performance']['score']*100); a=med(lambda d:d['categories']['accessibility']['score']*100); b=med(lambda d:d['categories']['best-practices']['score']*100)
lcp=med(lambda d:d['audits']['largest-contentful-paint']['numericValue']/1000); tbt=med(lambda d:d['audits']['total-blocking-time']['numericValue']); cls=med(lambda d:d['audits']['cumulative-layout-shift']['numericValue']); w=med(lambda d:d['audits']['total-byte-weight']['numericValue']/1024)
print(f"{n:16s} vitesse {p:3.0f} | accessibilité {a:3.0f} | bonnes pratiques {b:3.0f} | LCP {lcp:.1f} s | blocage {tbt:.0f} ms | décalage {cls:.3f} | poids {w:.0f} Ko   (vitesses : {sorted(round(d['categories']['performance']['score']*100) for d in D)})")
PY
