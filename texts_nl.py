"""
Textes du site en néerlandais, « je » comme le tutoiement de l'app (25/12/2026).
L'app n'existe pas encore en néerlandais : les noms des menus de l'app sont laissés en anglais.
À faire relire par un natif, surtout les pages légales.
"""


def texts(PUBLISHER: str, MAIL: str, EMAIL: str, HOST: str) -> dict:
    return {
        "lang_name": "Nederlands",
        "tagline": "Elk cadeau telt",
        "updated": "28 december 2026",
        "terms_updated": "28 december 2026",
        "updated_label": "Laatst bijgewerkt:",
        "og_locale": "nl_NL",
        "nav": {"privacy": "Privacy", "terms": "Gebruiksvoorwaarden", "support": "Support",
                "legal": "Juridische informatie", "delete": "Mijn account verwijderen"},
        "home": {
            "title": "MemoGift — Elk cadeau telt",
            "description": "MemoGift bewaart je cadeaukaarten en cadeaubonnen, herinnert je eraan voordat ze verlopen en houdt je verlanglijst en cadeau-ideeën op één plek.",
            "intro": "Laat nooit meer een cadeaubon verlopen. MemoGift bewaart je cadeaukaarten en cadeaubonnen, waarschuwt je vóór de vervaldatum en houdt je verlanglijst en cadeau-ideeën op één plek.",
            "soon": "Binnenkort in de App Store",
        },
        "privacy": {
            "title": "Privacybeleid",
            "body": f"""
<p class="lead">MemoGift is gemaakt om je cadeaus — en je gegevens — veilig te bewaren. Op deze pagina leggen we eenvoudig uit welke gegevens de app gebruikt, waarom, en welke rechten je hebt.</p>

<h2>Wie is verantwoordelijk voor je gegevens?</h2>
<p>De app MemoGift wordt uitgegeven door {PUBLISHER}, als particulier. Voor elke vraag over je gegevens: {MAIL}.</p>

<h2>De gegevens die we gebruiken</h2>
<h3>Je account</h3>
<ul>
  <li>Je e-mailadres en je wachtwoord (het wachtwoord is versleuteld: niemand kan het lezen, wij ook niet).</li>
  <li>Je voornaam en, als je die invult, je achternaam.</li>
  <li>Je voorkeuren: taal van de app, herinneringen aan of uit.</li>
  <li>Als je inlogt met Apple of Google: het e-mailadres dat ze met ons delen (bij Apple kan dat een doorstuuradres zijn als je ervoor kiest je e-mail te verbergen) en je naam als ze die delen. We ontvangen nooit je wachtwoord van Apple of Google.</li>
</ul>
<h3>Wat je in de app opslaat</h3>
<ul>
  <li>Je cadeaus: naam, code of referentie, bedrag en valuta, vervaldatum, ‘gegeven door’, gelegenheid, website, notities.</li>
  <li>Je verlanglijst en cadeau-ideeën, inclusief de voornamen van de mensen aan wie je iets wilt geven.</li>
  <li>De foto's en pdf's die je toevoegt (maximaal 5 per item).</li>
</ul>
<p>Vanaf versie 1.2 van de app:</p>
<ul>
  <li>Je dierbaren: voornaam of naam, relatie, belangrijke data (verjaardag, naamdag, huwelijk…) en de cadeaubudgetten die je noteert.</li>
  <li>Je land en je tijdzone, om feestdagen te berekenen en herinneringen op het juiste moment te sturen.</li>
  <li>Je profielfoto, als je er een toevoegt. Die is zichtbaar voor de mensen die aan je account gekoppeld zijn.</li>
</ul>
<h3>Je contacten (optioneel, vanaf versie 1.2)</h3>
<p>Als je ervoor kiest data te importeren, leest MemoGift op je telefoon de namen en data van je contacten. Alleen de namen en data die je aanvinkt, worden in je account opgeslagen. Telefoonnummers, adressen en e-mailadressen worden niet gelezen. Je kunt deze toestemming op elk moment intrekken in de instellingen van je telefoon.</p>
<h3>Wat je deelt</h3>
<p>Er wordt niets gedeeld zonder dat jij dat doet. Een bon of lijst die je deelt, is zichtbaar voor de gekozen mensen, met de foto's en pdf's. Een lijst die je via een link deelt, is zichtbaar voor iedereen die de link heeft; je kunt de link uitschakelen. Als iemand zonder account een cadeau reserveert, slaan we de opgegeven voornaam op en blijft er een sleutel in de browser van die persoon staan om te kunnen annuleren. Als je MemoGift aan je agenda toevoegt, leest je agendadienst de gekozen data.</p>
<h3>Wat we niet gebruiken</h3>
<ul>
  <li>Geen advertenties, geen advertentietracking, geen verkoop van gegevens.</li>
  <li>Geen locatie. Je contacten worden alleen gelezen als je om de import vraagt.</li>
  <li>De camera wordt alleen gebruikt om een bon te fotograferen of de code ervan te scannen, wanneer jij dat wilt. Het scannen gebeurt op je telefoon.</li>
</ul>

<h2>Waarom we deze gegevens gebruiken</h2>
<ul>
  <li>Om de app te laten werken: je account aanmaken, je cadeaus, wensen en ideeën opslaan en tonen op je apparaten.</li>
  <li>Om je te herinneren aan de vervaldata van je cadeaus, als je dat toestaat.</li>
  <li>Om je supportvragen te beantwoorden.</li>
</ul>
<p>Deze verwerking is nodig om je de dienst te leveren waarom je hebt gevraagd door je account aan te maken (uitvoering van een overeenkomst, artikel 6, lid 1, onder b, AVG).</p>

<h2>Waar worden je gegevens opgeslagen?</h2>
<p>Je gegevens en bestanden worden gehost door <strong>Supabase</strong>, onze aanbieder van database en hosting, in een datacenter in de <strong>Europese Unie (Ierland)</strong>. Supabase is gebonden aan een verwerkersovereenkomst die voldoet aan de AVG. Elke gebruiker heeft alleen toegang tot de eigen gegevens en tot wat dierbaren delen: dat wordt door de database zelf afgedwongen. Foto's en pdf's staan in een privéopslag, alleen bereikbaar via tijdelijke links. Het verkeer tussen de app en de servers is versleuteld (HTTPS).</p>
<p>Mochten gegevens buiten de Europese Unie worden verwerkt, dan gebeurt dat alleen met de waarborgen die de AVG voorschrijft (bijvoorbeeld de modelcontractbepalingen van de Europese Commissie).</p>
<p>Herinneringen worden op je telefoon ingepland of door onze server verstuurd, als melding of per e-mail (cadeaus en belangrijke data). Meldingen van onze server lopen via Expo en daarna via Apple of Google, die een technische identificatie van de telefoon en de tekst van het bericht ontvangen. Er wordt geen advertentie- of trackingserver gebruikt.</p>
<h3>Onze andere dienstverleners</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, Frankrijk) verstuurt de e-mails over je account (bevestiging van de registratie, wachtwoord vergeten, wachtwoord gewijzigd) en, als je ze hebt ingeschakeld, herinneringen per e-mail vóór de vervaldatum. Brevo ontvangt alleen je e-mailadres, je voornaam en de inhoud van die berichten (bij een herinnering: naam, saldo en vervaldatum van de betreffende cadeaus).</li>
  <li><strong>Apple</strong> en <strong>Google</strong>, als je ervoor kiest met hen in te loggen: het inloggen volgt hun eigen privacyregels. We ontvangen alleen de hierboven beschreven informatie.</li>
  <li><strong>Expo</strong> (650 Industries, Verenigde Staten), de tool waarmee de app is gebouwd, levert de updates van de app. Daarvoor ontvangt het technische informatie (versie van de app, type telefoon en systeem), los van de inhoud van je account.</li>
</ul>

<h2>Hoelang we ze bewaren</h2>
<p>Je gegevens worden bewaard zolang je account bestaat. Wanneer je een cadeau, wens, idee of bestand verwijdert, wordt het gewist. Wanneer je je account verwijdert (Profile → Delete my account), worden al je gegevens en bestanden definitief gewist.</p>

<h2>Je rechten</h2>
<p>Je kunt je gegevens op elk moment inzien, corrigeren of verwijderen, vragen om ze in een leesbaar formaat te ontvangen (overdraagbaarheid) of bezwaar maken tegen een verwerking. Het meeste kun je rechtstreeks in de app doen. Voor de rest kun je mailen naar {MAIL}: we antwoorden binnen een maand.</p>
<p>Vind je dat je rechten niet worden gerespecteerd, dan kun je een klacht indienen bij de Autoriteit Persoonsgegevens (<a href="https://www.autoriteitpersoonsgegevens.nl">autoriteitpersoonsgegevens.nl</a>) of bij de gegevensbeschermingsautoriteit van je land.</p>

<h2>Wijzigingen</h2>
<p>Als dit beleid verandert, wordt de datum bovenaan deze pagina bijgewerkt. Bij een belangrijke wijziging laten we het je weten in de app.</p>
""",
        },
        "terms": {
            "title": "Gebruiksvoorwaarden",
            "body": f"""
<p class="lead">Door MemoGift te gebruiken, ga je akkoord met deze voorwaarden. We hebben ze kort en duidelijk gehouden.</p>

<h2>1. De dienst</h2>
<p>MemoGift is een app die je helpt je cadeaukaarten en cadeaubonnen, hun vervaldata, je verlanglijst en je cadeau-ideeën bij te houden. De app wordt uitgegeven door {PUBLISHER}. De app is gratis, met een optioneel abonnement: MemoGift Premium.</p>

<h2>2. MemoGift Premium (optioneel abonnement)</h2>
<p>Met de gratis versie kun je een beperkt aantal bonnen, ideeën, lijsten en dierbaren met datums opslaan; de huidige limieten staan in de app. MemoGift Premium heft deze limieten op en voegt functies toe: je dierbaren uitnodigen om hun account te koppelen, zelf kiezen wanneer je herinneringen per e-mail krijgt, je datums in je agenda zien en je cadeaubudgetten bijhouden.</p>
<ul>
  <li><strong>Duur en prijs</strong>: het abonnement is maandelijks of jaarlijks. De prijs staat in de app vóór elke aankoop. Apple of Google brengt het bedrag in rekening via je App Store- of Google Play-account zodra je de aankoop bevestigt.</li>
  <li><strong>Verlenging</strong>: het abonnement wordt automatisch met dezelfde duur verlengd, tenzij je het minstens 24 uur vóór het einde van de lopende periode opzegt.</li>
  <li><strong>Opzeggen</strong>: je kunt op elk moment opzeggen in de abonnementsinstellingen van de App Store of Google Play. Premium blijft actief tot het einde van de al betaalde periode. Als je de app of je MemoGift-account verwijdert, wordt het abonnement niet opgezegd.</li>
  <li><strong>Terugbetaling</strong>: aanvragen worden behandeld door Apple of Google, volgens hun eigen regels. Je wettelijke rechten, waaronder een eventueel herroepingsrecht, blijven gelden.</li>
  <li><strong>Na afloop van het abonnement</strong>: alles wat je hebt opgeslagen blijft toegankelijk. De Premium-functies stoppen en je kunt boven de gratis limieten niets meer toevoegen.</li>
  <li><strong>Prijswijzigingen</strong>: Apple of Google laat het je vooraf weten en vraagt je toestemming wanneer de wet of hun regels dat vereisen.</li>
</ul>

<h2>3. Je account</h2>
<ul>
  <li>Je maakt een account aan met een geldig e-mailadres en een wachtwoord dat je geheimhoudt.</li>
  <li>Je bent verantwoordelijk voor wat er vanuit je account gebeurt.</li>
  <li>Je kunt je account op elk moment verwijderen in de app (Profile → Delete my account).</li>
</ul>

<h2>4. Je inhoud</h2>
<p>De informatie, foto's en documenten die je opslaat, zijn van jou. Je staat ons alleen toe ze voor jou op te slaan en te tonen, zodat de app werkt. Sla alleen inhoud op die je mag gebruiken, en niets illegaals. Als je een lijst of een bon deelt, tonen we die ook aan de mensen die je hebt gekozen, of aan iedereen die de link naar een lijst heeft.</p>

<h2>5. Herinneringen</h2>
<p>MemoGift helpt je niets te vergeten, maar kan niet garanderen dat elke herinnering aankomt (meldingen uitgeschakeld, telefoon uit, systeeminstellingen…). Controleer altijd de vervaldatum die de uitgever van de bon vermeldt: je blijft zelf verantwoordelijk om je cadeaus op tijd te gebruiken.</p>

<h2>6. Cadeaukaarten en cadeaubonnen</h2>
<p>MemoGift geeft geen cadeaukaarten uit, verkoopt of ruilt ze niet, en is niet verbonden aan een winkel of merk. Bedragen, codes en data zijn de gegevens die jij invoert. Voor elke vraag over een bon (saldo, geldigheid, gebruik) neem je contact op met de winkel die hem heeft uitgegeven.</p>

<h2>7. Beschikbaarheid</h2>
<p>We doen ons best om de app zonder onderbreking te laten werken en je gegevens te beschermen, maar kunnen dat niet voor 100 % garanderen. De app kan veranderen: er kunnen nieuwe functies bijkomen en andere worden aangepast.</p>

<h2>8. Aansprakelijkheid</h2>
<p>Voor zover de wet dat toestaat, kan de uitgever niet aansprakelijk worden gesteld voor waardeverlies van een cadeaubon (bijvoorbeeld een verlopen bon), noch voor indirecte schade door het gebruik van de app. Niets in deze voorwaarden beperkt de rechten die je als consument volgens de wet hebt.</p>

<h2>9. Eigendom</h2>
<p>De naam MemoGift, het logo en de app zelf zijn eigendom van de uitgever. Kopieer of hergebruik ze niet zonder toestemming.</p>

<h2>10. Wijzigingen</h2>
<p>Deze voorwaarden kunnen veranderen. De datum bovenaan deze pagina toont de laatste update; bij een belangrijke wijziging laten we het je weten in de app.</p>

<h2>11. Toepasselijk recht en contact</h2>
<p>Op deze voorwaarden is het Franse recht van toepassing, zonder dat je de bescherming verliest van de dwingende regels van het land waar je woont. Een vraag? Mail ons: {MAIL}.</p>
""",
        },
        "support": {
            "title": "Support",
            "body": f"""
<p class="lead">Een vraag, een probleem, een idee om MemoGift beter te maken? Schrijf ons — we helpen je graag.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Support">Mail naar {EMAIL}</a></p>
<p>Om je sneller te kunnen helpen: vermeld het model van je telefoon en voeg, als het kan, een schermafbeelding toe.</p>

<h2>Veelgestelde vragen</h2>
<details><summary>In welke talen is de app beschikbaar?</summary>
<p>Op dit moment is de app beschikbaar in het Engels, Frans, Duits, Spaans en Italiaans. De namen van de menu's op deze pagina staan in het Engels, zoals in de app.</p></details>
<details><summary>Hoe voeg ik een cadeau toe?</summary>
<p>Tik in ‘My gifts’ op de knop + rechtsonder. Alleen de naam is verplicht; voeg de vervaldatum toe om herinneringen te krijgen. Je kunt tot 5 foto's of pdf's toevoegen en de code van de bon scannen met je camera.</p></details>
<details><summary>Wanneer krijg ik herinneringen?</summary>
<p>1 maand, 1 week en 1 dag vóór de vervaldatum van elk cadeau. Controleer of meldingen zijn toegestaan in de app (Profile → Notifications) en in de instellingen van je telefoon.</p></details>
<details><summary>Ik ben mijn wachtwoord vergeten</summary>
<p>Tik op het inlogscherm op ‘Forgot password?’ en vul je e-mailadres in: je ontvangt een link om een nieuw wachtwoord te kiezen.</p></details>
<details><summary>Ik heb de bevestigingsmail niet ontvangen</summary>
<p>Kijk in je map met spam of ongewenste e-mail. Vind je hem niet, schrijf ons dan vanaf het adres dat je voor je account hebt gebruikt.</p></details>
<details><summary>Hoe verwijder ik mijn account en mijn gegevens?</summary>
<p>In de app: Profile → Delete my account. Na twee bevestigingen worden je account, cadeaus, wensen, ideeën, foto's en pdf's definitief gewist. Je kunt het ons ook per e-mail vragen.</p></details>
<details><summary>Zijn mijn gegevens veilig?</summary>
<p>Ja: elke gebruiker ziet alleen zijn eigen gegevens, bestanden staan in een privéopslag en alles is versleuteld tijdens het verzenden. Geen advertenties, geen verkoop van gegevens. Meer in ons <a href="../privacy/">privacybeleid</a>.</p></details>
""",
        },
        "confirmed": {
            "title": "E-mailadres bevestigd!",
            "text": "Bedankt! Je MemoGift-account is nu actief. Ga terug naar de app en log in met je e-mailadres en wachtwoord.",
        },
        "privacy_hosting": """
<h2>Hosting van de website memogift.com</h2>
<p>De website wordt gehost door IONOS (Frankrijk / Europese Unie). Zoals elke hostingprovider registreert IONOS bij elk bezoek automatisch enkele technische gegevens (IP-adres, datum en tijd, opgevraagde pagina, browser) in logbestanden, om de dienst veilig en werkend te houden. Deze logbestanden worden door de hostingprovider een beperkte tijd bewaard en worden door MemoGift niet gebruikt om je te volgen of voor advertenties. De website gebruikt geen cookies, geen bezoekersstatistieken en geen advertentietrackers.</p>
""",
        "legal": {
            "title": "Juridische informatie",
            "body": f"""
<h2>Uitgever</h2>
<p>De website memogift.com en de app MemoGift worden uitgegeven door {PUBLISHER}, natuurlijk persoon, op niet-professionele basis.<br>Contact: {MAIL}</p>
<p>Overeenkomstig artikel 6-III-2 van de Franse wet nr. 2004-575 van 21 juni 2004 (LCEN) zijn de persoonlijke gegevens van de uitgever aan de hostingprovider verstrekt en worden ze hier niet gepubliceerd.</p>
<h2>Verantwoordelijke uitgever</h2>
<p>{PUBLISHER}</p>
<h2>Hosting van de website</h2>
<p>{HOST}</p>
<h2>Gegevens van de app</h2>
<p>Accounts en gegevens van de app (cadeaus, lijsten, foto's en pdf's) worden gehost door Supabase. E-mails worden verstuurd via Brevo. De details staan in het <a href="../privacy/">privacybeleid</a>.</p>
<h2>Intellectueel eigendom</h2>
<p>De naam MemoGift, het logo en de inhoud van de website zijn eigendom van de uitgever. De lettertypen DM Sans, Fraunces en Lato worden gebruikt onder de SIL Open Font License 1.1.</p>
""",
        },
        "delete": {
            "title": "Mijn account verwijderen",
            "body": f"""
<p class="lead">Je kunt je MemoGift-account en alle bijbehorende gegevens op elk moment verwijderen, met of zonder de app.</p>
<h2>In de app</h2>
<p>Open <strong>Profile → Delete my account</strong> en bevestig twee keer. De verwijdering is direct en definitief.</p>
<h2>Zonder de app</h2>
<p>Heb je de app niet meer? Mail naar {MAIL} <strong>vanaf het e-mailadres van je MemoGift-account</strong>, met als onderwerp ‘Mijn account verwijderen’. We verwijderen het account en bevestigen het je binnen uiterlijk een maand.</p>
<h2>Wat wordt verwijderd</h2>
<p>Je account (e-mail, voornaam, achternaam, voorkeuren), je cadeaus, je verlanglijst, je ideeën, toegevoegde foto's en pdf's en de geschiedenis van de herinneringen per e-mail. Er wordt niets bewaard, behalve wat we wettelijk zouden moeten bewaren.</p>
""",
        },
        "not_found": ("Pagina niet gevonden", "Deze pagina bestaat niet (of niet meer)."),
        "store_alt": ("Download in de App Store", "Ontdek het op Google Play"),
        "play_label": "Openen",
        "follow_us": "Volg ons",
        "videos": {"title": "MemoGift in 30 seconden", "bon-cadeau": "De vergeten cadeaubon", "caisse": "De rij bij de kassa"},
        "og": ("Elk cadeau telt", "Cadeaukaarten, wensen en cadeau-ideeën,", "met herinneringen voordat ze verlopen."),
    }
