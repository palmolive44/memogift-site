"""
Pages « Mentions légales » (/xx/legal/) et « Supprimer mon compte » (/xx/delete-account/),
dans les 5 langues (retour d'un testeur, 03/12/2026).

- Mentions légales : exigées par la loi française (LCEN). Éditeur non professionnel :
  son adresse personnelle n'est pas publiée, elle est connue de l'hébergeur (art. 6-III-2).
- Supprimer mon compte : Google Play exige qu'on puisse demander la suppression du compte
  et des données SANS l'app (adresse de cette page à déclarer dans la Play Console).

Vouvoiement en français, tutoiement en DE / ES / IT, comme dans l'app.
"""

PUBLISHER = "Olivier Bertrand"
HOST_FR = "IONOS SARL, 7 place de la Gare, BP 70109, 57201 Sarreguemines Cedex, France — tél. 09 70 80 89 11 — <a href=\"https://www.ionos.fr\">www.ionos.fr</a>"


def texts(mail: str) -> dict:
    host = HOST_FR
    return {
        "fr": {
            "privacy_hosting": """
<h2>Hébergement du site memogift.com</h2>
<p>Le site est hébergé par IONOS (France / Union européenne). Comme tout hébergeur, IONOS enregistre automatiquement certaines données techniques lors de chaque visite (adresse IP, date et heure, page demandée, navigateur) dans des journaux, pour assurer la sécurité et le bon fonctionnement du service. Ces journaux sont conservés pour une durée limitée par l'hébergeur et ne sont pas utilisés par MemoGift pour vous suivre ou faire de la publicité. Le site n'utilise ni cookie, ni outil de mesure d'audience, ni traceur publicitaire.</p>
""",
            "nav_legal": "Mentions légales",
            "nav_delete": "Supprimer mon compte",
            "legal": {
                "title": "Mentions légales",
                "body": f"""
<h2>Éditeur</h2>
<p>Le site memogift.com et l'application MemoGift sont édités par {PUBLISHER}, personne physique, à titre non professionnel.<br>Contact : {mail}</p>
<p>Conformément à l'article 6-III-2 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique (LCEN), les coordonnées personnelles de l'éditeur ont été communiquées à l'hébergeur et ne sont pas publiées ici.</p>
<h2>Directeur de la publication</h2>
<p>{PUBLISHER}</p>
<h2>Hébergement du site</h2>
<p>{host}</p>
<h2>Données de l'application</h2>
<p>Les comptes et les données de l'application (cadeaux, listes, photos et PDF) sont hébergés par Supabase. Les e-mails sont envoyés par Brevo. Le détail figure dans la <a href="../privacy/">politique de confidentialité</a>.</p>
<h2>Propriété intellectuelle</h2>
<p>Le nom MemoGift, le logo et les contenus du site sont la propriété de l'éditeur. Les polices DM Sans, Fraunces et Lato sont utilisées sous licence SIL Open Font License 1.1.</p>
""",
            },
            "delete": {
                "title": "Supprimer mon compte",
                "body": f"""
<p class="lead">Vous pouvez supprimer votre compte MemoGift et toutes les données associées à tout moment, avec ou sans l'application.</p>
<h2>Depuis l'application</h2>
<p>Ouvrez <strong>Profil → Supprimer mon compte</strong>, puis confirmez deux fois. La suppression est immédiate et définitive.</p>
<h2>Sans l'application</h2>
<p>Vous n'avez plus l'application ? Écrivez à {mail} <strong>depuis l'adresse e-mail de votre compte MemoGift</strong>, avec pour objet «&nbsp;Suppression de mon compte&nbsp;». Nous supprimons le compte et vous le confirmons dans un délai d'un mois au plus.</p>
<h2>Ce qui est supprimé</h2>
<p>Votre compte (e-mail, prénom, nom, préférences), vos cadeaux, votre wishlist, vos idées, les photos et PDF joints, et l'historique des rappels par e-mail. Rien n'est conservé, sauf ce que la loi nous obligerait à garder.</p>
""",
            },
        },
        "en": {
            "privacy_hosting": """
<h2>Hosting of the memogift.com website</h2>
<p>The website is hosted by IONOS (France / European Union). Like any hosting provider, IONOS automatically records some technical data on each visit (IP address, date and time, page requested, browser) in log files, to keep the service secure and working. These logs are kept for a limited period by the hosting provider and are not used by MemoGift to track you or for advertising. The website uses no cookies, no audience measurement tools and no advertising trackers.</p>
""",
            "nav_legal": "Legal notice",
            "nav_delete": "Delete my account",
            "legal": {
                "title": "Legal notice",
                "body": f"""
<h2>Publisher</h2>
<p>The memogift.com website and the MemoGift app are published by {PUBLISHER}, a private individual, on a non-professional basis.<br>Contact: {mail}</p>
<p>In accordance with article 6-III-2 of the French law no. 2004-575 of 21 June 2004 (LCEN), the publisher's personal details have been provided to the hosting provider and are not published here.</p>
<h2>Publication director</h2>
<p>{PUBLISHER}</p>
<h2>Website hosting</h2>
<p>{host}</p>
<h2>App data</h2>
<p>Accounts and app data (gifts, lists, photos and PDFs) are hosted by Supabase. Emails are sent by Brevo. Details are in the <a href="../privacy/">privacy policy</a>.</p>
<h2>Intellectual property</h2>
<p>The MemoGift name, logo and website content belong to the publisher. The DM Sans, Fraunces and Lato fonts are used under the SIL Open Font License 1.1.</p>
""",
            },
            "delete": {
                "title": "Delete my account",
                "body": f"""
<p class="lead">You can delete your MemoGift account and all related data at any time, with or without the app.</p>
<h2>In the app</h2>
<p>Open <strong>Profile → Delete my account</strong> and confirm twice. Deletion is immediate and permanent.</p>
<h2>Without the app</h2>
<p>No longer have the app? Email {mail} <strong>from the email address of your MemoGift account</strong>, with the subject “Delete my account”. We delete the account and confirm it to you within one month at most.</p>
<h2>What is deleted</h2>
<p>Your account (email, first name, last name, preferences), your gifts, wishlist, ideas, attached photos and PDFs, and the history of email reminders. Nothing is kept, except anything the law would require us to keep.</p>
""",
            },
        },
        "de": {
            "privacy_hosting": """
<h2>Hosting der Website memogift.com</h2>
<p>Die Website wird von IONOS (Frankreich / Europäische Union) gehostet. Wie jeder Hosting-Anbieter speichert IONOS bei jedem Besuch automatisch einige technische Daten (IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browser) in Protokolldateien, um die Sicherheit und den Betrieb des Dienstes zu gewährleisten. Diese Protokolle werden vom Hosting-Anbieter für begrenzte Zeit aufbewahrt und von MemoGift weder zur Nachverfolgung noch für Werbung genutzt. Die Website verwendet keine Cookies, keine Reichweitenmessung und keine Werbetracker.</p>
""",
            "nav_legal": "Impressum",
            "nav_delete": "Konto löschen",
            "legal": {
                "title": "Impressum",
                "body": f"""
<h2>Herausgeber</h2>
<p>Die Website memogift.com und die App MemoGift werden von {PUBLISHER} als Privatperson, nicht gewerblich, herausgegeben.<br>Kontakt: {mail}</p>
<p>Gemäß Artikel 6-III-2 des französischen Gesetzes Nr. 2004-575 vom 21. Juni 2004 (LCEN) wurden die persönlichen Kontaktdaten des Herausgebers dem Hosting-Anbieter mitgeteilt und werden hier nicht veröffentlicht.</p>
<h2>Verantwortlich für den Inhalt</h2>
<p>{PUBLISHER}</p>
<h2>Hosting der Website</h2>
<p>{host}</p>
<h2>Daten der App</h2>
<p>Konten und App-Daten (Geschenke, Listen, Fotos und PDFs) werden bei Supabase gespeichert. E-Mails werden über Brevo versendet. Einzelheiten findest du in der <a href="../privacy/">Datenschutzerklärung</a>.</p>
<h2>Geistiges Eigentum</h2>
<p>Der Name MemoGift, das Logo und die Inhalte der Website gehören dem Herausgeber. Die Schriften DM Sans, Fraunces und Lato werden unter der SIL Open Font License 1.1 verwendet.</p>
""",
            },
            "delete": {
                "title": "Konto löschen",
                "body": f"""
<p class="lead">Du kannst dein MemoGift-Konto und alle zugehörigen Daten jederzeit löschen – mit oder ohne App.</p>
<h2>In der App</h2>
<p>Öffne <strong>Profil → Mein Konto löschen</strong> und bestätige zweimal. Die Löschung erfolgt sofort und endgültig.</p>
<h2>Ohne die App</h2>
<p>Du hast die App nicht mehr? Schreib an {mail} <strong>von der E-Mail-Adresse deines MemoGift-Kontos</strong> mit dem Betreff „Konto löschen“. Wir löschen das Konto und bestätigen es dir innerhalb von höchstens einem Monat.</p>
<h2>Was gelöscht wird</h2>
<p>Dein Konto (E-Mail, Vorname, Nachname, Einstellungen), deine Geschenke, deine Wunschliste, deine Ideen, angehängte Fotos und PDFs sowie der Verlauf der E-Mail-Erinnerungen. Nichts wird aufbewahrt, außer was wir gesetzlich aufbewahren müssten.</p>
""",
            },
        },
        "es": {
            "privacy_hosting": """
<h2>Alojamiento del sitio memogift.com</h2>
<p>El sitio está alojado por IONOS (Francia / Unión Europea). Como cualquier proveedor de alojamiento, IONOS registra automáticamente algunos datos técnicos en cada visita (dirección IP, fecha y hora, página solicitada, navegador) en archivos de registro, para garantizar la seguridad y el funcionamiento del servicio. Estos registros se conservan durante un tiempo limitado por el proveedor y MemoGift no los utiliza para seguirte ni con fines publicitarios. El sitio no utiliza cookies, ni herramientas de medición de audiencia, ni rastreadores publicitarios.</p>
""",
            "nav_legal": "Aviso legal",
            "nav_delete": "Eliminar mi cuenta",
            "legal": {
                "title": "Aviso legal",
                "body": f"""
<h2>Editor</h2>
<p>El sitio memogift.com y la app MemoGift son editados por {PUBLISHER}, persona física, a título no profesional.<br>Contacto: {mail}</p>
<p>De conformidad con el artículo 6-III-2 de la ley francesa n.º 2004-575 de 21 de junio de 2004 (LCEN), los datos personales del editor se han comunicado al proveedor de alojamiento y no se publican aquí.</p>
<h2>Director de la publicación</h2>
<p>{PUBLISHER}</p>
<h2>Alojamiento del sitio</h2>
<p>{host}</p>
<h2>Datos de la app</h2>
<p>Las cuentas y los datos de la app (regalos, listas, fotos y PDF) están alojados en Supabase. Los correos se envían a través de Brevo. Encontrarás los detalles en la <a href="../privacy/">política de privacidad</a>.</p>
<h2>Propiedad intelectual</h2>
<p>El nombre MemoGift, el logotipo y los contenidos del sitio pertenecen al editor. Las fuentes DM Sans, Fraunces y Lato se utilizan bajo la licencia SIL Open Font License 1.1.</p>
""",
            },
            "delete": {
                "title": "Eliminar mi cuenta",
                "body": f"""
<p class="lead">Puedes eliminar tu cuenta de MemoGift y todos los datos asociados en cualquier momento, con o sin la app.</p>
<h2>Desde la app</h2>
<p>Abre <strong>Perfil → Eliminar mi cuenta</strong> y confirma dos veces. La eliminación es inmediata y definitiva.</p>
<h2>Sin la app</h2>
<p>¿Ya no tienes la app? Escribe a {mail} <strong>desde la dirección de correo de tu cuenta de MemoGift</strong>, con el asunto «Eliminar mi cuenta». Eliminamos la cuenta y te lo confirmamos en un plazo máximo de un mes.</p>
<h2>Qué se elimina</h2>
<p>Tu cuenta (correo, nombre, apellidos, preferencias), tus regalos, tu lista de deseos, tus ideas, las fotos y PDF adjuntos y el historial de recordatorios por correo. No se conserva nada, salvo lo que la ley nos obligue a guardar.</p>
""",
            },
        },
        "it": {
            "privacy_hosting": """
<h2>Hosting del sito memogift.com</h2>
<p>Il sito è ospitato da IONOS (Francia / Unione europea). Come ogni fornitore di hosting, IONOS registra automaticamente alcuni dati tecnici a ogni visita (indirizzo IP, data e ora, pagina richiesta, browser) nei file di log, per garantire la sicurezza e il funzionamento del servizio. Questi log sono conservati per un periodo limitato dal fornitore e non sono usati da MemoGift per seguirti né per pubblicità. Il sito non usa cookie, strumenti di misurazione dell'audience né tracker pubblicitari.</p>
""",
            "nav_legal": "Note legali",
            "nav_delete": "Elimina il mio account",
            "legal": {
                "title": "Note legali",
                "body": f"""
<h2>Editore</h2>
<p>Il sito memogift.com e l'app MemoGift sono pubblicati da {PUBLISHER}, persona fisica, a titolo non professionale.<br>Contatto: {mail}</p>
<p>Ai sensi dell'articolo 6-III-2 della legge francese n. 2004-575 del 21 giugno 2004 (LCEN), i dati personali dell'editore sono stati comunicati al fornitore di hosting e non sono pubblicati qui.</p>
<h2>Direttore della pubblicazione</h2>
<p>{PUBLISHER}</p>
<h2>Hosting del sito</h2>
<p>{host}</p>
<h2>Dati dell'app</h2>
<p>Gli account e i dati dell'app (regali, liste, foto e PDF) sono ospitati da Supabase. Le e-mail sono inviate tramite Brevo. I dettagli sono nell'<a href="../privacy/">informativa sulla privacy</a>.</p>
<h2>Proprietà intellettuale</h2>
<p>Il nome MemoGift, il logo e i contenuti del sito appartengono all'editore. I caratteri DM Sans, Fraunces e Lato sono utilizzati con licenza SIL Open Font License 1.1.</p>
""",
            },
            "delete": {
                "title": "Elimina il mio account",
                "body": f"""
<p class="lead">Puoi eliminare il tuo account MemoGift e tutti i dati collegati in qualsiasi momento, con o senza l'app.</p>
<h2>Dall'app</h2>
<p>Apri <strong>Profilo → Elimina il mio account</strong> e conferma due volte. L'eliminazione è immediata e definitiva.</p>
<h2>Senza l'app</h2>
<p>Non hai più l'app? Scrivi a {mail} <strong>dall'indirizzo e-mail del tuo account MemoGift</strong>, con oggetto «Elimina il mio account». Eliminiamo l'account e te lo confermiamo entro un mese al massimo.</p>
<h2>Cosa viene eliminato</h2>
<p>Il tuo account (e-mail, nome, cognome, preferenze), i tuoi regali, la tua wishlist, le tue idee, le foto e i PDF allegati e lo storico dei promemoria via e-mail. Non viene conservato nulla, salvo ciò che la legge ci obbligherebbe a conservare.</p>
""",
            },
        },
    }


NOT_FOUND = {
    "en": ("Page not found", "This page doesn't exist (or no longer does)."),
    "fr": ("Page introuvable", "Cette page n'existe pas (ou plus)."),
    "de": ("Seite nicht gefunden", "Diese Seite gibt es nicht (mehr)."),
    "es": ("Página no encontrada", "Esta página no existe (o ya no existe)."),
    "it": ("Pagina non trovata", "Questa pagina non esiste (o non esiste più)."),
}
