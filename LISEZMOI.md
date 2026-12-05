# Sources des démonstrations Haut Parage

Branche `sources` : ce qu'il faut pour régénérer les quatre démos publiées sur la branche `gh-pages` (https://demos.hautparage.fr).

- `b1` à `b4` : les sources des quatre sites (La Sarmoise, Maison Brévault, Cap Clair, Atelier Ormeval).
- `gen/site.py` : le générateur. `python3 gen/site.py demos`, puis `index`, puis `shots`. Il écrit dans `site/`.
- `gen/avis.py` : les sections d'avis d'exemple (05/12/2026). `gen/audit.py` : les corrections de l'audit et la page légale commune (05/12/2026).
- `gen/cibles.py` : contrôle des zones à toucher, de la largeur de 320 px et du zoom à 200 %.
- `gen/src` et les images à la racine de `gen` : images d'origine, générées par IA et signalées comme telles sur les sites.

Le chemin `ROOT` en haut de `gen/site.py` est à adapter au dossier où la branche est extraite. Pour publier : copier le contenu de `site/` dans la branche `gh-pages`, seulement après le mot « pousse » de Corentin.
