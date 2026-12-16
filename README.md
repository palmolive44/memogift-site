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
| Invitation d'un proche | /invite/?c=CODE (lien du bouton « Inviter » de la fiche d'un proche, app MVP2 chantier 4a : ouvre l'app sur l'invitation, sinon affiche le code ; texte dans `texts_invite.py`) |
| Liste partagée | /list/?t=… (lien « Créer un lien » d'une wishlist, app MVP2 chantier 4d : liste lisible sans l'app, réservation avec son prénom ; données par la fonction Supabase `public-list` ; texte dans `texts_shared_list.py`) |

### Ouvrir « MemoGift Test »

Sur le téléphone d'un testeur, ouvrir une fois `memogift.com/app/?test=1` dans son navigateur : les pages `/app/` et `/invite/` affichent alors un 2e bouton « Ouvrir dans MemoGift Test ». Pour l'enlever : `memogift.com/app/?test=0`. Les autres visiteurs ne voient rien. Réglages : `TEST_APP_JSON` dans `build.py`.

## Modifier un texte

1. Modifier les textes dans `build.py` (dictionnaire `TEXTS`).
2. Lancer `python3 build.py` : les pages HTML sont regénérées.
3. Envoyer sur GitHub (PR fusionnée dans `main`) : le site se met à jour tout seul chez IONOS (Deploy Now).

Ne pas modifier les fichiers `.html` à la main : ils sont écrasés à chaque génération.

## Langues

- Anglais et français : dans `build.py`.
- Allemand, espagnol, italien : dans `texts_de_es_it.py` (tutoiement, comme dans l'app). Relecture par des natifs conseillée.
- Ajouter une langue : nouvelle entrée dans le dictionnaire, puis l'ajouter à `LANGS` dans `build.py`.

- Image d'aperçu des liens (WhatsApp…) : une par langue, `assets/og-image-xx.png`, textes dans `build_og.py` (anglais : `og-image.png`).

## Publication

- Hébergé chez **IONOS Deploy Now** depuis le 04/12/2026 (projet « memogift-site », branche `main`, dossier publié `./`) ; les workflows `.github/workflows/` ajoutés par IONOS publient chaque fusion. Les déploiements lancés par le robot IONOS peuvent demander une validation dans l'onglet Actions de GitHub.
- Domaine memogift.com relié au projet Deploy Now (DNS IONOS : A / AAAA `@` et `www` gérés par Deploy Now ; e-mails MX, SPF, DKIM, Brevo, DMARC inchangés).
- En-têtes de sécurité, page 404 et fichiers non servis : `.htaccess` (note A sur securityheaders.com).
- Avant le 04/12/2026 : GitHub Pages (désactivé ; fichier `CNAME` retiré).
- Polices hébergées sur le site (pas de Google Fonts) : aucune donnée de visiteur envoyée à un tiers.
