"""
Textes du site en allemand, espagnol et italien (tutoiement, comme dans l'app).
Utilisé par build.py. À faire relire par des natifs, surtout les pages légales.
"""


def texts(PUBLISHER: str, MAIL: str, EMAIL: str) -> dict:
    return {
        # ------------------------------------------------------------ DEUTSCH
        "de": {
            "lang_name": "Deutsch",
            "tagline": "Jedes Geschenk zählt",
            "updated": "28. Dezember 2026",
            "updated_label": "Zuletzt aktualisiert:",
            "nav": {"privacy": "Datenschutz", "terms": "Nutzungsbedingungen", "support": "Support"},
            "home": {
                "title": "MemoGift — Jedes Geschenk zählt",
                "description": "MemoGift bewahrt deine Geschenkkarten und Gutscheine auf, erinnert dich rechtzeitig vor dem Ablauf und hält deine Wunschliste und Geschenkideen an einem Ort.",
                "intro": "Lass nie wieder einen Gutschein verfallen. MemoGift bewahrt deine Geschenkkarten und Gutscheine auf, erinnert dich vor dem Ablaufdatum und hält deine Wunschliste und Geschenkideen an einem Ort.",
                "soon": "Bald im App Store",
            },
            "privacy": {
                "title": "Datenschutzerklärung",
                "body": f"""
<p class="lead">MemoGift wurde entwickelt, um deine Geschenke – und deine Daten – sicher aufzubewahren. Auf dieser Seite erklären wir einfach, welche Daten die App nutzt, warum, und welche Rechte du hast.</p>

<h2>Wer ist für deine Daten verantwortlich?</h2>
<p>Die App MemoGift wird von {PUBLISHER} als Privatperson herausgegeben. Bei Fragen zu deinen Daten: {MAIL}.</p>

<h2>Welche Daten wir nutzen</h2>
<h3>Dein Konto</h3>
<ul>
  <li>Deine E-Mail-Adresse und dein Passwort (das Passwort ist verschlüsselt: niemand kann es lesen, auch wir nicht).</li>
  <li>Dein Vorname und, falls du ihn angibst, dein Nachname.</li>
  <li>Deine Einstellungen: Sprache der App, Erinnerungen an oder aus.</li>
  <li>Wenn du dich mit Apple oder Google anmeldest: die E-Mail-Adresse, die sie uns übermitteln (bei Apple kann das eine Weiterleitungsadresse sein, wenn du deine E-Mail verbirgst), und deinen Namen, falls sie ihn teilen. Dein Apple- oder Google-Passwort erhalten wir nie.</li>
</ul>
<h3>Was du in der App speicherst</h3>
<ul>
  <li>Deine Geschenke: Name, Code oder Referenz, Betrag und Währung, Gültigkeitsdatum, „Geschenkt von“, Anlass, Website, Notizen.</li>
  <li>Deine Wunschliste und Geschenkideen, einschließlich der Vornamen der Personen, die du beschenken möchtest.</li>
  <li>Die Fotos und PDFs, die du anhängst (höchstens 5 pro Eintrag).</li>
</ul>
<p>Ab Version 1.2 der App:</p>
<ul>
  <li>Deine Liebsten: Vorname oder Name, Beziehung, wichtige Termine (Geburtstag, Namenstag, Hochzeit …) und die Geschenkbudgets, die du notierst.</li>
  <li>Dein Land und deine Zeitzone, um Feiertage zu berechnen und Erinnerungen zur richtigen Zeit zu senden.</li>
  <li>Dein Profilfoto, falls du eines hinzufügst. Es ist für die Personen sichtbar, die mit deinem Konto verbunden sind.</li>
</ul>
<h3>Deine Kontakte (freiwillig, ab Version 1.2)</h3>
<p>Wenn du Termine importieren möchtest, liest MemoGift auf deinem Handy die Namen und Daten deiner Kontakte. Nur die Namen und Daten, die du auswählst, werden in deinem Konto gespeichert. Telefonnummern, Adressen und E-Mail-Adressen werden nicht gelesen. Du kannst diese Berechtigung jederzeit in den Einstellungen deines Handys widerrufen.</p>
<h3>Was du teilst</h3>
<p>Ohne dein Zutun wird nichts geteilt. Ein Gutschein oder eine Liste, die du teilst, ist für die ausgewählten Personen sichtbar, samt Fotos und PDFs. Eine per Link geteilte Liste ist für alle sichtbar, die den Link haben; du kannst ihn deaktivieren. Wenn jemand ohne Konto ein Geschenk reserviert, speichern wir den angegebenen Vornamen, und im Browser dieser Person wird ein Schlüssel abgelegt, damit sie die Reservierung stornieren kann. Wenn du MemoGift zu deinem Kalender hinzufügst, liest dein Kalenderdienst die ausgewählten Termine.</p>
<h3>Was wir nicht nutzen</h3>
<ul>
  <li>Keine Werbung, kein Werbe-Tracking, kein Verkauf von Daten.</li>
  <li>Kein Standort. Deine Kontakte werden nur gelesen, wenn du den Import startest.</li>
  <li>Die Kamera wird nur genutzt, um einen Gutschein zu fotografieren oder seinen Code zu scannen, wenn du das möchtest. Das Scannen erfolgt auf deinem Handy.</li>
</ul>

<h2>Warum wir diese Daten nutzen</h2>
<ul>
  <li>Damit die App funktioniert: dein Konto anlegen, deine Geschenke, Wünsche und Ideen speichern und auf deinen Geräten anzeigen.</li>
  <li>Um dich an die Gültigkeitsdaten deiner Geschenke zu erinnern, wenn du das erlaubst.</li>
  <li>Um deine Support-Anfragen zu beantworten.</li>
</ul>
<p>Diese Verarbeitung ist erforderlich, um den Dienst zu erbringen, den du mit der Erstellung deines Kontos angefordert hast (Vertragserfüllung, Art. 6 Abs. 1 lit. b DSGVO).</p>

<h2>Wo werden deine Daten gespeichert?</h2>
<p>Deine Daten und Dateien werden bei <strong>Supabase</strong> gehostet, unserem Anbieter für Datenbank und Hosting, in einem Rechenzentrum in der <strong>Europäischen Union (Irland)</strong>. Supabase ist an einen DSGVO-konformen Auftragsverarbeitungsvertrag gebunden. Jede Person kann nur auf ihre eigenen Daten zugreifen und auf das, was andere mit ihr teilen: Das stellt die Datenbank selbst sicher. Fotos und PDFs liegen in einem privaten Speicher, der nur über zeitlich begrenzte Links erreichbar ist. Die Verbindung zwischen App und Servern ist verschlüsselt (HTTPS).</p>
<p>Sollten Daten außerhalb der Europäischen Union verarbeitet werden, geschieht dies nur mit den von der DSGVO vorgesehenen Garantien (zum Beispiel den Standardvertragsklauseln der Europäischen Kommission).</p>
<p>Erinnerungen werden auf deinem Handy geplant oder von unserem Server gesendet, als Mitteilung oder per E-Mail (Geschenke und wichtige Termine). Mitteilungen von unserem Server laufen über Expo und dann über Apple oder Google; diese erhalten eine technische Kennung des Handys und den Text der Nachricht. Es wird kein Werbe- oder Tracking-Server genutzt.</p>
<h3>Unsere weiteren Dienstleister</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, Frankreich) versendet die E-Mails zu deinem Konto (Bestätigung der Registrierung, Passwort vergessen, Passwort geändert) und, wenn du sie eingeschaltet hast, die Ablauf-Erinnerungen per E-Mail. Brevo erhält nur deine E-Mail-Adresse, deinen Vornamen und den Inhalt dieser Nachrichten (bei einer Erinnerung: Name, Guthaben und Ablaufdatum der betroffenen Geschenke).</li>
  <li><strong>Apple</strong> und <strong>Google</strong>, wenn du dich mit ihnen anmeldest: Die Anmeldung erfolgt nach ihren eigenen Datenschutzregeln. Wir erhalten nur die oben beschriebenen Informationen.</li>
  <li><strong>Expo</strong> (650 Industries, USA), das Werkzeug, mit dem die App gebaut wird, liefert App-Updates aus. Dafür erhält es technische Informationen (App-Version, Handy- und Systemtyp), ohne Bezug zum Inhalt deines Kontos.</li>
</ul>

<h2>Wie lange wir sie aufbewahren</h2>
<p>Deine Daten werden aufbewahrt, solange dein Konto besteht. Wenn du ein Geschenk, einen Wunsch, eine Idee oder eine Datei löschst, wird sie gelöscht. Wenn du dein Konto löschst (Profil → Mein Konto löschen), werden alle deine Daten und Dateien endgültig gelöscht.</p>

<h2>Deine Rechte</h2>
<p>Du kannst jederzeit Auskunft über deine Daten verlangen, sie berichtigen oder löschen, sie in einem lesbaren Format erhalten (Datenübertragbarkeit) oder der Verarbeitung widersprechen. Das meiste davon geht direkt in der App. Für alles andere schreib an {MAIL}: Wir antworten innerhalb eines Monats.</p>
<p>Wenn du meinst, dass deine Rechte nicht eingehalten werden, kannst du dich bei der Datenschutzbehörde deines Landes beschweren – in Deutschland bei der Datenschutzaufsichtsbehörde deines Bundeslandes, in Frankreich bei der CNIL (<a href="https://www.cnil.fr">cnil.fr</a>).</p>

<h2>Änderungen</h2>
<p>Wenn sich diese Erklärung ändert, wird das Datum oben auf der Seite aktualisiert. Bei wichtigen Änderungen informieren wir dich in der App.</p>
""",
            },
            "terms": {
                "title": "Nutzungsbedingungen",
                "body": f"""
<p class="lead">Mit der Nutzung von MemoGift akzeptierst du diese Bedingungen. Wir haben sie kurz und klar gehalten.</p>

<h2>1. Der Dienst</h2>
<p>MemoGift ist eine App, die dir hilft, den Überblick über deine Geschenkkarten und Gutscheine, ihre Gültigkeitsdaten, deine Wunschliste und deine Geschenkideen zu behalten. Die App wird von {PUBLISHER} herausgegeben. Sie ist kostenlos, mit einem freiwilligen Abo: MemoGift Premium.</p>

<h2>2. MemoGift Premium (freiwilliges Abo)</h2>
<p>In der kostenlosen Version kannst du eine begrenzte Anzahl von Gutscheinen, Ideen, Listen und Liebsten mit Terminen speichern; die aktuellen Grenzen stehen in der App. MemoGift Premium hebt diese Grenzen auf und bietet weitere Funktionen: deine Liebsten einladen, ihr Konto zu verknüpfen, selbst festlegen, wann du Erinnerungen per E-Mail bekommst, deine Termine in deinem Kalender sehen und deine Geschenkbudgets im Blick behalten.</p>
<ul>
  <li><strong>Laufzeit und Preis</strong>: Das Abo läuft monatlich oder jährlich. Der Preis wird vor jedem Kauf in der App angezeigt. Die Zahlung wird mit der Kaufbestätigung von Apple oder Google über dein App-Store- oder Google-Play-Konto abgerechnet.</li>
  <li><strong>Verlängerung</strong>: Das Abo verlängert sich automatisch um dieselbe Laufzeit, wenn du es nicht mindestens 24 Stunden vor Ende des laufenden Zeitraums kündigst.</li>
  <li><strong>Kündigung</strong>: Du kannst jederzeit in den Abo-Einstellungen des App Store oder von Google Play kündigen. Premium bleibt bis zum Ende des bereits bezahlten Zeitraums aktiv. Wenn du die App oder dein MemoGift-Konto löschst, wird das Abo dadurch nicht gekündigt.</li>
  <li><strong>Erstattung</strong>: Anfragen werden von Apple oder Google nach deren Regeln bearbeitet. Deine gesetzlichen Rechte, einschließlich eines etwaigen Widerrufsrechts, bleiben unberührt.</li>
  <li><strong>Nach dem Ende des Abos</strong>: Alles, was du gespeichert hast, bleibt zugänglich. Die Premium-Funktionen enden, und du kannst über die kostenlosen Grenzen hinaus nichts mehr hinzufügen.</li>
  <li><strong>Preisänderungen</strong>: Apple oder Google informiert dich im Voraus und bittet dich um deine Zustimmung, wenn das Gesetz oder deren Regeln es verlangen.</li>
</ul>

<h2>3. Dein Konto</h2>
<ul>
  <li>Du erstellst ein Konto mit einer gültigen E-Mail-Adresse und einem Passwort, das du geheim hältst.</li>
  <li>Du bist für alles verantwortlich, was über dein Konto geschieht.</li>
  <li>Du kannst dein Konto jederzeit in der App löschen (Profil → Mein Konto löschen).</li>
</ul>

<h2>4. Deine Inhalte</h2>
<p>Die Informationen, Fotos und Dokumente, die du speicherst, gehören dir. Du erlaubst uns nur, sie für dich zu speichern und anzuzeigen, damit die App funktioniert. Speichere nur Inhalte, die du nutzen darfst, und nichts Illegales. Wenn du eine Liste oder einen Gutschein teilst, zeigen wir sie auch den Personen, die du ausgewählt hast, oder allen, die den Link zu einer Liste haben.</p>

<h2>5. Erinnerungen</h2>
<p>MemoGift hilft dir, nichts zu vergessen, kann aber nicht garantieren, dass jede Erinnerung ankommt (Benachrichtigungen deaktiviert, Handy ausgeschaltet, Systemeinstellungen …). Prüfe immer das vom Aussteller angegebene Gültigkeitsdatum: Du bleibst dafür verantwortlich, deine Geschenke rechtzeitig einzulösen.</p>

<h2>6. Geschenkkarten und Gutscheine</h2>
<p>MemoGift gibt keine Geschenkkarten aus, verkauft oder tauscht keine und ist mit keinem Händler verbunden. Beträge, Codes und Daten sind die, die du eingibst. Bei Fragen zu einem Gutschein (Guthaben, Gültigkeit, Einlösung) wende dich bitte an den Händler, der ihn ausgestellt hat.</p>

<h2>7. Verfügbarkeit</h2>
<p>Wir tun unser Bestes, damit die App reibungslos funktioniert und deine Daten geschützt sind, können das aber nicht zu 100 % garantieren. Die App kann sich weiterentwickeln: Neue Funktionen können hinzukommen, andere sich ändern.</p>

<h2>8. Haftung</h2>
<p>Soweit gesetzlich zulässig, haftet der Herausgeber weder für den Wertverlust einer Geschenkkarte (zum Beispiel einen abgelaufenen Gutschein) noch für indirekte Schäden im Zusammenhang mit der Nutzung der App. Nichts in diesen Bedingungen schränkt die Rechte ein, die dir als Verbraucher gesetzlich zustehen.</p>

<h2>9. Eigentum</h2>
<p>Der Name MemoGift, das Logo und die App selbst gehören dem Herausgeber. Bitte kopiere oder verwende sie nicht ohne Erlaubnis.</p>

<h2>10. Änderungen</h2>
<p>Diese Bedingungen können sich ändern. Das Datum oben auf der Seite zeigt die letzte Aktualisierung; bei wichtigen Änderungen informieren wir dich in der App.</p>

<h2>11. Anwendbares Recht und Kontakt</h2>
<p>Diese Bedingungen unterliegen französischem Recht, ohne dir den Schutz zu nehmen, den dir die zwingenden Vorschriften deines Wohnsitzlandes gewähren. Eine Frage? Schreib uns: {MAIL}.</p>
""",
            },
            "support": {
                "title": "Support",
                "body": f"""
<p class="lead">Eine Frage, ein Problem, eine Idee, um MemoGift zu verbessern? Schreib uns – wir helfen gern.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Support">An {EMAIL} schreiben</a></p>
<p>Damit wir schneller antworten können, nenn uns bitte dein Handymodell und füge, wenn möglich, einen Screenshot hinzu.</p>

<h2>Häufige Fragen</h2>
<details><summary>Wie füge ich ein Geschenk hinzu?</summary>
<p>Tippe unter „Meine Geschenke“ unten rechts auf den Button +. Nur der Name ist Pflicht; gib das Gültigkeitsdatum an, um Erinnerungen zu erhalten. Du kannst bis zu 5 Fotos oder PDFs anhängen und den Code des Gutscheins mit der Kamera scannen.</p></details>
<details><summary>Wann bekomme ich Erinnerungen?</summary>
<p>1 Monat, 1 Woche und 1 Tag vor dem Gültigkeitsdatum jedes Geschenks. Prüfe, ob Benachrichtigungen in der App (Profil → Benachrichtigungen) und in den Einstellungen deines Handys erlaubt sind.</p></details>
<details><summary>Ich habe mein Passwort vergessen</summary>
<p>Tippe auf dem Anmeldebildschirm auf „Passwort vergessen?“ und gib deine E-Mail-Adresse ein: Du erhältst einen Link, um ein neues zu wählen.</p></details>
<details><summary>Ich habe die Bestätigungs-E-Mail nicht erhalten</summary>
<p>Schau in deinem Spam-Ordner nach. Wenn du sie nicht findest, schreib uns von der Adresse aus, die du für dein Konto verwendet hast.</p></details>
<details><summary>Wie lösche ich mein Konto und meine Daten?</summary>
<p>In der App: Profil → Mein Konto löschen. Nach zwei Bestätigungen werden dein Konto, deine Geschenke, Wünsche, Ideen, Fotos und PDFs endgültig gelöscht. Du kannst uns auch per E-Mail darum bitten.</p></details>
<details><summary>Sind meine Daten sicher?</summary>
<p>Ja: Jede Person sieht nur ihre eigenen Daten, Dateien liegen in einem privaten Speicher und alles wird bei der Übertragung verschlüsselt. Keine Werbung, kein Verkauf von Daten. Details in unserer <a href="../privacy/">Datenschutzerklärung</a>.</p></details>
""",
            },
            "confirmed": {
                "title": "E-Mail-Adresse bestätigt!",
                "text": "Danke! Dein MemoGift-Konto ist jetzt aktiv. Geh zurück in die App und melde dich mit deiner E-Mail-Adresse und deinem Passwort an.",
            },
        },
        # ------------------------------------------------------------ ESPAÑOL
        "es": {
            "lang_name": "Español",
            "tagline": "Cada regalo cuenta",
            "updated": "28 de diciembre de 2026",
            "updated_label": "Última actualización:",
            "nav": {"privacy": "Privacidad", "terms": "Términos de uso", "support": "Soporte"},
            "home": {
                "title": "MemoGift — Cada regalo cuenta",
                "description": "MemoGift guarda tus tarjetas y vales regalo, te avisa antes de que caduquen y reúne tu lista de deseos y tus ideas de regalo en un solo lugar.",
                "intro": "No dejes que vuelva a caducar un vale regalo. MemoGift guarda tus tarjetas y vales regalo, te avisa antes de su fecha de validez y reúne tu lista de deseos y tus ideas de regalo en un solo lugar.",
                "soon": "Muy pronto en el App Store",
            },
            "privacy": {
                "title": "Política de privacidad",
                "body": f"""
<p class="lead">MemoGift se creó para mantener a salvo tus regalos… y tus datos. Esta página explica de forma sencilla qué datos utiliza la app, para qué y cuáles son tus derechos.</p>

<h2>¿Quién es responsable de tus datos?</h2>
<p>La app MemoGift la publica {PUBLISHER}, a título personal. Para cualquier pregunta sobre tus datos: {MAIL}.</p>

<h2>Los datos que utilizamos</h2>
<h3>Tu cuenta</h3>
<ul>
  <li>Tu correo electrónico y tu contraseña (la contraseña está cifrada: nadie puede leerla, ni siquiera nosotros).</li>
  <li>Tu nombre y, si lo añades, tus apellidos.</li>
  <li>Tus preferencias: idioma de la app, recordatorios activados o no.</li>
  <li>Si inicias sesión con Apple o Google: la dirección de correo que nos transmiten (con Apple, puede ser una dirección de reenvío si decides ocultar tu correo) y tu nombre si lo comparten. Nunca recibimos tu contraseña de Apple o Google.</li>
</ul>
<h3>Lo que guardas en la app</h3>
<ul>
  <li>Tus regalos: nombre, código o referencia, importe y moneda, fecha de validez, «regalado por», ocasión, sitio web, notas.</li>
  <li>Tu lista de deseos y tus ideas de regalo, incluidos los nombres de las personas a las que quieres regalar algo.</li>
  <li>Las fotos y los PDF que adjuntas (5 como máximo por elemento).</li>
</ul>
<p>A partir de la versión 1.2 de la app:</p>
<ul>
  <li>Tus seres queridos: nombre, relación, fechas importantes (cumpleaños, santo, boda…) y los presupuestos de regalo que anotes.</li>
  <li>Tu país y tu zona horaria, para calcular las fiestas y enviar los recordatorios a la hora adecuada.</li>
  <li>Tu foto de perfil, si añades una. Es visible para las personas vinculadas a tu cuenta.</li>
</ul>
<h3>Tus contactos (opcional, a partir de la versión 1.2)</h3>
<p>Si decides importar fechas, MemoGift lee en tu teléfono los nombres y las fechas de tus contactos. Solo se guardan en tu cuenta los nombres y las fechas que marques. No se leen los números de teléfono, las direcciones ni los correos. Puedes retirar este permiso en cualquier momento en los ajustes del teléfono.</p>
<h3>Lo que compartes</h3>
<p>Nada se comparte sin que tú lo decidas. Un vale o una lista que compartas es visible para las personas elegidas, con sus fotos y PDF. Una lista compartida por enlace es visible para cualquiera que tenga el enlace; puedes desactivarlo. Si alguien reserva un regalo sin cuenta, guardamos el nombre que indica, y se conserva una clave en su navegador para que pueda anular la reserva. Si añades MemoGift a tu calendario, tu servicio de calendario lee las fechas elegidas.</p>
<h3>Lo que no utilizamos</h3>
<ul>
  <li>Sin publicidad, sin rastreo publicitario, sin venta de datos.</li>
  <li>Sin ubicación. Tus contactos solo se leen si pides la importación.</li>
  <li>La cámara solo se usa para fotografiar un vale o escanear su código, cuando tú lo decides. El escaneo se hace en tu teléfono.</li>
</ul>

<h2>Para qué utilizamos estos datos</h2>
<ul>
  <li>Para que la app funcione: crear tu cuenta, guardar y mostrar tus regalos, deseos e ideas en tus dispositivos.</li>
  <li>Para recordarte las fechas de validez de tus regalos, si lo permites.</li>
  <li>Para responder a tus solicitudes de soporte.</li>
</ul>
<p>Este tratamiento es necesario para prestarte el servicio que solicitaste al crear tu cuenta (ejecución de un contrato, artículo 6.1.b del RGPD).</p>

<h2>¿Dónde se guardan tus datos?</h2>
<p>Tus datos y archivos están alojados en <strong>Supabase</strong>, nuestro proveedor de base de datos y alojamiento, en un centro de datos situado en la <strong>Unión Europea (Irlanda)</strong>. Supabase está sujeto a un acuerdo de tratamiento de datos conforme al RGPD. Cada usuario solo puede acceder a sus propios datos y a lo que sus seres queridos comparten con él: lo garantiza la propia base de datos. Las fotos y los PDF se guardan en un espacio privado, accesible solo mediante enlaces temporales. La comunicación entre la app y los servidores está cifrada (HTTPS).</p>
<p>Si algún dato se tratara fuera de la Unión Europea, solo sería con las garantías previstas por el RGPD (por ejemplo, las cláusulas contractuales tipo de la Comisión Europea).</p>
<p>Los recordatorios se programan en tu teléfono o los envía nuestro servidor, por notificación o por correo (regalos y fechas importantes). Las notificaciones enviadas por nuestro servidor pasan por Expo y después por Apple o Google, que reciben un identificador técnico del teléfono y el texto del mensaje. No se utiliza ningún servidor de publicidad ni de seguimiento.</p>
<h3>Nuestros otros proveedores</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, Francia) envía los correos relacionados con tu cuenta (confirmación del registro, contraseña olvidada, contraseña cambiada) y, si los has activado, los recordatorios de caducidad por correo. Brevo solo recibe tu dirección de correo, tu nombre y el contenido de esos mensajes (en un recordatorio: nombre, saldo y fecha de caducidad de los regalos afectados).</li>
  <li><strong>Apple</strong> y <strong>Google</strong>, si decides iniciar sesión con ellos: el inicio de sesión se rige por sus propias normas de privacidad. Solo recibimos la información descrita más arriba.</li>
  <li><strong>Expo</strong> (650 Industries, Estados Unidos), la herramienta con la que se construye la app, proporciona las actualizaciones de la app. Para ello recibe información técnica (versión de la app, tipo de teléfono y de sistema), sin relación con el contenido de tu cuenta.</li>
</ul>

<h2>Cuánto tiempo los conservamos</h2>
<p>Tus datos se conservan mientras exista tu cuenta. Cuando eliminas un regalo, un deseo, una idea o un archivo, se borra. Cuando eliminas tu cuenta (Perfil → Eliminar mi cuenta), todos tus datos y archivos se borran definitivamente.</p>

<h2>Tus derechos</h2>
<p>Puedes en cualquier momento acceder a tus datos, corregirlos, eliminarlos, pedir recibirlos en un formato legible (portabilidad) u oponerte a su tratamiento. La mayoría de estas acciones se hacen directamente en la app. Para lo demás, escribe a {MAIL}: respondemos en el plazo de un mes.</p>
<p>Si consideras que no se respetan tus derechos, puedes presentar una reclamación ante la autoridad de protección de datos de tu país: en España, la AEPD (<a href="https://www.aepd.es">aepd.es</a>).</p>

<h2>Cambios</h2>
<p>Si esta política cambia, se actualizará la fecha que aparece arriba. Si el cambio es importante, te avisaremos en la app.</p>
""",
            },
            "terms": {
                "title": "Términos de uso",
                "body": f"""
<p class="lead">Al usar MemoGift, aceptas estos términos. Los hemos querido breves y claros.</p>

<h2>1. El servicio</h2>
<p>MemoGift es una app que te ayuda a llevar el control de tus tarjetas y vales regalo, de su fecha de validez, de tu lista de deseos y de tus ideas de regalo. La publica {PUBLISHER}. La app es gratuita, con una suscripción opcional: MemoGift Premium.</p>

<h2>2. MemoGift Premium (suscripción opcional)</h2>
<p>La versión gratuita permite guardar un número limitado de vales, ideas, listas y seres queridos con fechas; los límites vigentes se indican en la app. MemoGift Premium elimina esos límites y añade funciones: invitar a tus seres queridos a vincular su cuenta, elegir cuándo recibir los avisos por correo electrónico, ver tus fechas en tu calendario y controlar tus presupuestos de regalos.</p>
<ul>
  <li><strong>Duración y precio</strong>: la suscripción es mensual o anual. Su precio se muestra en la app antes de cualquier compra. Apple o Google cobra el pago en tu cuenta de App Store o Google Play al confirmar la compra.</li>
  <li><strong>Renovación</strong>: la suscripción se renueva automáticamente por la misma duración, salvo que la canceles al menos 24 horas antes de que termine el periodo en curso.</li>
  <li><strong>Cancelación</strong>: puedes cancelar en cualquier momento en los ajustes de suscripciones de App Store o Google Play. Premium sigue activo hasta el final del periodo ya pagado. Eliminar la app o tu cuenta de MemoGift no cancela la suscripción.</li>
  <li><strong>Reembolsos</strong>: Apple o Google gestiona las solicitudes según sus propias normas. Tus derechos legales, incluido un posible derecho de desistimiento, no se ven afectados.</li>
  <li><strong>Cuando termina la suscripción</strong>: todo lo que has guardado sigue accesible. Las funciones Premium se detienen y ya no puedes añadir nada por encima de los límites gratuitos.</li>
  <li><strong>Cambios de precio</strong>: Apple o Google te avisará con antelación y te pedirá tu consentimiento cuando la ley o sus normas lo exijan.</li>
</ul>

<h2>3. Tu cuenta</h2>
<ul>
  <li>Creas una cuenta con un correo electrónico válido y una contraseña que mantienes en secreto.</li>
  <li>Eres responsable de lo que se haga desde tu cuenta.</li>
  <li>Puedes eliminar tu cuenta en cualquier momento desde la app (Perfil → Eliminar mi cuenta).</li>
</ul>

<h2>4. Tus contenidos</h2>
<p>La información, las fotos y los documentos que guardas te pertenecen. Solo nos autorizas a guardarlos y mostrártelos para que la app funcione. Guarda únicamente contenidos que tengas derecho a usar, y nada ilegal. Si compartes una lista o un vale, también lo mostramos a las personas que hayas elegido, o a cualquiera que tenga el enlace de una lista.</p>

<h2>5. Los recordatorios</h2>
<p>MemoGift te ayuda a no olvidar nada, pero no puede garantizar que llegue cada recordatorio (notificaciones desactivadas, teléfono apagado, ajustes del sistema…). Comprueba siempre la fecha de validez indicada por quien emitió el vale: sigues siendo responsable de usar tus regalos a tiempo.</p>

<h2>6. Las tarjetas y vales regalo</h2>
<p>MemoGift no emite, vende ni intercambia tarjetas regalo, y no está vinculada a ninguna marca o tienda. Los importes, códigos y fechas son los que tú introduces. Para cualquier pregunta sobre un vale (saldo, validez, uso), dirígete a la tienda que lo emitió.</p>

<h2>7. Disponibilidad</h2>
<p>Hacemos todo lo posible para que la app funcione sin interrupciones y tus datos estén protegidos, sin poder garantizarlo al 100 %. La app puede evolucionar: pueden añadirse nuevas funciones y modificarse otras.</p>

<h2>8. Responsabilidad</h2>
<p>En la medida en que lo permita la ley, el editor no se hace responsable de la pérdida de valor de una tarjeta regalo (por ejemplo, un vale caducado), ni de los daños indirectos relacionados con el uso de la app. Nada de lo dispuesto en estos términos limita los derechos que te reconoce la ley como consumidor.</p>

<h2>9. Propiedad</h2>
<p>El nombre MemoGift, el logotipo y la propia app pertenecen al editor. Por favor, no los copies ni los reutilices sin autorización.</p>

<h2>10. Cambios</h2>
<p>Estos términos pueden cambiar. La fecha que aparece arriba indica la última actualización; si el cambio es importante, te avisaremos en la app.</p>

<h2>11. Ley aplicable y contacto</h2>
<p>Estos términos se rigen por la ley francesa, sin privarte de la protección que te otorgan las normas imperativas del país en el que resides. ¿Alguna pregunta? Escríbenos: {MAIL}.</p>
""",
            },
            "support": {
                "title": "Soporte",
                "body": f"""
<p class="lead">¿Una pregunta, un problema, una idea para mejorar MemoGift? Escríbenos, te ayudamos con gusto.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Soporte">Escribir a {EMAIL}</a></p>
<p>Para responderte más rápido, indícanos el modelo de tu teléfono y, si puedes, añade una captura de pantalla.</p>

<h2>Preguntas frecuentes</h2>
<details><summary>¿Cómo añado un regalo?</summary>
<p>En «Mis regalos», toca el botón + abajo a la derecha. Solo el nombre es obligatorio; añade la fecha de validez para recibir recordatorios. Puedes adjuntar hasta 5 fotos o PDF y escanear el código del vale con la cámara.</p></details>
<details><summary>¿Cuándo recibiré los recordatorios?</summary>
<p>1 mes, 1 semana y 1 día antes de la fecha de validez de cada regalo. Comprueba que las notificaciones están permitidas en la app (Perfil → Notificaciones) y en los ajustes de tu teléfono.</p></details>
<details><summary>He olvidado mi contraseña</summary>
<p>En la pantalla de inicio de sesión, toca «¿Olvidaste tu contraseña?» e introduce tu correo electrónico: recibirás un enlace para elegir una nueva.</p></details>
<details><summary>No he recibido el correo de confirmación</summary>
<p>Revisa tu carpeta de correo no deseado. Si no lo encuentras, escríbenos desde la dirección que usaste para tu cuenta.</p></details>
<details><summary>¿Cómo elimino mi cuenta y mis datos?</summary>
<p>En la app: Perfil → Eliminar mi cuenta. Tras dos confirmaciones, tu cuenta, tus regalos, deseos, ideas, fotos y PDF se borran definitivamente. También puedes pedírnoslo por correo.</p></details>
<details><summary>¿Están seguros mis datos?</summary>
<p>Sí: cada usuario solo ve sus propios datos, los archivos están en un espacio privado y todo se cifra durante la transferencia. Sin publicidad ni venta de datos. Más detalles en nuestra <a href="../privacy/">política de privacidad</a>.</p></details>
""",
            },
            "confirmed": {
                "title": "¡Correo electrónico confirmado!",
                "text": "¡Gracias! Tu cuenta de MemoGift ya está activa. Vuelve a la app e inicia sesión con tu correo electrónico y tu contraseña.",
            },
        },
        # ------------------------------------------------------------ ITALIANO
        "it": {
            "lang_name": "Italiano",
            "tagline": "Ogni regalo conta",
            "updated": "28 dicembre 2026",
            "updated_label": "Ultimo aggiornamento:",
            "nav": {"privacy": "Privacy", "terms": "Termini di utilizzo", "support": "Supporto"},
            "home": {
                "title": "MemoGift — Ogni regalo conta",
                "description": "MemoGift custodisce le tue carte e i tuoi buoni regalo, ti avvisa prima della scadenza e tiene la tua lista dei desideri e le idee regalo in un unico posto.",
                "intro": "Non lasciare più scadere un buono regalo. MemoGift custodisce le tue carte e i tuoi buoni regalo, ti avvisa prima della data di validità e tiene la tua lista dei desideri e le tue idee regalo in un unico posto.",
                "soon": "Presto su App Store",
            },
            "privacy": {
                "title": "Informativa sulla privacy",
                "body": f"""
<p class="lead">MemoGift è stata pensata per custodire i tuoi regali… e i tuoi dati. Questa pagina spiega in modo semplice quali dati usa l'app, perché e quali sono i tuoi diritti.</p>

<h2>Chi è responsabile dei tuoi dati?</h2>
<p>L'app MemoGift è pubblicata da {PUBLISHER}, a titolo personale. Per qualsiasi domanda sui tuoi dati: {MAIL}.</p>

<h2>I dati che usiamo</h2>
<h3>Il tuo account</h3>
<ul>
  <li>Il tuo indirizzo e-mail e la tua password (la password è cifrata: nessuno può leggerla, nemmeno noi).</li>
  <li>Il tuo nome e, se lo aggiungi, il tuo cognome.</li>
  <li>Le tue preferenze: lingua dell'app, promemoria attivi o no.</li>
  <li>Se accedi con Apple o Google: l'indirizzo e-mail che ci trasmettono (con Apple può trattarsi di un indirizzo di inoltro se scegli di nascondere la tua e-mail) e il tuo nome se lo condividono. Non riceviamo mai la tua password Apple o Google.</li>
</ul>
<h3>Quello che salvi nell'app</h3>
<ul>
  <li>I tuoi regali: nome, codice o riferimento, importo e valuta, data di validità, «regalato da», occasione, sito web, note.</li>
  <li>La tua lista dei desideri e le tue idee regalo, compresi i nomi delle persone a cui vuoi fare un regalo.</li>
  <li>Le foto e i PDF che alleghi (massimo 5 per elemento).</li>
</ul>
<p>Dalla versione 1.2 dell'app:</p>
<ul>
  <li>Le persone a te care: nome, relazione, date importanti (compleanno, onomastico, matrimonio…) e i budget regalo che annoti.</li>
  <li>Il tuo paese e il tuo fuso orario, per calcolare le feste e inviare i promemoria all'ora giusta.</li>
  <li>La tua foto del profilo, se ne aggiungi una. È visibile alle persone collegate al tuo account.</li>
</ul>
<h3>I tuoi contatti (facoltativo, dalla versione 1.2)</h3>
<p>Se scegli di importare delle date, MemoGift legge sul tuo telefono i nomi e le date dei tuoi contatti. Solo i nomi e le date che selezioni vengono salvati nel tuo account. Numeri di telefono, indirizzi ed e-mail non vengono letti. Puoi revocare questa autorizzazione in qualsiasi momento nelle impostazioni del telefono.</p>
<h3>Quello che condividi</h3>
<p>Nulla viene condiviso senza una tua azione. Un buono o una lista che condividi è visibile alle persone scelte, con foto e PDF. Una lista condivisa tramite link è visibile a chiunque abbia il link; puoi disattivarlo. Se qualcuno prenota un regalo senza account, salviamo il nome indicato e una chiave resta nel suo browser per permettere di annullare. Se aggiungi MemoGift al tuo calendario, il tuo servizio di calendario legge le date scelte.</p>
<h3>Quello che non usiamo</h3>
<ul>
  <li>Nessuna pubblicità, nessun tracciamento pubblicitario, nessuna vendita di dati.</li>
  <li>Nessuna geolocalizzazione. I tuoi contatti vengono letti solo se chiedi l'importazione.</li>
  <li>La fotocamera serve solo a fotografare un buono o a scansionarne il codice, quando lo decidi tu. La scansione avviene sul tuo telefono.</li>
</ul>

<h2>Perché usiamo questi dati</h2>
<ul>
  <li>Per far funzionare l'app: creare il tuo account, salvare e mostrare i tuoi regali, desideri e idee sui tuoi dispositivi.</li>
  <li>Per ricordarti le date di validità dei tuoi regali, se lo consenti.</li>
  <li>Per rispondere alle tue richieste di supporto.</li>
</ul>
<p>Questo trattamento è necessario per fornirti il servizio che hai richiesto creando il tuo account (esecuzione di un contratto, art. 6, par. 1, lett. b del GDPR).</p>

<h2>Dove sono conservati i tuoi dati?</h2>
<p>I tuoi dati e i tuoi file sono ospitati da <strong>Supabase</strong>, il nostro fornitore di database e hosting, in un data center situato nell'<strong>Unione europea (Irlanda)</strong>. Supabase è vincolata da un accordo sul trattamento dei dati conforme al GDPR. Ogni utente può accedere solo ai propri dati e a ciò che le persone care condividono con lui: lo garantisce il database stesso. Foto e PDF sono conservati in uno spazio privato, raggiungibile solo tramite link temporanei. Le comunicazioni tra l'app e i server sono cifrate (HTTPS).</p>
<p>Se alcuni dati dovessero essere trattati al di fuori dell'Unione europea, ciò avverrebbe solo con le garanzie previste dal GDPR (ad esempio le clausole contrattuali tipo della Commissione europea).</p>
<p>I promemoria sono programmati sul tuo telefono o inviati dal nostro server, tramite notifica o e-mail (regali e date importanti). Le notifiche inviate dal nostro server passano da Expo e poi da Apple o Google, che ricevono un identificativo tecnico del telefono e il testo del messaggio. Non viene usato alcun server pubblicitario o di tracciamento.</p>
<h3>Gli altri nostri fornitori</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, Francia) invia le e-mail relative al tuo account (conferma della registrazione, password dimenticata, password modificata) e, se li hai attivati, i promemoria di scadenza via e-mail. Brevo riceve solo il tuo indirizzo e-mail, il tuo nome e il contenuto di questi messaggi (per un promemoria: nome, saldo e data di scadenza dei regali interessati).</li>
  <li><strong>Apple</strong> e <strong>Google</strong>, se scegli di accedere con loro: l'accesso segue le loro regole sulla privacy. Riceviamo solo le informazioni descritte sopra.</li>
  <li><strong>Expo</strong> (650 Industries, Stati Uniti), lo strumento con cui è costruita l'app, fornisce gli aggiornamenti dell'app. Per farlo riceve informazioni tecniche (versione dell'app, tipo di telefono e di sistema), senza alcun legame con il contenuto del tuo account.</li>
</ul>

<h2>Per quanto tempo li conserviamo</h2>
<p>I tuoi dati sono conservati finché il tuo account esiste. Quando elimini un regalo, un desiderio, un'idea o un file, viene cancellato. Quando elimini il tuo account (Profilo → Elimina il mio account), tutti i tuoi dati e i tuoi file vengono cancellati definitivamente.</p>

<h2>I tuoi diritti</h2>
<p>Puoi in qualsiasi momento accedere ai tuoi dati, correggerli, cancellarli, chiedere di riceverli in un formato leggibile (portabilità) o opporti al trattamento. La maggior parte di queste azioni si fa direttamente nell'app. Per il resto, scrivi a {MAIL}: rispondiamo entro un mese.</p>
<p>Se ritieni che i tuoi diritti non siano rispettati, puoi presentare un reclamo all'autorità per la protezione dei dati del tuo paese: in Italia, il Garante per la protezione dei dati personali (<a href="https://www.garanteprivacy.it">garanteprivacy.it</a>).</p>

<h2>Modifiche</h2>
<p>Se questa informativa cambia, la data in alto nella pagina verrà aggiornata. In caso di modifiche importanti, ti avviseremo nell'app.</p>
""",
            },
            "terms": {
                "title": "Termini di utilizzo",
                "body": f"""
<p class="lead">Usando MemoGift accetti questi termini. Li abbiamo voluti brevi e chiari.</p>

<h2>1. Il servizio</h2>
<p>MemoGift è un'app che ti aiuta a tenere traccia delle tue carte e dei tuoi buoni regalo, della loro data di validità, della tua lista dei desideri e delle tue idee regalo. L'app è pubblicata da {PUBLISHER}. È gratuita, con un abbonamento facoltativo: MemoGift Premium.</p>

<h2>2. MemoGift Premium (abbonamento facoltativo)</h2>
<p>La versione gratuita permette di salvare un numero limitato di buoni, idee, liste e persone care con date; i limiti in vigore sono indicati nell'app. MemoGift Premium elimina questi limiti e aggiunge funzioni: invitare le persone care a collegare il loro account, scegliere quando ricevere i promemoria via e-mail, vedere le tue date nel tuo calendario e tenere sotto controllo i budget per i regali.</p>
<ul>
  <li><strong>Durata e prezzo</strong>: l'abbonamento è mensile o annuale. Il prezzo è indicato nell'app prima di qualsiasi acquisto. Il pagamento viene addebitato da Apple o Google sul tuo account App Store o Google Play alla conferma dell'acquisto.</li>
  <li><strong>Rinnovo</strong>: l'abbonamento si rinnova automaticamente per la stessa durata, a meno che tu non lo disdica almeno 24 ore prima della fine del periodo in corso.</li>
  <li><strong>Disdetta</strong>: puoi disdire in qualsiasi momento nelle impostazioni degli abbonamenti di App Store o Google Play. Premium resta attivo fino alla fine del periodo già pagato. Eliminare l'app o il tuo account MemoGift non annulla l'abbonamento.</li>
  <li><strong>Rimborsi</strong>: le richieste sono gestite da Apple o Google secondo le loro regole. I tuoi diritti di legge, compreso un eventuale diritto di recesso, restano invariati.</li>
  <li><strong>Alla fine dell'abbonamento</strong>: tutto ciò che hai salvato resta accessibile. Le funzioni Premium si interrompono e non puoi più aggiungere nulla oltre i limiti gratuiti.</li>
  <li><strong>Variazioni di prezzo</strong>: Apple o Google ti avvisa in anticipo e ti chiede il consenso quando la legge o le loro regole lo richiedono.</li>
</ul>

<h2>3. Il tuo account</h2>
<ul>
  <li>Crei un account con un indirizzo e-mail valido e una password che tieni segreta.</li>
  <li>Sei responsabile di ciò che viene fatto dal tuo account.</li>
  <li>Puoi eliminare il tuo account in qualsiasi momento dall'app (Profilo → Elimina il mio account).</li>
</ul>

<h2>4. I tuoi contenuti</h2>
<p>Le informazioni, le foto e i documenti che salvi ti appartengono. Ci autorizzi solo a conservarli e mostrarteli, per far funzionare l'app. Salva solo contenuti che hai il diritto di usare, e niente di illegale. Se condividi una lista o un buono, lo mostriamo anche alle persone che hai scelto, o a chiunque abbia il link di una lista.</p>

<h2>5. I promemoria</h2>
<p>MemoGift ti aiuta a non dimenticare nulla, ma non può garantire che ogni promemoria arrivi (notifiche disattivate, telefono spento, impostazioni di sistema…). Controlla sempre la data di validità indicata da chi ha emesso il buono: resti responsabile di usare i tuoi regali in tempo.</p>

<h2>6. Carte e buoni regalo</h2>
<p>MemoGift non emette, non vende e non scambia carte regalo, e non è legata ad alcun marchio o negozio. Importi, codici e date sono quelli che inserisci tu. Per qualsiasi domanda su un buono (saldo, validità, utilizzo), rivolgiti al negozio che lo ha emesso.</p>

<h2>7. Disponibilità</h2>
<p>Facciamo del nostro meglio perché l'app funzioni senza interruzioni e i tuoi dati siano protetti, senza poterlo garantire al 100 %. L'app può evolvere: possono essere aggiunte nuove funzioni e modificate altre.</p>

<h2>8. Responsabilità</h2>
<p>Nei limiti consentiti dalla legge, l'editore non può essere ritenuto responsabile della perdita di valore di una carta regalo (ad esempio un buono scaduto), né dei danni indiretti legati all'uso dell'app. Nulla in questi termini limita i diritti che la legge ti riconosce come consumatore.</p>

<h2>9. Proprietà</h2>
<p>Il nome MemoGift, il logo e l'app stessa appartengono all'editore. Ti chiediamo di non copiarli né riutilizzarli senza autorizzazione.</p>

<h2>10. Modifiche</h2>
<p>Questi termini possono cambiare. La data in alto nella pagina indica l'ultimo aggiornamento; in caso di modifiche importanti, ti avviseremo nell'app.</p>

<h2>11. Legge applicabile e contatti</h2>
<p>Questi termini sono regolati dalla legge francese, senza privarti della tutela che ti garantiscono le norme imperative del paese in cui risiedi. Una domanda? Scrivici: {MAIL}.</p>
""",
            },
            "support": {
                "title": "Supporto",
                "body": f"""
<p class="lead">Una domanda, un problema, un'idea per migliorare MemoGift? Scrivici, ti aiutiamo volentieri.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Supporto">Scrivi a {EMAIL}</a></p>
<p>Per risponderti più in fretta, indicaci il modello del tuo telefono e, se possibile, aggiungi uno screenshot.</p>

<h2>Domande frequenti</h2>
<details><summary>Come aggiungo un regalo?</summary>
<p>In «I miei regali», tocca il pulsante + in basso a destra. Solo il nome è obbligatorio; aggiungi la data di validità per ricevere i promemoria. Puoi allegare fino a 5 foto o PDF e scansionare il codice del buono con la fotocamera.</p></details>
<details><summary>Quando riceverò i promemoria?</summary>
<p>1 mese, 1 settimana e 1 giorno prima della data di validità di ogni regalo. Controlla che le notifiche siano consentite nell'app (Profilo → Notifiche) e nelle impostazioni del telefono.</p></details>
<details><summary>Ho dimenticato la password</summary>
<p>Nella schermata di accesso, tocca «Password dimenticata?» e inserisci il tuo indirizzo e-mail: riceverai un link per sceglierne una nuova.</p></details>
<details><summary>Non ho ricevuto l'e-mail di conferma</summary>
<p>Controlla la cartella dello spam. Se non la trovi, scrivici dall'indirizzo che hai usato per il tuo account.</p></details>
<details><summary>Come elimino il mio account e i miei dati?</summary>
<p>Nell'app: Profilo → Elimina il mio account. Dopo due conferme, il tuo account, i tuoi regali, desideri, idee, foto e PDF vengono cancellati definitivamente. Puoi anche chiedercelo via e-mail.</p></details>
<details><summary>I miei dati sono al sicuro?</summary>
<p>Sì: ogni utente vede solo i propri dati, i file sono in uno spazio privato e tutto è cifrato durante il trasferimento. Niente pubblicità, nessuna vendita di dati. Dettagli nella nostra <a href="../privacy/">informativa sulla privacy</a>.</p></details>
""",
            },
            "confirmed": {
                "title": "Indirizzo e-mail confermato!",
                "text": "Grazie! Il tuo account MemoGift è ora attivo. Torna nell'app e accedi con il tuo indirizzo e-mail e la tua password.",
            },
        },
    }
