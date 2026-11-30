# memogift.com

Site public de l'app MemoGift : accueil, politique de confidentialité, conditions d'utilisation, support et page « E-mail confirmé ».

| Page | Français | English |
| --- | --- | --- |
| Accueil | /fr/ | /en/ (et /) |
| Confidentialité | /fr/privacy/ | /en/privacy/ |
| Conditions | /fr/terms/ | /en/terms/ |
| Support | /fr/support/ | /en/support/ |
| E-mail confirmé | /email-confirmed/ (langue du navigateur) | |

## Modifier un texte

1. Modifier les textes dans `build.py` (dictionnaire `TEXTS`).
2. Lancer `python3 build.py` : les pages HTML sont regénérées.
3. Envoyer sur GitHub : le site se met à jour tout seul (GitHub Pages).

Ne pas modifier les fichiers `.html` à la main : ils sont écrasés à chaque génération.

## Ajouter une langue (allemand, espagnol, italien)

Ajouter une entrée `"de"` (etc.) dans `TEXTS` et `UPDATED`, puis l'ajouter à `LANGS`.

## Publication

- Hébergé gratuitement par GitHub Pages (Settings → Pages → Deploy from a branch → `main` / `/ (root)`).
- Domaine : fichier `CNAME` = `memogift.com`, réglages DNS chez IONOS.
- Polices hébergées sur le site (pas de Google Fonts) : aucune donnée de visiteur envoyée à un tiers.
