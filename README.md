# memogift.com

Site public de l'app MemoGift : accueil, politique de confidentialité, conditions d'utilisation, support et page « E-mail confirmé ».

| Page | Adresse (xx = en, fr, de, es, it) |
| --- | --- |
| Accueil | /xx/ (et / : langue du navigateur) |
| Confidentialité | /xx/privacy/ |
| Conditions | /xx/terms/ |
| Support | /xx/support/ |
| E-mail confirmé | /email-confirmed/ (langue du navigateur) |
| Rappels par e-mail (désinscription) | /unsubscribe/ (lien en bas des e-mails de rappel ; langue du lien, sinon du navigateur ; texte dans `texts_unsubscribe.py`) |
| Ouvrir MemoGift | /app/ (bouton des e-mails de rappel : ouvre l'app ou propose le store ; texte dans `texts_open_app.py`, liens des stores dans `build.py` : `APP_STORE_URL`, `PLAY_STORE_URL`) |

## Modifier un texte

1. Modifier les textes dans `build.py` (dictionnaire `TEXTS`).
2. Lancer `python3 build.py` : les pages HTML sont regénérées.
3. Envoyer sur GitHub : le site se met à jour tout seul (GitHub Pages).

Ne pas modifier les fichiers `.html` à la main : ils sont écrasés à chaque génération.

## Langues

- Anglais et français : dans `build.py`.
- Allemand, espagnol, italien : dans `texts_de_es_it.py` (tutoiement, comme dans l'app). Relecture par des natifs conseillée.
- Ajouter une langue : nouvelle entrée dans le dictionnaire, puis l'ajouter à `LANGS` dans `build.py`.

## Publication

- Hébergé gratuitement par GitHub Pages (Settings → Pages → Deploy from a branch → `main` / `/ (root)`).
- Domaine : fichier `CNAME` = `memogift.com`, réglages DNS chez IONOS.
- Polices hébergées sur le site (pas de Google Fonts) : aucune donnée de visiteur envoyée à un tiers.
