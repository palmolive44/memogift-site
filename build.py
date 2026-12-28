#!/usr/bin/env python3
"""
Génère le site memogift.com (pages HTML statiques) à partir des textes ci-dessous.

    python3 build.py

Langues : en, fr (ici) ; de, es, it (fichier texts_de_es_it.py) ; pt, nl, sv, fi, no (texts_<langue>.py, 25/12/2026).
Pages par langue : accueil, confidentialité, conditions, support.
Page commune : /email-confirmed/ (choisit la langue du navigateur).

Ne modifiez pas les fichiers .html à la main : modifiez ce script puis relancez-le.
"""

from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
UPDATED = {"fr": "28 décembre 2026", "en": "28 December 2026"}
TERMS_UPDATED = {"fr": "28 décembre 2026", "en": "28 December 2026", "de": "28. Dezember 2026", "es": "28 de diciembre de 2026", "it": "28 dicembre 2026"}
EMAIL = "hello@memogift.com"
PUBLISHER = "Olivier Bertrand"
LANGS = ["en", "fr", "de", "es", "it", "pt", "nl", "sv", "fi", "no"]  # ordre d'affichage des pastilles
# Langues de l'app (pages ouvertes depuis l'app ou ses e-mails : /app/, /list/, /invite/…).
# PT, NL, SV, FI, NO (25/12/2026) : site seulement, l'app n'existe pas encore dans ces langues.
APP_LANGS = ["en", "fr", "de", "es", "it"]
NEW_LANGS = ["pt", "nl", "sv", "fi", "no"]
OG_LOCALES = {"en": "en_GB", "fr": "fr_FR", "de": "de_DE", "es": "es_ES", "it": "it_IT"}
SLUGS = {"home": "", "privacy": "privacy/", "terms": "terms/", "support": "support/", "legal": "legal/", "delete": "delete-account/"}

MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

TEXTS = {
    # ------------------------------------------------------------------ FRANÇAIS
    "fr": {
        "lang_name": "Français",
        "tagline": "Chaque cadeau compte",
        "nav": {"privacy": "Confidentialité", "terms": "Conditions d'utilisation", "support": "Support"},
        "home": {
            "title": "MemoGift — Chaque cadeau compte",
            "description": "MemoGift garde vos cartes et bons cadeaux, vous rappelle leur date de validité et range vos envies et idées cadeaux.",
            "intro": "Ne laissez plus jamais un bon cadeau expirer. MemoGift range vos cartes et bons cadeaux, vous prévient avant leur date de validité, et garde votre wishlist et vos idées cadeaux au même endroit.",
            "soon": "Bientôt sur l'App Store",
        },
        "privacy": {
            "title": "Politique de confidentialité",
            "body": f"""
<p class="lead">MemoGift a été conçue pour garder vos cadeaux… et vos données à l'abri. Cette page explique simplement quelles données l'app utilise, pourquoi, et quels sont vos droits.</p>

<h2>Qui est responsable de vos données ?</h2>
<p>L'app MemoGift est éditée par {PUBLISHER}, à titre personnel. Pour toute question sur vos données : {MAIL}.</p>

<h2>Les données que nous utilisons</h2>
<h3>Votre compte</h3>
<ul>
  <li>Votre adresse e-mail et votre mot de passe (le mot de passe est chiffré : personne ne peut le lire, pas même nous).</li>
  <li>Votre prénom et, si vous l'ajoutez, votre nom.</li>
  <li>Vos préférences : langue de l'app, rappels activés ou non.</li>
  <li>Si vous vous connectez avec Apple ou Google : l'adresse e-mail qu'ils nous transmettent (avec Apple, il peut s'agir d'une adresse relais si vous choisissez de masquer votre e-mail) et votre nom s'ils le partagent. Nous ne recevons jamais votre mot de passe Apple ou Google.</li>
</ul>
<h3>Ce que vous enregistrez dans l'app</h3>
<ul>
  <li>Vos cadeaux : nom, code ou référence, montant et devise, date de validité, « offert par », occasion, site web, notes.</li>
  <li>Votre wishlist et vos idées cadeaux, y compris le prénom des personnes à qui vous voulez offrir quelque chose.</li>
  <li>Les photos et PDF que vous joignez (5 maximum par élément).</li>
</ul>
<p>À partir de la version 1.2 de l'app :</p>
<ul>
  <li>Vos proches : prénom ou nom, relation, dates importantes (anniversaire, fête, mariage…) et budgets cadeaux que vous notez.</li>
  <li>Votre pays et votre fuseau horaire, pour calculer les fêtes et envoyer les rappels à la bonne heure.</li>
  <li>Votre photo de profil, si vous en ajoutez une. Elle est visible par les proches reliés à votre compte.</li>
</ul>
<h3>Vos contacts (facultatif, à partir de la version 1.2)</h3>
<p>Si vous choisissez d'importer des dates, MemoGift lit sur votre téléphone les noms et les dates de vos contacts. Seuls les noms et les dates que vous cochez sont enregistrés dans votre compte. Les numéros, adresses et e-mails ne sont pas lus. Vous pouvez retirer cette autorisation à tout moment dans les réglages du téléphone.</p>
<h3>Ce que vous partagez</h3>
<p>Rien n'est partagé sans votre action. Un bon ou une liste que vous partagez est visible par les proches choisis, avec ses photos et PDF. Une liste partagée par lien est visible par toute personne qui a ce lien ; vous pouvez le désactiver. Si quelqu'un réserve un cadeau sans compte, nous enregistrons le prénom indiqué, et une clé est gardée dans son navigateur pour lui permettre d'annuler. Si vous ajoutez MemoGift à votre agenda, les dates choisies sont lues par votre service d'agenda.</p>
<h3>Ce que nous n'utilisons pas</h3>
<ul>
  <li>Aucune publicité, aucun traçage publicitaire, aucune revente de données.</li>
  <li>Pas de géolocalisation. Vos contacts ne sont lus que si vous demandez l'import.</li>
  <li>L'appareil photo sert uniquement à photographier un bon ou à scanner son code, quand vous le décidez. Le scan se fait sur votre téléphone.</li>
</ul>

<h2>Pourquoi nous utilisons ces données</h2>
<ul>
  <li>Pour faire fonctionner l'app : créer votre compte, enregistrer et afficher vos cadeaux, envies et idées sur vos appareils.</li>
  <li>Pour vous rappeler les dates de validité de vos cadeaux, si vous l'acceptez.</li>
  <li>Pour répondre à vos demandes de support.</li>
</ul>
<p>Ces traitements sont nécessaires pour vous fournir le service que vous avez demandé en créant votre compte (exécution du contrat, article 6.1.b du RGPD).</p>

<h2>Où sont stockées vos données ?</h2>
<p>Vos données et vos fichiers sont hébergés par <strong>Supabase</strong>, notre fournisseur de base de données et d'hébergement, dans un centre de données situé dans l'<strong>Union européenne (Irlande)</strong>. Supabase est lié par un accord de traitement des données conforme au RGPD. Chaque utilisateur ne peut accéder qu'à ses propres données et à celles que ses proches partagent avec lui : c'est vérifié directement par la base de données. Les photos et PDF sont rangés dans un espace privé, accessible seulement avec des liens temporaires. Les échanges entre l'app et les serveurs sont chiffrés (HTTPS).</p>
<p>Si des données devaient être traitées en dehors de l'Union européenne, ce serait uniquement avec les garanties prévues par le RGPD (par exemple les clauses contractuelles types de la Commission européenne).</p>
<p>Les rappels sont programmés sur votre téléphone ou envoyés par notre serveur, par notification ou par e-mail (cadeaux et dates importantes). Les notifications envoyées par notre serveur passent par Expo, puis par Apple ou Google, qui reçoivent un identifiant technique du téléphone et le texte du message. Aucun serveur publicitaire ou de suivi n'est utilisé.</p>
<h3>Nos autres prestataires</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, France) envoie les e-mails liés à votre compte (confirmation de l'inscription, mot de passe oublié, mot de passe modifié) et, si vous les avez activés, les rappels d'expiration par e-mail. Brevo reçoit uniquement votre adresse e-mail, votre prénom et le contenu de ces messages (pour un rappel : nom, solde et date de validité des cadeaux concernés).</li>
  <li><strong>Apple</strong> et <strong>Google</strong>, si vous choisissez de vous connecter avec eux : la connexion se fait selon leurs propres règles de confidentialité. Nous recevons seulement les informations décrites plus haut.</li>
  <li><strong>Expo</strong> (650 Industries, États-Unis), l'outil avec lequel l'app est construite, fournit les mises à jour de l'app. Pour cela, il reçoit des informations techniques (version de l'app, type de téléphone et de système), sans lien avec le contenu de votre compte.</li>
</ul>

<h2>Combien de temps nous les gardons</h2>
<p>Vos données sont conservées tant que votre compte existe. Quand vous supprimez un cadeau, une envie, une idée ou un fichier, il est effacé. Quand vous supprimez votre compte (Profil → Supprimer mon compte), toutes vos données et tous vos fichiers sont définitivement effacés.</p>

<h2>Vos droits</h2>
<p>Vous pouvez à tout moment accéder à vos données, les corriger, les supprimer, demander à les recevoir dans un format lisible (portabilité) ou vous opposer à un traitement. La plupart de ces actions se font directement dans l'app. Pour le reste, écrivez à {MAIL} : nous répondons dans un délai d'un mois.</p>
<p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez déposer une réclamation auprès de la CNIL (<a href="https://www.cnil.fr">www.cnil.fr</a>) ou de l'autorité de protection des données de votre pays.</p>

<h2>Modifications</h2>
<p>Si cette politique change, la date en haut de la page sera mise à jour. En cas de changement important, nous vous préviendrons dans l'app.</p>
""",
        },
        "terms": {
            "title": "Conditions d'utilisation",
            "body": f"""
<p class="lead">En utilisant MemoGift, vous acceptez ces conditions. Nous les avons voulues courtes et claires.</p>

<h2>1. Le service</h2>
<p>MemoGift est une application qui vous aide à garder une trace de vos cartes et bons cadeaux, de leur date de validité, de votre wishlist et de vos idées cadeaux. L'app est éditée par {PUBLISHER}. Elle est gratuite, avec un abonnement facultatif : MemoGift Premium.</p>

<h2>2. MemoGift Premium (abonnement facultatif)</h2>
<p>La version gratuite permet d'enregistrer un nombre limité de bons, d'idées, de listes et de proches avec des dates ; les limites en vigueur sont indiquées dans l'app. MemoGift Premium enlève ces limites et ajoute des fonctions : inviter vos proches à relier leur compte, choisir quand recevoir les rappels par e-mail, retrouver vos dates dans votre agenda et suivre vos budgets cadeaux.</p>
<ul>
  <li><strong>Durée et prix</strong> : l'abonnement est mensuel ou annuel. Son prix est affiché dans l'app avant tout achat. Le paiement est prélevé par Apple ou Google sur votre compte App Store ou Google Play, à la confirmation de l'achat.</li>
  <li><strong>Renouvellement</strong> : l'abonnement se renouvelle automatiquement pour la même durée, sauf si vous le résiliez au moins 24 heures avant la fin de la période en cours.</li>
  <li><strong>Résiliation</strong> : vous pouvez résilier à tout moment dans les réglages d'abonnement de l'App Store ou de Google Play. Premium reste actif jusqu'à la fin de la période déjà payée. Supprimer l'app ou votre compte MemoGift ne résilie pas l'abonnement.</li>
  <li><strong>Remboursement</strong> : les demandes sont traitées par Apple ou Google, selon leurs règles. Vos droits légaux, dont un éventuel droit de rétractation, restent inchangés.</li>
  <li><strong>Après la fin de l'abonnement</strong> : tout ce que vous avez enregistré reste accessible. Les fonctions Premium s'arrêtent, et vous ne pouvez plus faire d'ajout au-delà des limites gratuites.</li>
  <li><strong>Changement de prix</strong> : Apple ou Google vous prévient à l'avance et vous demande votre accord lorsque la loi ou leurs règles l'exigent.</li>
</ul>

<h2>3. Votre compte</h2>
<ul>
  <li>Vous créez un compte avec une adresse e-mail valide et un mot de passe que vous gardez secret.</li>
  <li>Vous êtes responsable de ce qui est fait depuis votre compte.</li>
  <li>Vous pouvez supprimer votre compte à tout moment depuis l'app (Profil → Supprimer mon compte).</li>
</ul>

<h2>4. Vos contenus</h2>
<p>Les informations, photos et documents que vous enregistrez vous appartiennent. Vous nous autorisez seulement à les stocker et à les afficher pour vous, afin de faire fonctionner l'app. N'enregistrez que des contenus que vous avez le droit d'utiliser, et rien d'illégal. Si vous partagez une liste ou un bon, nous le montrons aussi aux personnes que vous avez choisies, ou à toute personne qui a le lien d'une liste.</p>

<h2>5. Les rappels</h2>
<p>MemoGift vous aide à ne rien oublier, mais ne peut pas garantir que chaque rappel arrive (notifications désactivées, téléphone éteint, réglages du système…). Vérifiez toujours la date de validité indiquée par l'émetteur du bon : vous restez responsable de l'utilisation de vos cadeaux à temps.</p>

<h2>6. Les cartes et bons cadeaux</h2>
<p>MemoGift n'émet, ne vend et n'échange aucune carte cadeau, et n'est liée à aucune enseigne. Les montants, codes et dates sont ceux que vous saisissez. Pour toute question sur un bon (solde, validité, utilisation), adressez-vous à l'enseigne qui l'a émis.</p>

<h2>7. Disponibilité</h2>
<p>Nous faisons de notre mieux pour que l'app fonctionne sans interruption et que vos données soient protégées, sans pouvoir le garantir à 100 %. L'app peut évoluer : de nouvelles fonctions peuvent être ajoutées, d'autres modifiées.</p>

<h2>8. Responsabilité</h2>
<p>Dans les limites permises par la loi, l'éditeur ne peut être tenu responsable d'une perte de valeur d'un bon cadeau (par exemple un bon expiré), ni des dommages indirects liés à l'utilisation de l'app. Rien dans ces conditions ne limite les droits que vous accorde la loi en tant que consommateur.</p>

<h2>9. Propriété</h2>
<p>Le nom MemoGift, le logo et l'app elle-même appartiennent à l'éditeur. Merci de ne pas les copier ni les réutiliser sans autorisation.</p>

<h2>10. Modifications</h2>
<p>Ces conditions peuvent évoluer. La date en haut de la page indique la dernière mise à jour ; en cas de changement important, nous vous préviendrons dans l'app.</p>

<h2>11. Droit applicable et contact</h2>
<p>Ces conditions sont soumises au droit français, sans vous priver de la protection que vous accordent les règles impératives du pays où vous résidez. Une question ? Écrivez-nous : {MAIL}.</p>
""",
        },
        "support": {
            "title": "Support",
            "body": f"""
<p class="lead">Une question, un souci, une idée pour améliorer MemoGift ? Écrivez-nous, nous répondons avec plaisir.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Support">Écrire à {EMAIL}</a></p>
<p>Pour aller plus vite, indiquez le modèle de votre téléphone et, si possible, une capture d'écran.</p>

<h2>Questions fréquentes</h2>
<details><summary>Comment ajouter un cadeau ?</summary>
<p>Dans « Mes cadeaux », touchez le bouton + en bas à droite. Seul le nom est obligatoire ; ajoutez la date de validité pour recevoir les rappels. Vous pouvez joindre jusqu'à 5 photos ou PDF et scanner le code du bon avec l'appareil photo.</p></details>
<details><summary>Quand vais-je recevoir les rappels ?</summary>
<p>1 mois, 1 semaine et 1 jour avant la date de validité de chaque cadeau. Vérifiez que les notifications sont autorisées dans l'app (Profil → Notifications) et dans les réglages de votre téléphone.</p></details>
<details><summary>J'ai oublié mon mot de passe</summary>
<p>Sur l'écran de connexion, touchez « Mot de passe oublié ? » et saisissez votre adresse e-mail : vous recevrez un lien pour en choisir un nouveau.</p></details>
<details><summary>Je n'ai pas reçu l'e-mail de confirmation</summary>
<p>Regardez dans vos courriers indésirables. Si vous ne le trouvez pas, écrivez-nous depuis l'adresse utilisée pour votre compte.</p></details>
<details><summary>Comment supprimer mon compte et mes données ?</summary>
<p>Dans l'app : Profil → Supprimer mon compte. Après deux confirmations, votre compte, vos cadeaux, envies, idées, photos et PDF sont définitivement effacés. Vous pouvez aussi nous le demander par e-mail.</p></details>
<details><summary>Mes données sont-elles en sécurité ?</summary>
<p>Oui : chaque utilisateur ne voit que ses propres données, les fichiers sont dans un espace privé et tout est chiffré pendant le transfert. Pas de publicité, pas de revente. Détails dans notre <a href="../privacy/">politique de confidentialité</a>.</p></details>
""",
        },
        "confirmed": {
            "title": "Adresse e-mail confirmée !",
            "text": "Merci ! Votre compte MemoGift est activé. Revenez dans l'app et connectez-vous avec votre adresse e-mail et votre mot de passe.",
        },
    },
    # ------------------------------------------------------------------ ENGLISH (UK)
    "en": {
        "lang_name": "English",
        "tagline": "Every gift matters",
        "nav": {"privacy": "Privacy", "terms": "Terms of use", "support": "Support"},
        "home": {
            "title": "MemoGift — Every gift matters",
            "description": "MemoGift keeps your gift cards and vouchers safe, reminds you before they expire and keeps your wishlist and gift ideas in one place.",
            "intro": "Never let a gift card expire again. MemoGift keeps your gift cards and vouchers, reminds you before they run out, and keeps your wishlist and gift ideas in one place.",
            "soon": "Coming soon to the App Store",
        },
        "privacy": {
            "title": "Privacy policy",
            "body": f"""
<p class="lead">MemoGift was built to keep your gifts — and your data — safe. This page explains, in plain words, what data the app uses, why, and what your rights are.</p>

<h2>Who is responsible for your data?</h2>
<p>The MemoGift app is published by {PUBLISHER}, as a private individual. For any question about your data: {MAIL}.</p>

<h2>The data we use</h2>
<h3>Your account</h3>
<ul>
  <li>Your email address and password (the password is encrypted: nobody can read it, not even us).</li>
  <li>Your first name and, if you add it, your last name.</li>
  <li>Your preferences: app language, reminders on or off.</li>
  <li>If you sign in with Apple or Google: the email address they share with us (with Apple, this may be a relay address if you choose to hide your email) and your name if they share it. We never receive your Apple or Google password.</li>
</ul>
<h3>What you save in the app</h3>
<ul>
  <li>Your gifts: name, code or reference, amount and currency, expiry date, “given by”, occasion, website, notes.</li>
  <li>Your wishlist and gift ideas, including the first names of the people you want to give something to.</li>
  <li>The photos and PDFs you attach (up to 5 per item).</li>
</ul>
<p>From version 1.2 of the app:</p>
<ul>
  <li>Your loved ones: first name or name, relationship, important dates (birthday, name day, wedding…) and the gift budgets you note.</li>
  <li>Your country and time zone, to work out holidays and send reminders at the right time.</li>
  <li>Your profile photo, if you add one. It is visible to the loved ones linked to your account.</li>
</ul>
<h3>Your contacts (optional, from version 1.2)</h3>
<p>If you choose to import dates, MemoGift reads the names and dates of your contacts on your phone. Only the names and dates you tick are saved in your account. Phone numbers, addresses and emails are not read. You can withdraw this permission at any time in your phone's settings.</p>
<h3>What you share</h3>
<p>Nothing is shared unless you choose to. A gift or list you share is visible to the loved ones you pick, with its photos and PDFs. A list shared by link is visible to anyone who has the link; you can turn the link off. If someone reserves a gift without an account, we save the first name they enter, and a key is kept in their browser so that they can cancel. If you add MemoGift to your calendar, your calendar service reads the dates you selected.</p>
<h3>What we don't use</h3>
<ul>
  <li>No advertising, no ad tracking, no selling of data.</li>
  <li>No location. Your contacts are only read if you ask for the import.</li>
  <li>The camera is only used to photograph a voucher or scan its code, when you choose to. Scanning happens on your phone.</li>
</ul>

<h2>Why we use this data</h2>
<ul>
  <li>To run the app: create your account, save and show your gifts, wishes and ideas on your devices.</li>
  <li>To remind you of your gifts' expiry dates, if you allow it.</li>
  <li>To answer your support requests.</li>
</ul>
<p>This processing is necessary to provide the service you asked for by creating your account (performance of a contract, Article 6(1)(b) GDPR).</p>

<h2>Where is your data stored?</h2>
<p>Your data and files are hosted by <strong>Supabase</strong>, our database and hosting provider, in a data centre located in the <strong>European Union (Ireland)</strong>. Supabase is bound by a GDPR-compliant data processing agreement. Each user can only access their own data and what their loved ones share with them: this is enforced by the database itself. Photos and PDFs are kept in private storage, reachable only through temporary links. Traffic between the app and the servers is encrypted (HTTPS).</p>
<p>Should any data be processed outside the European Union, this would only happen with the safeguards required by the GDPR (for example the European Commission's standard contractual clauses).</p>
<p>Reminders are scheduled on your phone or sent by our server, as a notification or by email (gifts and important dates). Notifications sent by our server go through Expo, then Apple or Google, which receive a technical identifier for the phone and the text of the message. No advertising or tracking server is involved.</p>
<h3>Our other service providers</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, France) sends the emails related to your account (sign-up confirmation, forgotten password, password changed) and, if you have switched them on, expiry reminders by email. Brevo only receives your email address, your first name and the content of these messages (for a reminder: name, balance and expiry date of the gifts concerned).</li>
  <li><strong>Apple</strong> and <strong>Google</strong>, if you choose to sign in with them: sign-in follows their own privacy rules. We only receive the information described above.</li>
  <li><strong>Expo</strong> (650 Industries, United States), the tool used to build the app, delivers app updates. To do so, it receives technical information (app version, phone and system type), unrelated to the content of your account.</li>
</ul>

<h2>How long we keep it</h2>
<p>Your data is kept for as long as your account exists. When you delete a gift, wish, idea or file, it is erased. When you delete your account (Profile → Delete my account), all your data and files are permanently erased.</p>

<h2>Your rights</h2>
<p>You can access, correct or delete your data at any time, ask to receive it in a readable format (portability) or object to its processing. Most of this can be done directly in the app. For anything else, email {MAIL}: we reply within one month.</p>
<p>If you believe your rights have not been respected, you can complain to your data protection authority — for example the ICO in the UK (<a href="https://ico.org.uk">ico.org.uk</a>) or the CNIL in France (<a href="https://www.cnil.fr">cnil.fr</a>).</p>

<h2>Changes</h2>
<p>If this policy changes, the date at the top of this page will be updated. For important changes, we will let you know in the app.</p>
""",
        },
        "terms": {
            "title": "Terms of use",
            "body": f"""
<p class="lead">By using MemoGift, you agree to these terms. We have kept them short and clear.</p>

<h2>1. The service</h2>
<p>MemoGift is an app that helps you keep track of your gift cards and vouchers, their expiry dates, your wishlist and your gift ideas. The app is published by {PUBLISHER}. It is free to use, with an optional subscription: MemoGift Premium.</p>

<h2>2. MemoGift Premium (optional subscription)</h2>
<p>The free version lets you save a limited number of gift cards, ideas, lists and loved ones with dates; the current limits are shown in the app. MemoGift Premium removes these limits and adds features: inviting your loved ones to link their account, choosing when you receive email reminders, seeing your dates in your calendar and tracking your gift budgets.</p>
<ul>
  <li><strong>Length and price</strong>: the subscription is monthly or yearly. Its price is shown in the app before any purchase. Payment is charged by Apple or Google to your App Store or Google Play account when you confirm the purchase.</li>
  <li><strong>Renewal</strong>: the subscription renews automatically for the same length of time, unless you cancel it at least 24 hours before the end of the current period.</li>
  <li><strong>Cancellation</strong>: you can cancel at any time in the subscription settings of the App Store or Google Play. Premium stays active until the end of the period you have paid for. Deleting the app or your MemoGift account does not cancel the subscription.</li>
  <li><strong>Refunds</strong>: requests are handled by Apple or Google, under their own rules. Your legal rights, including any right of withdrawal, are not affected.</li>
  <li><strong>When the subscription ends</strong>: everything you have saved remains accessible. Premium features stop, and you can no longer add items beyond the free limits.</li>
  <li><strong>Price changes</strong>: Apple or Google will let you know in advance and ask for your consent where the law or their rules require it.</li>
</ul>

<h2>3. Your account</h2>
<ul>
  <li>You create an account with a valid email address and a password you keep secret.</li>
  <li>You are responsible for what is done from your account.</li>
  <li>You can delete your account at any time from the app (Profile → Delete my account).</li>
</ul>

<h2>4. Your content</h2>
<p>The information, photos and documents you save belong to you. You only allow us to store and display them for you, so the app can work. Only save content you have the right to use, and nothing illegal. If you share a list or a gift card, we also show it to the people you have chosen, or to anyone who has the link to a list.</p>

<h2>5. Reminders</h2>
<p>MemoGift helps you remember, but cannot guarantee that every reminder will arrive (notifications turned off, phone switched off, system settings…). Always check the expiry date given by the issuer of the voucher: you remain responsible for using your gifts in time.</p>

<h2>6. Gift cards and vouchers</h2>
<p>MemoGift does not issue, sell or exchange gift cards, and is not affiliated with any retailer. Amounts, codes and dates are the ones you enter. For any question about a voucher (balance, validity, use), please contact the retailer that issued it.</p>

<h2>7. Availability</h2>
<p>We do our best to keep the app running smoothly and your data protected, but cannot guarantee it 100%. The app may evolve: new features may be added and others changed.</p>

<h2>8. Liability</h2>
<p>To the extent permitted by law, the publisher cannot be held liable for any loss of value of a gift card (for example an expired voucher), nor for indirect damage linked to the use of the app. Nothing in these terms limits the rights you have by law as a consumer.</p>

<h2>9. Ownership</h2>
<p>The MemoGift name, logo and the app itself belong to the publisher. Please do not copy or reuse them without permission.</p>

<h2>10. Changes</h2>
<p>These terms may change. The date at the top of this page shows the latest update; for important changes, we will let you know in the app.</p>

<h2>11. Governing law and contact</h2>
<p>These terms are governed by French law, without depriving you of the protection given by the mandatory rules of the country where you live. Any question? Email us: {MAIL}.</p>
""",
        },
        "support": {
            "title": "Support",
            "body": f"""
<p class="lead">A question, a problem, an idea to improve MemoGift? Write to us — we're happy to help.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Support">Email {EMAIL}</a></p>
<p>To help us answer faster, please tell us your phone model and, if possible, add a screenshot.</p>

<h2>Frequently asked questions</h2>
<details><summary>How do I add a gift?</summary>
<p>In “My gifts”, tap the + button at the bottom right. Only the name is required; add the expiry date to get reminders. You can attach up to 5 photos or PDFs and scan the voucher's code with your camera.</p></details>
<details><summary>When will I get reminders?</summary>
<p>1 month, 1 week and 1 day before each gift's expiry date. Check that notifications are allowed in the app (Profile → Notifications) and in your phone's settings.</p></details>
<details><summary>I forgot my password</summary>
<p>On the sign-in screen, tap “Forgot password?” and enter your email address: you'll receive a link to choose a new one.</p></details>
<details><summary>I didn't receive the confirmation email</summary>
<p>Check your spam or junk folder. If you can't find it, write to us from the address you used for your account.</p></details>
<details><summary>How do I delete my account and my data?</summary>
<p>In the app: Profile → Delete my account. After two confirmations, your account, gifts, wishes, ideas, photos and PDFs are permanently erased. You can also ask us by email.</p></details>
<details><summary>Is my data safe?</summary>
<p>Yes: each user only sees their own data, files are kept in private storage and everything is encrypted in transit. No ads, no selling of data. Details in our <a href="../privacy/">privacy policy</a>.</p></details>
""",
        },
        "confirmed": {
            "title": "Email address confirmed!",
            "text": "Thank you! Your MemoGift account is now active. Go back to the app and sign in with your email address and password.",
        },
    },
}


from texts_de_es_it import texts as _more  # noqa: E402

TEXTS.update(_more(PUBLISHER, MAIL, EMAIL))

# Mentions légales, suppression du compte sans l'app, 404 (texts_legal.py, 03/12/2026)
from texts_legal import NOT_FOUND, texts as _legal  # noqa: E402

for _l, _t in _legal(MAIL).items():
    TEXTS[_l]["nav"]["legal"] = _t["nav_legal"]
    TEXTS[_l]["nav"]["delete"] = _t["nav_delete"]
    TEXTS[_l]["legal"] = _t["legal"]
    TEXTS[_l]["delete"] = _t["delete"]
    TEXTS[_l]["privacy"]["body"] += _t["privacy_hosting"]
# Portugais, néerlandais, suédois, finnois, norvégien (25/12/2026) : un fichier par langue.
import importlib  # noqa: E402
from texts_legal import HOST_FR  # noqa: E402

NEW = {_l: importlib.import_module(f"texts_{_l}").texts(PUBLISHER, MAIL, EMAIL, HOST_FR) for _l in NEW_LANGS}
for _l, _t in NEW.items():
    TEXTS[_l] = {k: _t[k] for k in ("lang_name", "tagline", "updated", "updated_label", "nav", "home",
                                     "privacy", "terms", "support", "confirmed", "legal", "delete")}
    TEXTS[_l]["privacy"] = dict(_t["privacy"], body=_t["privacy"]["body"] + _t["privacy_hosting"])
    TERMS_UPDATED[_l] = _t["terms_updated"]
    OG_LOCALES[_l] = _t["og_locale"]
    NOT_FOUND[_l] = _t["not_found"]

for _l, _t in TEXTS.items():
    if "updated" in _t:
        UPDATED[_l] = _t["updated"]
UPDATED_LABEL = {"fr": "Dernière mise à jour :", "en": "Last updated:"}
UPDATED_LABEL.update({_l: _t["updated_label"] for _l, _t in TEXTS.items() if "updated_label" in _t})


GLOBE_SVG = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" '
             'stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9'
             'M12 3c-2.5 2.7-3.8 5.7-3.8 9s1.3 6.3 3.8 9"/></svg>')
CHEVRON_SVG = ('<svg class="chev" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" '
               'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>')


def page(lang: str, key: str, depth: int, title: str, description: str, content: str) -> str:
    t = TEXTS[lang]
    up = "../" * depth
    nav = t["nav"]
    # 25/12/2026 : menu déroulant (globe + nom de la langue écrit dans sa langue) au lieu de 10 pastilles.
    # <details> : s'ouvre et se ferme sans script ; le petit script ferme le menu quand on touche ailleurs.
    items = "".join(
        f'<a href="{up}{l}/{SLUGS[key]}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l == lang else ""}>'
        f'{TEXTS[l]["lang_name"]}<small>{l.upper()}</small></a>'
        for l in LANGS
    )
    pills = (
        f'<details class="langmenu"><summary aria-label="Language : {TEXTS[lang]["lang_name"]}">{GLOBE_SVG}'
        f'<span>{TEXTS[lang]["lang_name"]}</span>{CHEVRON_SVG}</summary><div class="langlist">{items}</div></details>'
        "<script>document.addEventListener('click',function(e){var d=document.querySelector('.langmenu');"
        "if(d&&d.open&&!d.contains(e.target))d.open=false;});</script>"
    )
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="https://memogift.com/{l}/{SLUGS[key]}">' for l in LANGS)
    # Version par défaut (aucune langue ne correspond) : l'anglais.
    alternates += f'<link rel="alternate" hreflang="x-default" href="https://memogift.com/en/{SLUGS[key]}">'
    canonical = f"https://memogift.com/{lang}/{SLUGS[key]}"
    # Image de l'aperçu du lien (WhatsApp…) dans la langue de la page (voir build_og.py).
    og_image = "og-image.png" if lang == "en" else f"og-image-{lang}.png"
    og = (
        f'<link rel="canonical" href="{canonical}">\n'
        f'<meta property="og:type" content="website">\n'
        f'<meta property="og:site_name" content="MemoGift">\n'
        f'<meta property="og:title" content="{escape(title)}">\n'
        f'<meta property="og:description" content="{escape(description)}">\n'
        f'<meta property="og:url" content="{canonical}">\n'
        f'<meta property="og:image" content="https://memogift.com/assets/{og_image}">\n'
        f'<meta property="og:image:width" content="1200">\n'
        f'<meta property="og:image:height" content="630">\n'
        f'<meta property="og:locale" content="{OG_LOCALES[lang]}">\n'
        f'<meta name="twitter:card" content="summary_large_image">'
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}" translate="no">
<head>
<meta charset="utf-8">
<!-- Le site existe déjà en 5 langues : pas de traduction automatique du navigateur
     (Chrome/Xiaomi retraduisait la page en français 2-3 s après le choix d'une autre langue). -->
<meta name="google" content="notranslate">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#5E0137">
{alternates}
{og}
<link rel="icon" type="image/png" href="{up}assets/favicon.png">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<header class="top">
  <a class="brand" href="{up}{lang}/"><img src="{up}assets/logo-256.webp" alt="" width="44" height="44"><span>MemoGift</span></a>
  <nav class="langs" aria-label="Language">{pills}</nav>
</header>
<main>
{content}
</main>
<footer>
  <span>© 2026 MemoGift</span>
  <a href="{up}{lang}/privacy/">{nav['privacy']}</a>
  <a href="{up}{lang}/terms/">{nav['terms']}</a>
  <a href="{up}{lang}/support/">{nav['support']}</a>
  <a href="{up}{lang}/legal/">{nav['legal']}</a>
  <a href="{up}{lang}/delete-account/">{nav['delete']}</a>
  <a href="mailto:{EMAIL}">{EMAIL}</a>
  {social_links(lang)}
</footer>
</body>
</html>
"""


def without_language_pills(html: str) -> str:
    """Pages ouvertes depuis un e-mail : la langue suit le navigateur, pas de pastilles."""
    import re
    html = re.sub(r'<nav class="langs".*?</nav>', "", html, flags=re.S)
    html = re.sub(r'<link rel="canonical"[^>]*>\n?', "", html)
    html = re.sub(r'<link rel="alternate" hreflang="x-default"[^>]*>', "", html)
    return re.sub(r'<meta property="og:url"[^>]*>\n?', "", html)


def write(path: str, html: str) -> None:
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    print("écrit :", path)


def write_shared_page(path: str, content: str, extra_head: str) -> None:
    """Page ouverte depuis un lien partagé (app, liste, invitation).

    La version anglaise reste à l'adresse habituelle (/app/, /list/, /invite/). Copies par langue
    (/fr/app/, /de/list/…) : même page, mais l'aperçu du lien (WhatsApp, Messages…) est dans la
    langue de celui qui partage (20/12/2026). Le texte de la page suit toujours le navigateur.
    """
    for lang in APP_LANGS:
        depth = 1 if lang == "en" else 2
        body = content if lang == "en" else content.replace("../", "../../")
        html = page(lang, "home", depth, "MemoGift", TEXTS[lang]["home"]["description"], body)
        html = html.replace('<link rel="alternate"', '<link rel="x-alt"').replace("</head>", extra_head + "</head>")
        write(path if lang == "en" else f"{lang}/{path}", without_language_pills(html))


# Réseaux sociaux (23/12/2026) : icône affichée en bas de page seulement si l'adresse est renseignée
# (pas d'icône vers une page qui n'existe pas encore).
FACEBOOK_URL = "https://www.facebook.com/profile.php?id=61585790440928"
INSTAGRAM_URL = "https://www.instagram.com/memogift_68/"
TIKTOK_URL = "https://www.tiktok.com/@memogift_68"
YOUTUBE_URL = "https://www.youtube.com/@memogift_app"

SOCIAL_ICONS = {
    "Facebook": '<path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/>',
    "Instagram": '<path d="M12 7.2A4.8 4.8 0 1 0 12 16.8 4.8 4.8 0 0 0 12 7.2zm0 7.9a3.1 3.1 0 1 1 0-6.2 3.1 3.1 0 0 1 0 6.2zM17.1 5.8a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2z"/><path d="M16.5 2h-9A5.5 5.5 0 0 0 2 7.5v9A5.5 5.5 0 0 0 7.5 22h9a5.5 5.5 0 0 0 5.5-5.5v-9A5.5 5.5 0 0 0 16.5 2zm3.7 14.5a3.7 3.7 0 0 1-3.7 3.7h-9a3.7 3.7 0 0 1-3.7-3.7v-9a3.7 3.7 0 0 1 3.7-3.7h9a3.7 3.7 0 0 1 3.7 3.7z"/>',
    "TikTok": '<path d="M16.6 2h-3.3v13.2a2.8 2.8 0 1 1-2.8-2.8c.3 0 .6 0 .8.1V9.1a6.2 6.2 0 1 0 5.3 6.1V8.6a7.9 7.9 0 0 0 4.4 1.3V6.6a4.5 4.5 0 0 1-4.4-4.6z"/>',
    "YouTube": '<path d="M22.5 7.2a2.8 2.8 0 0 0-2-2C18.8 4.7 12 4.7 12 4.7s-6.8 0-8.5.5a2.8 2.8 0 0 0-2 2A29 29 0 0 0 1 12a29 29 0 0 0 .5 4.8 2.8 2.8 0 0 0 2 2c1.7.5 8.5.5 8.5.5s6.8 0 8.5-.5a2.8 2.8 0 0 0 2-2A29 29 0 0 0 23 12a29 29 0 0 0-.5-4.8zM9.8 15.1V8.9l5.6 3.1z"/>',
}


FOLLOW_US = {"fr": "Suivez-nous", "en": "Follow us", "de": "Folge uns", "es": "Síguenos", "it": "Seguici"}
FOLLOW_US.update({_l: NEW[_l]["follow_us"] for _l in NEW_LANGS})


def social_links(lang: str = "en") -> str:
    # 24/12 : pastilles aux couleurs officielles de chaque réseau (avant : petites icônes grises).
    urls = {"Facebook": FACEBOOK_URL, "Instagram": INSTAGRAM_URL, "TikTok": TIKTOK_URL, "YouTube": YOUTUBE_URL}
    links = [
        f'<a class="sn sn-{name.lower()}" href="{url}" target="_blank" rel="noopener" aria-label="MemoGift sur {name}" title="{name}">'
        f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="currentColor">{SOCIAL_ICONS[name]}</svg></a>'
        for name, url in urls.items() if url
    ]
    return (f'<div class="social"><span class="follow">{FOLLOW_US.get(lang, FOLLOW_US["en"])}</span>{"".join(links)}</div>'
            if links else "")


# Badges officiels des stores (assets/badges/, fichiers d'Apple et de Google, à ne pas modifier).
# Affichés seulement quand APP_STORE_URL / PLAY_STORE_URL (plus bas) sont renseignés ;
# sinon : « Bientôt sur l'App Store et Google Play ».
STORE_ALT = {
    "en": ("Download on the App Store", "Get it on Google Play"),
    "fr": ("Télécharger dans l'App Store", "Disponible sur Google Play"),
    "de": ("Laden im App Store", "Jetzt bei Google Play"),
    "es": ("Consíguelo en el App Store", "Disponible en Google Play"),
    "it": ("Scarica su App Store", "Disponibile su Google Play"),
}
STORE_ALT.update({_l: NEW[_l]["store_alt"] for _l in NEW_LANGS})


def store_badges(lang: str, up: str, soon: str) -> str:
    apple_alt, google_alt = STORE_ALT[lang]
    badges = []
    if APP_STORE_URL:
        badges.append(f'<a href="{APP_STORE_URL}"><img class="badge-apple" src="{up}assets/badges/app-store-{lang}.svg" alt="{escape(apple_alt)}" width="138" height="46"></a>')
    if PLAY_STORE_URL:
        badges.append(f'<a href="{PLAY_STORE_URL}&amp;hl={lang}"><img class="badge-google" src="{up}assets/badges/google-play-{lang}.png" alt="{escape(google_alt)}" width="173" height="51"></a>')
    if not badges:
        return f'<p class="soon">{soon}</p>'
    # Google Play en ligne (22/12/2026), App Store pas encore : badge + « Bientôt sur l'App Store ».
    later = '' if APP_STORE_URL else f'<p class="soon">{soon}</p>'
    return f'<div class="stores">{"".join(badges)}</div>{later}'


# Vidéos de la page d'accueil (24/12/2026 en français ; 25/12 dans toutes les langues du site).
# Fichiers dans assets/videos/ (versions web, sans son) : <sujet>.mp4 pour le français, <sujet>-<code>.mp4 ailleurs.
# Une seule page par langue : sur /en/ et /pt/, la vidéo suit le navigateur (en-US → $, en-AU, pt-BR → R$),
# sinon la version par défaut (en-GB, pt) ; sans script, la version par défaut s'affiche.
HOME_VIDEOS = {
    "fr": {"title": "MemoGift en 30 secondes", "bon-cadeau": "Le bon cadeau oublié", "caisse": "La file à la caisse"},
    "en": {"title": "MemoGift in 30 seconds", "bon-cadeau": "The forgotten gift voucher", "caisse": "The checkout queue"},
    "de": {"title": "MemoGift in 30 Sekunden", "bon-cadeau": "Der vergessene Gutschein", "caisse": "Die Schlange an der Kasse"},
    "es": {"title": "MemoGift en 30 segundos", "bon-cadeau": "La tarjeta regalo olvidada", "caisse": "La cola en la caja"},
    "it": {"title": "MemoGift in 30 secondi", "bon-cadeau": "Il buono regalo dimenticato", "caisse": "La fila alla cassa"},
}
HOME_VIDEOS.update({_l: NEW[_l]["videos"] for _l in NEW_LANGS})
VIDEO_SLUGS = ["bon-cadeau", "caisse"]
VIDEO_DEFAULT = {"fr": "", "en": "-en-gb", "pt": "-pt"}  # autres langues : "-<langue>"
VIDEO_VARIANTS = {"en": {"en-us": "-en-us", "en-au": "-en-au"}, "pt": {"pt-br": "-pt-br"}}
GIFT_SVG = (
    '<svg viewBox="0 0 120 120" width="96" height="96" aria-hidden="true">'
    '<g class="lid"><rect x="14" y="34" width="92" height="22" rx="5" fill="#5E0137"/>'
    '<rect x="53" y="34" width="14" height="22" fill="#D9B45A"/>'
    '<path d="M60 34c-6-14-26-16-24-4 2 8 16 6 24 4zm0 0c6-14 26-16 24-4-2 8-16 6-24 4z" fill="none" stroke="#D9B45A" stroke-width="6" stroke-linejoin="round"/></g>'
    '<rect x="20" y="56" width="80" height="50" rx="5" fill="#7A1A52"/>'
    '<rect x="53" y="56" width="14" height="50" fill="#D9B45A"/></svg>'
)
PLAY_LABEL = {"fr": "Ouvrir", "en": "Open", "de": "Öffnen", "es": "Abrir", "it": "Apri"}
PLAY_LABEL.update({_l: NEW[_l]["play_label"] for _l in NEW_LANGS})


def home_videos(lang: str) -> str:
    v = HOME_VIDEOS.get(lang)
    if not v:
        return ""
    suffix = VIDEO_DEFAULT.get(lang, f"-{lang}")
    # 24/12 : plus de lecture automatique (deux vidéos en même temps, déroutant) :
    # chaque vidéo est un cadeau à ouvrir ; en ouvrir une arrête l'autre.
    figs = "".join(
        f'<figure class="vid"><div class="vbox">'
        f'<video data-slug="{slug}" src="../assets/videos/{slug}{suffix}.mp4" poster="../assets/videos/{slug}{suffix}.jpg" '
        f'playsinline preload="none" width="540" height="960" aria-label="{v[slug]}"></video>'
        f'<button type="button" class="gift" aria-label="{PLAY_LABEL[lang]} : {v[slug]}">{GIFT_SVG}'
        f'<span>{PLAY_LABEL[lang]}</span></button></div>'
        f'<figcaption>{v[slug]}</figcaption></figure>'
        for slug in VIDEO_SLUGS
    )
    variants = VIDEO_VARIANTS.get(lang)
    pick = ""
    if variants:
        # Version du pays du navigateur (anglais américain / australien, portugais du Brésil).
        rules = ",".join(f"'{k}':'{x}'" for k, x in variants.items())
        pick = (
            "var V={%s},n=(navigator.languages&&navigator.languages[0]||navigator.language||'').toLowerCase(),s=null;"
            "for(var k in V){if(n.indexOf(k)===0)s=V[k];}"
            "if(s)figs.forEach(function(f){var v=f.querySelector('video'),g=v.dataset.slug;"
            "v.src='../assets/videos/'+g+s+'.mp4';v.poster='../assets/videos/'+g+s+'.jpg';});" % rules
        )
    js = (
        "<script>(function(){var figs=[].slice.call(document.querySelectorAll('.videos .vid'));" + pick +
        "function stop(f){var v=f.querySelector('video');v.pause();f.classList.remove('open','opening');}"
        "figs.forEach(function(f){var v=f.querySelector('video'),b=f.querySelector('.gift');"
        "b.addEventListener('click',function(){figs.forEach(function(o){if(o!==f)stop(o);});"
        "f.classList.add('opening');setTimeout(function(){f.classList.add('open');v.currentTime=0;v.play();},"
        "matchMedia('(prefers-reduced-motion: reduce)').matches?0:450);});"
        "v.addEventListener('click',function(){stop(f);});"
        "v.addEventListener('ended',function(){stop(f);});});})();</script>"
    )
    return f'<section class="videos" aria-label="{v["title"]}"><h2>{v["title"]}</h2><div class="vrow">{figs}</div></section>{js}'


def build() -> None:
    for lang in LANGS:
        t = TEXTS[lang]
        h = t["home"]
        home = f"""<section class="hero">
  <img src="../assets/logo-256.webp" alt="MemoGift" width="128" height="128">
  <h1 class="wordmark">MemoGift</h1>
  <p class="tagline">{t['tagline']}</p>
  <p class="lead">{h['intro']}</p>
  {store_badges(lang, '../', h['soon'])}
</section>
{home_videos(lang)}
<section class="hero hero-end">
  <div class="links">
    <a href="privacy/">{t['nav']['privacy']}</a>
    <a href="terms/">{t['nav']['terms']}</a>
    <a href="support/">{t['nav']['support']}</a>
  </div>
</section>"""
        write(f"{lang}/index.html", page(lang, "home", 1, h["title"], h["description"], home))
        for key in ("privacy", "terms", "support", "legal", "delete"):
            p = t[key]
            label = UPDATED_LABEL[lang]
            # Conditions : inchangées depuis le 1er décembre ; confidentialité : 28 décembre (app 1.2 : proches, contacts, partage, notifications).
            date = TERMS_UPDATED[lang] if key == "terms" else UPDATED[lang]
            updated = "" if key in ("support", "legal", "delete") else f'<p class="updated">{label} {date}</p>'
            body = f'<article class="page"><h1>{p["title"]}</h1>{updated}{p["body"]}</article>'
            write(f"{lang}/{SLUGS[key]}index.html", page(lang, key, 2, f"{p['title']} — MemoGift", h["description"], body))

    # Accueil : anglais par défaut, français si le navigateur est en français.
    en_home = (ROOT / "en/index.html").read_text(encoding="utf-8")
    redirect = """<script>(function(){var l=(navigator.language||'').slice(0,2).replace(/^n[bn]$/,'no');var ok=%s;if(l!=='en'&&ok.indexOf(l)>=0){location.replace(l+'/');}})();</script>""" % (
        "[" + ",".join(f"'{l}'" for l in LANGS) + "]"
    )
    root_home = en_home.replace('href="../', 'href="').replace('src="../', 'src="').replace("</head>", redirect + "\n</head>")
    root_home = root_home.replace('href="privacy/"', 'href="en/privacy/"').replace('href="terms/"', 'href="en/terms/"').replace('href="support/"', 'href="en/support/"')
    write("index.html", root_home)

    # Page « E-mail confirmé » (lien de l'e-mail de confirmation Supabase) : langue du navigateur.
    variants = "".join(
        f'<div class="variant" lang="{l}" data-lang="{l}" hidden><h1>{TEXTS[l]["confirmed"]["title"]}</h1><p class="lead">{TEXTS[l]["confirmed"]["text"]}</p></div>'
        for l in LANGS
    )
    confirmed = f"""<section class="hero">
  <img src="../assets/logo-256.webp" alt="MemoGift" width="128" height="128">
  <div style="margin-top:22px">{variants}</div>
</section>
<script>(function(){{var l=(navigator.language||'en').slice(0,2).replace(/^n[bn]$/,'no');var el=document.querySelector('[data-lang="'+l+'"]')||document.querySelector('[data-lang="en"]');el.hidden=false;document.documentElement.lang=el.dataset.lang;}})();</script>"""
    html = page("en", "home", 1, "MemoGift", TEXTS["en"]["home"]["description"], confirmed)
    write("email-confirmed/index.html", without_language_pills(html.replace('<link rel="alternate"', '<link rel="x-alt"')))


SUPABASE_URL = "https://voeubdjbxgmiruywpmzl.supabase.co"
# Clé PUBLIQUE (« publishable ») : prévue pour être visible dans une app ou une page web.
# Les règles RLS de la base protègent les données. Ne jamais mettre ici la clé « secret » / service_role.
SUPABASE_PUBLISHABLE_KEY = "sb_publishable_yC3ymUuDT3WsFGkpCli47g_4_NT00q2"


def build_reset() -> None:
    """Page /reset-password/ : ouverte depuis l'e-mail « mot de passe oublié »."""
    import json
    from texts_reset import RESET

    texts_json = json.dumps(RESET, ensure_ascii=False)
    content = f"""<section class="hero" style="padding-top:8px">
  <img src="../assets/logo-256.webp" alt="MemoGift" width="128" height="128">
</section>
<article class="page">
  <div class="form" id="app">
    <h1 id="title"></h1>
    <p class="lead" id="intro"></p>
    <div class="alert" id="alert" hidden></div>
    <form id="form" novalidate hidden>
      <div class="field">
        <label for="pw" id="l-pw"></label>
        <div class="input-wrap"><input id="pw" type="password" autocomplete="new-password" required><button type="button" class="toggle" data-for="pw"></button></div>
        <p class="hint" id="rules"></p>
        <p class="error" id="e-pw" hidden></p>
      </div>
      <div class="field">
        <label for="pw2" id="l-pw2"></label>
        <div class="input-wrap"><input id="pw2" type="password" autocomplete="new-password" required><button type="button" class="toggle" data-for="pw2"></button></div>
        <p class="error" id="e-pw2" hidden></p>
      </div>
      <button class="button" id="save" type="submit"></button>
    </form>
  </div>
</article>
<script>
(function () {{
  var SUPABASE_URL = {json.dumps(SUPABASE_URL)};
  var KEY = {json.dumps(SUPABASE_PUBLISHABLE_KEY)};
  var T = {texts_json};
  // Langue de l'app transmise dans le lien de l'e-mail (?l=fr), sinon celle du navigateur.
  var lang = (new URLSearchParams(location.search).get('l') || navigator.language || 'en').slice(0, 2);
  var t = T[lang] || T.en;
  document.documentElement.lang = T[lang] ? lang : 'en';
  var $ = function (id) {{ return document.getElementById(id); }};

  // Le lien de l'e-mail arrive avec « #access_token=…&type=recovery » (ou une erreur).
  var params = new URLSearchParams((location.hash || '').replace(/^#/, ''));
  var query = new URLSearchParams(location.search);
  var token = params.get('access_token');
  var type = params.get('type');
  var errorCode = params.get('error_code') || query.get('error_code') || params.get('error') || query.get('error');
  // On retire le jeton de la barre d'adresse (il ne doit pas rester dans l'historique).
  if (location.hash || location.search) history.replaceState(null, '', location.pathname);

  $('title').textContent = t.title;
  $('intro').textContent = t.intro;
  $('l-pw').textContent = t.password;
  $('l-pw2').textContent = t.confirm;
  $('rules').textContent = t.rules;
  $('save').textContent = t.save;
  document.querySelectorAll('.toggle').forEach(function (b) {{
    b.textContent = t.show;
    b.addEventListener('click', function () {{
      var input = $(b.dataset.for);
      var hidden = input.type === 'password';
      input.type = hidden ? 'text' : 'password';
      b.textContent = hidden ? t.hide : t.show;
    }});
  }});

  function alertMsg(msg) {{ $('alert').className = 'alert'; $('alert').textContent = msg; $('alert').hidden = !msg; }}
  function infoMsg(msg) {{ alertMsg(msg); $('alert').className = 'note'; }}
  function fieldErr(id, msg) {{ $(id).textContent = msg || ''; $(id).hidden = !msg; }}

  if (errorCode) {{ alertMsg(t.expired); return; }}
  if (!token || type !== 'recovery') {{ alertMsg(t.invalid); return; }}
  $('form').hidden = false;

  $('form').addEventListener('submit', function (ev) {{
    ev.preventDefault();
    alertMsg('');
    var pw = $('pw').value, pw2 = $('pw2').value;
    var weak = pw.length < 8 || !/[A-Z]/.test(pw) || !/[a-z]/.test(pw) || !/[0-9]/.test(pw);
    fieldErr('e-pw', weak ? t.weak : '');
    fieldErr('e-pw2', !weak && pw !== pw2 ? t.mismatch : '');
    if (weak || pw !== pw2) return;

    $('save').disabled = true;
    fetch(SUPABASE_URL + '/auth/v1/user', {{
      method: 'PUT',
      headers: {{ 'apikey': KEY, 'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json' }},
      body: JSON.stringify({{ password: pw }})
    }}).then(function (res) {{
      return res.json().catch(function () {{ return {{}}; }}).then(function (body) {{
        if (res.ok) {{
          // Mot de passe changé : on ferme la session ouverte par le lien.
          fetch(SUPABASE_URL + '/auth/v1/logout?scope=local', {{ method: 'POST', headers: {{ 'apikey': KEY, 'Authorization': 'Bearer ' + token }} }}).catch(function () {{}});
          token = null;
          $('form').hidden = true;
          $('title').textContent = t.done_title;
          $('intro').textContent = t.done_text;
          return;
        }}
        var code = body.error_code || body.code || '';
        // Même mot de passe que l'actuel : pas une erreur, la personne peut déjà se connecter avec.
        if (code === 'same_password') infoMsg(t.same);
        else if (code === 'weak_password') alertMsg(t.weak);
        else if (res.status === 401 || res.status === 403 || code === 'session_expired' || code === 'bad_jwt') alertMsg(t.expired);
        else alertMsg(t.network);
        $('save').disabled = false;
      }});
    }}).catch(function () {{ alertMsg(t.network); $('save').disabled = false; }});
  }});
}})();
</script>"""
    html = page("en", "home", 1, "MemoGift", TEXTS["en"]["home"]["description"], content)
    html = html.replace('<link rel="alternate"', '<link rel="x-alt"').replace("</head>", '<meta name="robots" content="noindex">\n</head>')
    write("reset-password/index.html", without_language_pills(html))


def build_unsubscribe() -> None:
    """Page /unsubscribe/ : ouverte depuis le lien en bas des e-mails de rappel (MVP2).
    La désinscription ne se fait qu'après un clic sur le bouton (les antivirus des
    messageries ouvrent les liens des e-mails tout seuls). Langue : paramètre l=
    du lien, sinon celle du navigateur."""
    import json
    from texts_unsubscribe import UNSUBSCRIBE

    texts_json = json.dumps(UNSUBSCRIBE, ensure_ascii=False)
    content = f"""<section class="hero" style="padding-top:8px">
  <img src="../assets/logo-256.webp" alt="MemoGift" width="128" height="128">
</section>
<article class="page">
  <div class="form" id="app">
    <h1 id="title"></h1>
    <p class="lead" id="intro"></p>
    <div class="alert" id="alert" hidden></div>
    <button class="button" id="confirm" type="button" hidden></button>
  </div>
</article>
<script>
(function () {{
  var URL_FN = {json.dumps(SUPABASE_URL + "/functions/v1/email-unsubscribe")};
  var T = {texts_json};
  var query = new URLSearchParams(location.search);
  var lang = (query.get('l') || navigator.language || 'en').slice(0, 2);
  var t = T[lang] || T.en;
  document.documentElement.lang = T[lang] ? lang : 'en';
  var $ = function (id) {{ return document.getElementById(id); }};
  var u = query.get('u'), tok = query.get('t');
  // Le lien personnel ne reste pas dans la barre d'adresse ni dans l'historique.
  if (location.search) history.replaceState(null, '', location.pathname);

  $('title').textContent = t.title;
  $('intro').textContent = t.intro;
  $('confirm').textContent = t.confirm;
  function alertMsg(msg) {{ $('alert').textContent = msg; $('alert').hidden = !msg; }}

  if (!u || !tok) {{ $('intro').hidden = true; alertMsg(t.invalid); return; }}
  $('confirm').hidden = false;

  $('confirm').addEventListener('click', function () {{
    alertMsg('');
    $('confirm').disabled = true;
    fetch(URL_FN, {{
      method: 'POST',
      headers: {{ 'Content-Type': 'application/json' }},
      body: JSON.stringify({{ u: u, t: tok }})
    }}).then(function (res) {{
      if (res.ok) {{
        $('confirm').hidden = true;
        $('title').textContent = t.done_title;
        $('intro').textContent = t.done_text;
        return;
      }}
      if (res.status === 400) {{ $('confirm').hidden = true; $('intro').hidden = true; alertMsg(t.invalid); return; }}
      alertMsg(t.network);
      $('confirm').disabled = false;
    }}).catch(function () {{ alertMsg(t.network); $('confirm').disabled = false; }});
  }});
}})();
</script>"""
    html = page("en", "home", 1, "MemoGift", TEXTS["en"]["home"]["description"], content)
    html = html.replace('<link rel="alternate"', '<link rel="x-alt"').replace("</head>", '<meta name="robots" content="noindex">\n</head>')
    write("unsubscribe/index.html", without_language_pills(html))


# Liens des stores pour la page /app/. Laisser vide tant que l'app n'est pas publiée :
# la page affiche alors « Bientôt sur l'App Store et Google Play ».
# App Store : lien « https://apps.apple.com/app/idXXXXXXXXXX » (App Store Connect → Informations sur l'app → Apple ID).
APP_STORE_URL = "https://apps.apple.com/app/id6841156335"
# Google Play : https://play.google.com/store/apps/details?id=com.memogift.app (une fois l'app publiée).
PLAY_STORE_URL = "https://play.google.com/store/apps/details?id=com.memogift.app"
APP_SCHEME = "memogift://"
ANDROID_PACKAGE = "com.memogift.app"

# « MemoGift Test » (com.memogift.app.test), installée à côté de la vraie app chez les testeurs.
# Les pages /app/ et /invite/ montrent un 2e bouton seulement sur un téléphone où l'on a ouvert
# une fois memogift.com/app/?test=1 (gardé dans ce navigateur ; ?test=0 pour l'enlever).
import json  # noqa: E402

TEST_APP_JSON = json.dumps(
    {
        "scheme": "memogift-test",
        "package": "com.memogift.app.test",
        "label": {
            "en": "Open in MemoGift Test",
            "fr": "Ouvrir dans MemoGift Test",
            "de": "In MemoGift Test öffnen",
            "es": "Abrir en MemoGift Test",
            "it": "Apri in MemoGift Test",
        },
    },
    ensure_ascii=False,
)
TEST_BUTTON_HTML = '<a class="button" id="open-test" href="#" style="width:100%;box-sizing:border-box;text-align:center;margin-top:12px;background:#8A6A1F" hidden></a>'
TEST_BUTTON_JS = """  // Testeurs : 2e bouton vers « MemoGift Test » (voir TEST_APP_JSON dans build.py).
  var TEST = __TEST__;
  var tester = query.get('test') === '1';
  try {
    if (tester) localStorage.setItem('memogift.testApp', '1');
    else if (query.get('test') === '0') localStorage.removeItem('memogift.testApp');
    else tester = localStorage.getItem('memogift.testApp') === '1';
  } catch (e) {}
  function testButton(path) {
    if (!tester) return;
    $('open-test').textContent = TEST.label[lang] || TEST.label.en;
    $('open-test').href = android
      ? 'intent://' + path + '#Intent;scheme=' + TEST.scheme + ';package=' + TEST.package +
        ';S.browser_fallback_url=' + encodeURIComponent(location.origin + '/') + ';end'
      : TEST.scheme + '://' + path;
    $('open-test').hidden = false;
  }
""".replace("__TEST__", TEST_APP_JSON)


def build_open_app() -> None:
    """Page /app/ : ouverte depuis le bouton « Ouvrir MemoGift » des e-mails de rappel.
    Gmail et Outlook bloquent les liens memogift:// dans les e-mails : on passe par cette
    page, qui ouvre l'app (bouton) ou propose le store. Sur Android, l'app est ouverte
    tout de suite si elle est installée (lien « intent », avec repli vers Google Play).
    Langue : paramètre l= du lien, sinon celle du navigateur.
    Écran de l'app (14/12/2026) : paramètre to= (gift/<id>, gifts, dates/<id>, dates) → la
    fiche du bon ou de la date s'ouvre directement (memogift://gift/<id>) ; sinon l'accueil."""
    import json
    from texts_open_app import OPEN_APP

    texts_json = json.dumps(OPEN_APP, ensure_ascii=False)
    content = f"""<section class="hero" style="padding-top:8px">
  <img src="../assets/logo-256.webp" alt="MemoGift" width="128" height="128">
</section>
<article class="page">
  <div class="form" id="app" style="text-align:center">
    <h1 id="title"></h1>
    <p class="lead" id="intro"></p>
    <a class="button" id="open" href="#" style="width:100%;box-sizing:border-box;text-align:center" hidden></a>
    {TEST_BUTTON_HTML}
    <p class="hint" id="no-app" style="margin-top:28px" hidden></p>
    <div id="stores" class="stores" style="margin-top:10px"></div>
    <p class="soon" id="soon" hidden></p>
  </div>
</article>
<script>
(function () {{
  var T = {texts_json};
  var APP_STORE = {json.dumps(APP_STORE_URL)};
  var PLAY_STORE = {json.dumps(PLAY_STORE_URL)};
  var SCHEME = {json.dumps(APP_SCHEME)};
  var PACKAGE = {json.dumps(ANDROID_PACKAGE)};
  var query = new URLSearchParams(location.search);
  var lang = (query.get('l') || navigator.language || 'en').slice(0, 2);
  var t = T[lang] || T.en;
  document.documentElement.lang = T[lang] ? lang : 'en';
  var $ = function (id) {{ return document.getElementById(id); }};
  var ua = navigator.userAgent || '';
  var ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var android = /Android/.test(ua);
{TEST_BUTTON_JS}
  $('title').textContent = t.title;
  // Badges officiels (assets/badges/) dans la langue de la page.
  var badgeLang = T[lang] ? lang : 'en';
  function store(url, label, file, cls) {{
    var a = document.createElement('a');
    a.href = url;
    var img = document.createElement('img');
    img.src = '../assets/badges/' + file + '-' + badgeLang + (file === 'app-store' ? '.svg' : '.png');
    img.alt = label; img.className = cls;
    a.appendChild(img);
    $('stores').appendChild(a);
  }}
  function stores() {{
    var shown = false;
    if (APP_STORE && !android) {{ store(APP_STORE, t.ios, 'app-store', 'badge-apple'); shown = true; }}
    if (PLAY_STORE && !ios) {{ store(PLAY_STORE + '&hl=' + (T[lang] ? lang : 'en'), t.android, 'google-play', 'badge-google'); shown = true; }}
    if (!shown) {{ $('soon').textContent = t.soon; $('soon').hidden = false; }}
  }}

  if (!ios && !android) {{ $('intro').textContent = t.desktop; stores(); return; }}

  // Écran à ouvrir dans l'app (seulement les formes connues : rien d'autre ne passe).
  var to = query.get('to') || '';
  var ID = '[0-9a-f]{{8}}-[0-9a-f]{{4}}-[0-9a-f]{{4}}-[0-9a-f]{{4}}-[0-9a-f]{{12}}';
  // open-list/<lien> : lien d'une liste partagée, ouvert dans l'app (proche relié, 20/12).
  // add-date/<occasion>/<jour>/<mois>/<année ou 0>/<0|1>/<nom>[/<occasion libre>] : « Partager cette date » (20/12).
  var ADD = 'add-date/[a-z_]{{3,40}}/[0-9]{{1,2}}/[0-9]{{1,2}}/[0-9]{{1,4}}/[01]/[^/?#]{{1,400}}(/[^/?#]{{1,250}})?';
  if (!new RegExp('^(gifts|dates|christmas|gift/' + ID + '|dates/' + ID + '|open-list/[A-Za-z0-9_-]{{16,64}}|' + ADD + ')$').test(to)) to = '';
  var link = SCHEME + to;
  if (android) {{
    var fallback = PLAY_STORE ? PLAY_STORE + '&hl=' + (T[lang] ? lang : 'en') : location.origin + '/' + (T[lang] ? lang : 'en') + '/';
    link = 'intent://' + to + '#Intent;scheme=' + SCHEME.replace('://', '') + ';package=' + PACKAGE +
      ';S.browser_fallback_url=' + encodeURIComponent(fallback) + ';end';
  }}
  $('intro').textContent = t.intro;
  $('open').textContent = t.open;
  $('open').href = link;
  $('open').hidden = false;
  testButton(to);
  $('no-app').textContent = t.no_app;
  $('no-app').hidden = false;
  stores();
  // Android : l'app s'ouvre tout de suite si elle est installée (sinon Chrome suit le repli).
  // Testeurs : pas d'ouverture automatique, pour laisser le choix entre les deux apps.
  if (android && PLAY_STORE && !tester) location.href = link;
}})();
</script>"""
    write_shared_page("app/index.html", content, '<meta name="robots" content="noindex">\n')


def build_invite() -> None:
    """Page /invite/?c=CODE : lien envoyé par le bouton « Inviter » de la fiche d'un proche
    (app, MVP2, chantier 4a). Ouvre l'app sur l'écran d'invitation (memogift://invite/CODE),
    sinon affiche le code à taper dans l'app après l'avoir installée.
    Langue : paramètre l= du lien, sinon celle du navigateur."""
    import json
    from texts_invite import INVITE

    texts_json = json.dumps(INVITE, ensure_ascii=False)
    content = f"""<section class="hero" style="padding-top:8px">
  <img src="../assets/logo-256.webp" alt="MemoGift" width="128" height="128">
</section>
<article class="page">
  <div class="form" id="app" style="text-align:center">
    <h1 id="title"></h1>
    <p class="lead" id="intro"></p>
    <div class="alert" id="alert" hidden></div>
    <a class="button" id="open" href="#" style="width:100%;box-sizing:border-box;text-align:center" hidden></a>
    {TEST_BUTTON_HTML}
    <div id="code-box" style="margin-top:22px" hidden>
      <p class="hint" id="code-label" style="margin:0"></p>
      <p id="code" style="font-size:28px;font-weight:700;letter-spacing:3px;margin:6px 0 0"></p>
    </div>
    <p class="hint" id="no-app" style="margin-top:28px" hidden></p>
    <div id="stores" class="stores" style="margin-top:10px"></div>
    <p class="soon" id="soon" hidden></p>
  </div>
</article>
<script>
(function () {{
  var T = {texts_json};
  var APP_STORE = {json.dumps(APP_STORE_URL)};
  var PLAY_STORE = {json.dumps(PLAY_STORE_URL)};
  var SCHEME = {json.dumps(APP_SCHEME)};
  var PACKAGE = {json.dumps(ANDROID_PACKAGE)};
  var query = new URLSearchParams(location.search);
  var lang = (query.get('l') || navigator.language || 'en').slice(0, 2);
  var t = T[lang] || T.en;
  document.documentElement.lang = T[lang] ? lang : 'en';
  var $ = function (id) {{ return document.getElementById(id); }};
  var ua = navigator.userAgent || '';
  var ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var android = /Android/.test(ua);
{TEST_BUTTON_JS}  // Code : 8 caractères sans 0/O, 1/I/L (même règle que l'app).
  var code = (query.get('c') || '').replace(/[^A-Za-z0-9]/g, '').toUpperCase();

  $('title').textContent = t.title;
  if (!/^[A-Z2-9]{{8}}$/.test(code)) {{ $('alert').textContent = t.invalid; $('alert').hidden = false; return; }}

  $('intro').textContent = t.intro;
  $('code-label').textContent = t.code_label;
  $('code').textContent = code.slice(0, 4) + '-' + code.slice(4);
  $('code-box').hidden = false;

  var badgeLang = T[lang] ? lang : 'en';
  function store(url, label, file, cls) {{
    var a = document.createElement('a');
    a.href = url;
    var img = document.createElement('img');
    img.src = '../assets/badges/' + file + '-' + badgeLang + (file === 'app-store' ? '.svg' : '.png');
    img.alt = label; img.className = cls;
    a.appendChild(img);
    $('stores').appendChild(a);
  }}
  function stores() {{
    var shown = false;
    if (APP_STORE && !android) {{ store(APP_STORE, t.ios, 'app-store', 'badge-apple'); shown = true; }}
    if (PLAY_STORE && !ios) {{ store(PLAY_STORE + '&hl=' + (T[lang] ? lang : 'en'), t.android, 'google-play', 'badge-google'); shown = true; }}
    if (!shown) {{ $('soon').textContent = t.soon; $('soon').hidden = false; }}
  }}
  $('no-app').textContent = t.no_app;
  $('no-app').hidden = false;

  if (!ios && !android) {{ $('intro').textContent = t.intro + ' ' + t.desktop; stores(); return; }}

  var link = SCHEME + 'invite/' + code;
  if (android) {{
    var fallback = PLAY_STORE ? PLAY_STORE + '&hl=' + (T[lang] ? lang : 'en') : location.href;
    link = 'intent://invite/' + code + '#Intent;scheme=' + SCHEME.replace('://', '') + ';package=' + PACKAGE +
      ';S.browser_fallback_url=' + encodeURIComponent(fallback) + ';end';
  }}
  $('open').textContent = t.open;
  $('open').href = link;
  $('open').hidden = false;
  testButton('invite/' + code);
  stores();
}})();
</script>"""
    write_shared_page("invite/index.html", content, '<meta name="robots" content="noindex">\n')


def build_shared_list() -> None:
    """Page /list/?t=… : une wishlist partagée par lien (app, MVP2, chantier 4d), lisible sans l'app.
    Les données passent par la fonction Supabase « public-list » (jamais directement par la base).
    On peut réserver un cadeau avec son prénom ; une clé tirée au hasard, gardée dans ce navigateur,
    permet ensuite d'annuler ou de changer « Prévenir ». Tout le texte venant des listes est inséré
    avec textContent (jamais en HTML). Langue : paramètre l= du lien, sinon celle du navigateur."""
    import json
    from texts_shared_list import OCCASIONS, SHARED_LIST

    texts_json = json.dumps(SHARED_LIST, ensure_ascii=False)
    occ_json = json.dumps(OCCASIONS, ensure_ascii=False)
    content = f"""<style>
  .sl-items {{ display: grid; gap: 14px; margin-top: 18px; text-align: left; }}
  .sl-item {{ background: #fff; border: 1px solid #E6DCD3; border-radius: 16px; padding: 16px; display: grid; gap: 6px; }}
  .sl-name {{ font-weight: 700; font-size: 17px; color: #2B1622; margin: 0; }}
  .sl-meta {{ color: #6E5A64; font-size: 14px; margin: 0; }}
  .sl-notes {{ font-size: 15px; margin: 2px 0 0; white-space: pre-line; }}
  .sl-files {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 4px; }}
  .sl-files img, .sl-pdf {{ width: 76px; height: 76px; border-radius: 10px; object-fit: cover; background: #EBDDE3; }}
  .sl-pdf {{ display: flex; align-items: center; justify-content: center; font-weight: 700; color: #5E0137; text-decoration: none; border: 1px solid #E6DCD3; }}
  .sl-taken {{ background: #F7F3EE; border-radius: 12px; padding: 10px; text-align: center; color: #6E5A64; font-weight: 700; margin: 6px 0 0; }}
  .sl-mine {{ background: #FDF6EC; border: 1px solid #D9B45A; border-radius: 12px; padding: 12px; display: grid; gap: 6px; margin-top: 6px; }}
  .sl-mine strong {{ color: #5E0137; }}
  .sl-actions {{ display: flex; flex-wrap: wrap; gap: 6px 16px; }}
  .sl-link {{ background: none; border: 0; padding: 0; color: #5E0137; font: inherit; font-weight: 700; text-decoration: underline; cursor: pointer; }}
  .sl-form {{ display: grid; gap: 10px; margin-top: 8px; }}
  .sl-form input[type=text] {{ font: inherit; padding: 12px; border: 1px solid #E6DCD3; border-radius: 12px; }}
  .sl-form label {{ display: flex; gap: 8px; align-items: flex-start; font-size: 15px; }}
  .sl-error {{ color: #A3221A; font-weight: 600; margin: 0; }}
  .sl-app {{ margin-top: 30px; }}
</style>
<section class="hero" style="padding-top:8px">
  <img src="../assets/logo-256.webp" alt="MemoGift" width="96" height="96">
</section>
<article class="page">
  <div class="form" id="app" style="text-align:center">
    <p class="hint" id="owner" style="text-transform:uppercase;letter-spacing:.08em;font-weight:700;margin:0"></p>
    <h1 id="title"></h1>
    <p class="lead" id="intro" hidden></p>
    <p class="hint" id="in-app" hidden style="margin:4px 0 0"><a id="in-app-link" href="#" style="font-weight:700;text-decoration:underline"></a><br><span id="in-app-hint"></span></p>
    <div class="alert" id="alert" hidden></div>
    <p class="hint" id="empty" hidden></p>
    <div class="sl-items" id="items"></div>
    <div class="sl-app" id="app-promo" hidden style="margin-top:28px;padding-top:20px;border-top:1px solid #E8DCD3">
      <h2 id="app-title" style="margin:0 0 6px"></h2>
      <p class="hint" id="app-text"></p>
      <p style="margin:8px 0 0"><a id="app-discover" href="../" style="font-weight:700;text-decoration:underline"></a></p>
      <div id="stores" class="stores" style="margin-top:10px"></div>
      <p class="soon" id="soon" hidden></p>
    </div>
  </div>
</article>
<script>
(function () {{
  var FN = {json.dumps(SUPABASE_URL + "/functions/v1/public-list")};
  var T = {texts_json};
  var OCC = {occ_json};
  var APP_STORE = {json.dumps(APP_STORE_URL)};
  var PLAY_STORE = {json.dumps(PLAY_STORE_URL)};
  var query = new URLSearchParams(location.search);
  var lang = (query.get('l') || navigator.language || 'en').slice(0, 2);
  if (!T[lang]) lang = 'en';
  var t = T[lang];
  document.documentElement.lang = lang;
  var $ = function (id) {{ return document.getElementById(id); }};
  var token = query.get('t') || '';
  var owner = '';
  var manager = '';
  var forOther = false; /* liste « pour quelqu'un d'autre » (SQL 047) : l'organisateur est prévenu */

  // Clé de ce navigateur (pour retrouver et annuler sa réservation) et prénom déjà saisi.
  function store(key, value) {{ try {{ if (value === undefined) return localStorage.getItem(key); localStorage.setItem(key, value); }} catch (e) {{ return null; }} }}
  var guest = store('memogift.guestKey');
  if (!guest || !/^[A-Za-z0-9_-]{{16,80}}$/.test(guest)) {{
    var bytes = new Uint8Array(24);
    crypto.getRandomValues(bytes);
    guest = btoa(String.fromCharCode.apply(null, bytes)).replace(/\\+/g, '-').replace(/\\//g, '_').replace(/=+$/, '');
    store('memogift.guestKey', guest);
  }}

  function fill(s, vars) {{ return s.replace(/\\{{(\\w+)\\}}/g, function (m, k) {{ return vars[k] != null ? vars[k] : m; }}); }}
  function el(tag, cls, text) {{ var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }}
  function tag(x) {{ return (OCC[lang] && OCC[lang][x]) || (/^occasion_/.test(x) ? x.slice(9).replace(/_/g, ' ') : x); }}
  function alertMsg(msg) {{ $('alert').textContent = msg || ''; $('alert').hidden = !msg; }}
  function money(n, cur) {{ try {{ return new Intl.NumberFormat(lang, {{ style: 'currency', currency: cur }}).format(n); }} catch (e) {{ return n + ' ' + cur; }} }}

  function call(body) {{
    body.t = token; body.k = guest;
    return fetch(FN, {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify(body) }})
      .then(function (res) {{ return res.json().catch(function () {{ return {{}}; }}).then(function (data) {{ data.status = res.status; return data; }}); }});
  }}

  function errorText(code) {{
    if (code === 'wish_taken') return t.error_taken;
    if (code === 'name_required') return t.name_required;
    if (code === 'link_invalid') return t.invalid;
    return t.network;
  }}

  function act(body, errBox) {{
    return call(body).then(function (r) {{
      if (r.error) {{ if (errBox) {{ errBox.textContent = errorText(r.error); errBox.hidden = false; }} else alertMsg(errorText(r.error)); if (r.error === 'wish_taken') load(); return; }}
      load();
    }}).catch(function () {{ if (errBox) {{ errBox.textContent = t.network; errBox.hidden = false; }} else alertMsg(t.network); }});
  }}

  function reserveForm(card, item, button) {{
    button.hidden = true;
    var form = el('form', 'sl-form');
    form.appendChild(el('p', 'sl-name', fill(t.form_title, {{ item: item.name }})));
    var name = el('input');
    name.type = 'text'; name.maxLength = 60; name.autocomplete = 'given-name';
    name.placeholder = t.form_name; name.setAttribute('aria-label', t.form_name);
    name.value = store('memogift.guestName') || '';
    form.appendChild(name);
    var label = el('label');
    var box = el('input'); box.type = 'checkbox';
    if (forOther) {{
      form.appendChild(el('p', 'sl-meta', fill(t.form_other, {{ name: owner, manager: manager }})));
    }} else {{
      label.appendChild(box); label.appendChild(el('span', null, fill(t.form_notify, {{ name: owner }})));
      form.appendChild(label);
    }}
    var err = el('p', 'sl-error'); err.hidden = true; form.appendChild(err);
    var ok = el('button', 'button', t.form_ok); ok.type = 'submit';
    var back = el('button', 'sl-link', t.form_cancel); back.type = 'button';
    back.onclick = function () {{ form.remove(); button.hidden = false; }};
    form.appendChild(ok); form.appendChild(back);
    form.onsubmit = function (e) {{
      e.preventDefault();
      var v = name.value.replace(/\\s+/g, ' ').trim();
      if (!v) {{ err.textContent = t.name_required; err.hidden = false; return; }}
      store('memogift.guestName', v);
      ok.disabled = true;
      act({{ action: 'reserve', wish: item.id, name: v, notify: box.checked }}, err).then(function () {{ ok.disabled = false; }});
    }};
    card.appendChild(form);
    name.focus();
  }}

  function render(list) {{
    owner = list.owner_name || '';
    manager = list.manager_name || '';
    forOther = !!list.for_other;
    $('owner').textContent = fill(t.owner, {{ name: owner }});
    var title = list.name ? (/^occasion_/.test(list.name) ? tag(list.name) : list.name) : t.default_list;
    $('title').textContent = title;
    document.title = title + ' · MemoGift';
    $('intro').textContent = forOther ? fill(t.intro_other, {{ name: owner, manager: manager }}) : fill(t.intro, {{ name: owner }});
    $('intro').hidden = false;
    // Téléphone : « Vous avez MemoGift ? Ouvrir dans l'app » → /app/ → l'app (réserver avec son compte, 20/12).
    var ua = navigator.userAgent || '';
    if (/iPhone|iPad|iPod|Android/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)) {{
      $('in-app-link').textContent = t.in_app + ' \u203a';
      // Lien envoyé depuis MemoGift Test (&test=1, 21/12) : la page /app/ montre « Ouvrir dans MemoGift Test ».
      $('in-app-link').href = '../app/?to=open-list/' + encodeURIComponent(token) + '&l=' + lang + (query.get('test') === '1' ? '&test=1' : '');
      $('in-app-hint').textContent = fill(t.in_app_hint, {{ name: owner }});
      $('in-app').hidden = false;
    }}
    var box = $('items');
    box.textContent = '';
    $('empty').textContent = t.empty;
    $('empty').hidden = list.items.length > 0;
    list.items.forEach(function (item) {{
      var card = el('div', 'sl-item');
      card.appendChild(el('p', 'sl-name', item.name));
      var tags = (item.occasions || []).map(tag).join(' · ');
      if (tags) card.appendChild(el('p', 'sl-meta', tags));
      if (item.budget != null) card.appendChild(el('p', 'sl-meta', fill(t.budget, {{ amount: money(Number(item.budget), item.currency || 'EUR') }})));
      if (item.notes) card.appendChild(el('p', 'sl-notes', item.notes));
      if (item.attachments && item.attachments.length) {{
        var files = el('div', 'sl-files');
        item.attachments.forEach(function (a) {{
          var link = el('a'); link.href = a.url; link.target = '_blank'; link.rel = 'noopener';
          if (a.kind === 'image') {{ var img = el('img'); img.src = a.url; img.alt = item.name; img.loading = 'lazy'; link.appendChild(img); }}
          else {{ link.className = 'sl-pdf'; link.textContent = 'PDF'; }}
          files.appendChild(link);
        }});
        card.appendChild(files);
      }}
      if (item.link) {{
        var href = /^https?:\\/\\//i.test(item.link) ? item.link : 'https://' + item.link;
        var a = el('a', null, t.open_link); a.href = href; a.target = '_blank'; a.rel = 'noopener nofollow';
        a.className = 'sl-link'; card.appendChild(a);
      }}
      if (item.reserved_by_me) {{
        var mine = el('div', 'sl-mine');
        mine.appendChild(el('strong', null, '✓ ' + t.mine));
        mine.appendChild(el('span', 'sl-meta', forOther
          ? fill(t.mine_other, {{ name: owner, manager: manager }})
          : fill(item.notify_owner ? t.mine_knows : t.mine_secret, {{ name: owner }})));
        var acts = el('div', 'sl-actions');
        if (!forOther) {{
          var n = el('button', 'sl-link', fill(item.notify_owner ? t.notify_off : t.notify_on, {{ name: owner }}));
          n.type = 'button';
          n.onclick = function () {{
            /* Prévenir : confirmation, la surprise peut être éventée (22/12) */
            if (!item.notify_owner && !window.confirm(fill(t.notify_confirm, {{ name: owner, item: item.name }}))) return;
            act({{ action: 'reserve', wish: item.id, name: '', notify: !item.notify_owner }});
          }};
          acts.appendChild(n);
        }}
        var c = el('button', 'sl-link', t.cancel);
        c.type = 'button';
        c.onclick = function () {{ act({{ action: 'cancel', wish: item.id }}); }};
        acts.appendChild(c); mine.appendChild(acts);
        card.appendChild(mine);
      }} else if (item.reserved) {{
        card.appendChild(el('p', 'sl-taken', item.reserved_by ? fill(t.taken_by, {{ who: item.reserved_by }}) : t.taken));
      }} else {{
        var b = el('button', 'button', '🎁 ' + t.reserve);
        b.type = 'button';
        b.onclick = function () {{ alertMsg(''); reserveForm(card, item, b); }};
        card.appendChild(b);
      }}
      box.appendChild(card);
    }});
    $('app-title').textContent = t.app_title;
    $('app-text').textContent = t.app;
    $('app-discover').textContent = t.discover + ' \u203a';
    $('app-discover').href = '../' + lang + '/';
    var stores = $('stores'); stores.textContent = '';
    var shown = false;
    function badge(url, file, alt, cls) {{
      var a = el('a'); a.href = url;
      var img = el('img'); img.src = '../assets/badges/' + file + '-' + lang + (file === 'app-store' ? '.svg' : '.png'); img.alt = alt; img.className = cls;
      a.appendChild(img); stores.appendChild(a); shown = true;
    }}
    if (APP_STORE) badge(APP_STORE, 'app-store', t.ios, 'badge-apple');
    if (PLAY_STORE) badge(PLAY_STORE + '&hl=' + (T[lang] ? lang : 'en'), 'google-play', t.android, 'badge-google');
    $('soon').textContent = t.soon; $('soon').hidden = shown && !!APP_STORE;
    $('app-promo').hidden = false;
  }}

  function load() {{
    return call({{ action: 'get' }}).then(function (r) {{
      if (r.error || !r.items) {{ $('items').textContent = ''; $('intro').hidden = true; alertMsg(errorText(r.error || 'link_invalid')); return; }}
      render(r);
    }}).catch(function () {{ alertMsg(t.network); }});
  }}

  if (!/^[A-Za-z0-9_-]{{20,40}}$/.test(token)) {{ alertMsg(t.invalid); return; }}
  load();
}})();
</script>"""
    write_shared_page("list/index.html", content, '<meta name="robots" content="noindex">\n<meta name="referrer" content="no-referrer">\n')


def build_seo_files() -> None:
    """robots.txt + sitemap.xml (pages publiques uniquement, avec leurs versions linguistiques)."""
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: https://memogift.com/sitemap.xml\n")
    urls = []
    for key, slug in SLUGS.items():
        for lang in LANGS:
            links = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="https://memogift.com/{l}/{slug}"/>' for l in LANGS
            )
            links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="https://memogift.com/en/{slug}"/>'
            urls.append(f"  <url>\n    <loc>https://memogift.com/{lang}/{slug}</loc>{links}\n  </url>")
    write(
        "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n",
    )


def build_404() -> None:
    """Page 404 aux couleurs de MemoGift (chemins depuis la racine : elle peut s'afficher à n'importe quelle adresse)."""
    variants = "".join(
        f'<div class="variant" lang="{l}" data-lang="{l}" hidden><h1>{NOT_FOUND[l][0]}</h1><p class="lead">{NOT_FOUND[l][1]}</p></div>'
        for l in LANGS
    )
    homes = "".join(f'<a href="/{l}/">{TEXTS[l]["lang_name"]}</a>' for l in LANGS)
    content = f"""<section class="hero">
  <img src="/assets/logo-256.webp" alt="MemoGift" width="128" height="128">
  <div style="margin-top:22px">{variants}</div>
  <div class="links">{homes}</div>
</section>
<script>(function(){{var l=(navigator.language||'en').slice(0,2).replace(/^n[bn]$/,'no');var el=document.querySelector('[data-lang="'+l+'"]')||document.querySelector('[data-lang="en"]');el.hidden=false;document.documentElement.lang=el.dataset.lang;}})();</script>"""
    html = page("en", "home", 0, "MemoGift", TEXTS["en"]["home"]["description"], content)
    html = without_language_pills(html.replace('<link rel="alternate"', '<link rel="x-alt"'))
    html = html.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/').replace('href="en/', 'href="/en/')
    html = html.replace("</head>", '<meta name="robots" content="noindex">\n</head>')
    write("404.html", html)


if __name__ == "__main__":
    build()
    build_reset()
    build_unsubscribe()
    build_open_app()
    build_invite()
    build_shared_list()
    build_seo_files()
    build_404()
