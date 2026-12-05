#!/bin/bash
# Mesure Lighthouse (téléphone simulé, réseau 4G lent simulé) : bash gen/lh.sh <url> <nom>
CHROME_PATH=/usr/bin/google-chrome npx --no-install lighthouse "$1" --quiet --chrome-flags="--headless=new --no-sandbox --disable-gpu" --output=json --output-path=/tmp/lh-$2.json --only-categories=performance,accessibility,best-practices ${3:-} >/dev/null 2>&1
python3 - "$2" <<'PY'
import json,sys
d=json.load(open(f'/tmp/lh-{sys.argv[1]}.json')); c=d['categories']; a=d['audits']
g=lambda k: a[k].get('displayValue','?')
print(f"{sys.argv[1]:16s} perf {round(c['performance']['score']*100):3d} | access. {round(c['accessibility']['score']*100):3d} | bonnes pratiques {round(c['best-practices']['score']*100):3d} | LCP {g('largest-contentful-paint')} | CLS {g('cumulative-layout-shift')} | TBT {g('total-blocking-time')} | poids {g('total-byte-weight')}")
bad=[k+(' ('+a[k].get('displayValue','')+')' if a[k].get('displayValue') else '') for cat in c.values() for r in cat['auditRefs'] for k in [r['id']] if a[k].get('score') is not None and a[k]['score']<0.9 and r.get('weight',0)>0]
print('   à revoir :',', '.join(sorted(set(bad))) or 'rien')
PY
