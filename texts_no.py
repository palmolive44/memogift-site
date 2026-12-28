"""
Textes du site en norvégien (bokmål), « du » comme le tutoiement de l'app (25/12/2026).
L'app n'existe pas encore en norvégien : les noms des menus de l'app sont laissés en anglais.
À faire relire par un natif, surtout les pages légales.
"""


def texts(PUBLISHER: str, MAIL: str, EMAIL: str, HOST: str) -> dict:
    return {
        "lang_name": "Norsk",
        "tagline": "Hver gave teller",
        "updated": "28. desember 2026",
        "terms_updated": "28. desember 2026",
        "updated_label": "Sist oppdatert:",
        "og_locale": "nb_NO",
        "nav": {"privacy": "Personvern", "terms": "Vilkår for bruk", "support": "Support",
                "legal": "Juridisk informasjon", "delete": "Slett kontoen min"},
        "home": {
            "title": "MemoGift — Hver gave teller",
            "description": "MemoGift tar vare på gavekortene dine, minner deg på dem før de utløper og samler ønskelisten og gaveideene dine på ett sted.",
            "intro": "La aldri et gavekort utløpe igjen. MemoGift tar vare på gavekortene dine, minner deg på dem før utløpsdatoen og samler ønskelisten og gaveideene dine på ett sted.",
            "soon": "Kommer snart i App Store",
        },
        "privacy": {
            "title": "Personvernerklæring",
            "body": f"""
<p class="lead">MemoGift er laget for å ta vare på gavene dine – og opplysningene dine. På denne siden forklarer vi enkelt hvilke opplysninger appen bruker, hvorfor, og hvilke rettigheter du har.</p>

<h2>Hvem er ansvarlig for opplysningene dine?</h2>
<p>Appen MemoGift utgis av {PUBLISHER} som privatperson. Har du spørsmål om opplysningene dine: {MAIL}.</p>

<h2>Opplysningene vi bruker</h2>
<h3>Kontoen din</h3>
<ul>
  <li>E-postadressen og passordet ditt (passordet er kryptert: ingen kan lese det, heller ikke vi).</li>
  <li>Fornavnet ditt og, hvis du legger det inn, etternavnet ditt.</li>
  <li>Innstillingene dine: appens språk, påminnelser på eller av.</li>
  <li>Hvis du logger inn med Apple eller Google: e-postadressen de deler med oss (hos Apple kan det være en videresendingsadresse hvis du velger å skjule e-posten din) og navnet ditt hvis de deler det. Vi får aldri passordet ditt til Apple eller Google.</li>
</ul>
<h3>Det du lagrer i appen</h3>
<ul>
  <li>Gavene dine: navn, kode eller referanse, beløp og valuta, utløpsdato, «fra», anledning, nettsted, notater.</li>
  <li>Ønskelisten og gaveideene dine, inkludert fornavnene til personene du vil gi noe til.</li>
  <li>Bilder og PDF-er du legger ved (maks. 5 per element).</li>
</ul>
<p>Fra versjon 1.2 av appen:</p>
<ul>
  <li>Dine nærmeste: fornavn eller navn, relasjon, viktige datoer (bursdag, navnedag, bryllup …) og gavebudsjettene du noterer.</li>
  <li>Landet og tidssonen din, for å beregne merkedager og sende påminnelser til riktig tid.</li>
  <li>Profilbildet ditt, hvis du legger til et. Det er synlig for personene som er koblet til kontoen din.</li>
</ul>
<h3>Kontaktene dine (valgfritt, fra versjon 1.2)</h3>
<p>Hvis du velger å importere datoer, leser MemoGift navnene og datoene til kontaktene på telefonen din. Bare navnene og datoene du krysser av for, lagres i kontoen din. Telefonnumre, adresser og e-postadresser leses ikke. Du kan når som helst trekke tilbake tillatelsen i innstillingene på telefonen.</p>
<h3>Det du deler</h3>
<p>Ingenting deles uten at du selv gjør det. Et gavekort eller en liste du deler, er synlig for personene du velger, med bilder og PDF-er. En liste som deles med lenke, er synlig for alle som har lenken; du kan slå den av. Hvis noen reserverer en gave uten konto, lagrer vi fornavnet som oppgis, og en nøkkel blir liggende i nettleseren til personen slik at reservasjonen kan avbestilles. Hvis du legger MemoGift til i kalenderen din, leser kalendertjenesten datoene du har valgt.</p>
<h3>Det vi ikke bruker</h3>
<ul>
  <li>Ingen reklame, ingen annonsesporing, ingen salg av opplysninger.</li>
  <li>Ingen posisjon. Kontaktene dine leses bare hvis du ber om import.</li>
  <li>Kameraet brukes bare til å ta bilde av et gavekort eller skanne koden på det, når du selv velger det. Skanningen skjer på telefonen din.</li>
</ul>

<h2>Hvorfor vi bruker disse opplysningene</h2>
<ul>
  <li>For at appen skal fungere: opprette kontoen din, lagre og vise gavene, ønskene og ideene dine på enhetene dine.</li>
  <li>For å minne deg på utløpsdatoene til gavene dine, hvis du tillater det.</li>
  <li>For å svare på supporthenvendelsene dine.</li>
</ul>
<p>Behandlingen er nødvendig for å levere tjenesten du ba om da du opprettet kontoen (oppfyllelse av en avtale, personvernforordningen artikkel 6 nr. 1 bokstav b).</p>

<h2>Hvor lagres opplysningene dine?</h2>
<p>Opplysningene og filene dine lagres hos <strong>Supabase</strong>, vår leverandør av database og hosting, i et datasenter i <strong>Den europeiske union (Irland)</strong>. Supabase er bundet av en databehandleravtale i samsvar med personvernforordningen. Hver bruker har bare tilgang til sine egne opplysninger og det som de nærmeste deler: det sikrer databasen selv. Bilder og PDF-er ligger i et privat lagringsområde som bare kan nås via midlertidige lenker. Trafikken mellom appen og serverne er kryptert (HTTPS).</p>
<p>Skulle opplysninger behandles utenfor EU/EØS, skjer det bare med de garantiene personvernforordningen krever (for eksempel EU-kommisjonens standard personvernbestemmelser).</p>
<p>Påminnelsene planlegges på telefonen din eller sendes fra serveren vår, som varsel eller på e-post (gaver og viktige datoer). Varsler fra serveren vår går via Expo og deretter via Apple eller Google, som mottar en teknisk identifikator for telefonen og teksten i meldingen. Ingen reklame- eller sporingsserver brukes.</p>
<h3>Våre andre leverandører</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, Frankrike) sender e-post knyttet til kontoen din (bekreftelse av registrering, glemt passord, endret passord) og, hvis du har slått dem på, påminnelser på e-post før utløp. Brevo mottar bare e-postadressen din, fornavnet ditt og innholdet i disse meldingene (for en påminnelse: navn, saldo og utløpsdato for de aktuelle gavene).</li>
  <li><strong>Apple</strong> og <strong>Google</strong>, hvis du velger å logge inn med dem: innloggingen følger deres egne personvernregler. Vi mottar bare opplysningene som er beskrevet ovenfor.</li>
  <li><strong>Expo</strong> (650 Industries, USA), verktøyet appen er bygget med, leverer appens oppdateringer. For å gjøre det mottar det teknisk informasjon (appversjon, type telefon og system), uten tilknytning til innholdet i kontoen din.</li>
</ul>

<h2>Hvor lenge vi lagrer dem</h2>
<p>Opplysningene dine lagres så lenge kontoen din finnes. Når du sletter en gave, et ønske, en idé eller en fil, blir den slettet. Når du sletter kontoen din (Profile → Delete my account), slettes alle opplysningene og filene dine permanent.</p>

<h2>Dine rettigheter</h2>
<p>Du kan når som helst få innsyn i opplysningene dine, rette dem, slette dem, be om å få dem i et lesbart format (dataportabilitet) eller protestere mot en behandling. Det meste gjør du direkte i appen. For resten kan du skrive til {MAIL}: vi svarer innen én måned.</p>
<p>Hvis du mener at rettighetene dine ikke blir respektert, kan du klage til Datatilsynet (<a href="https://www.datatilsynet.no">www.datatilsynet.no</a>) eller til personvernmyndigheten i landet ditt.</p>

<h2>Endringer</h2>
<p>Hvis denne erklæringen endres, oppdateres datoen øverst på siden. Ved viktige endringer gir vi deg beskjed i appen.</p>
""",
        },
        "terms": {
            "title": "Vilkår for bruk",
            "body": f"""
<p class="lead">Ved å bruke MemoGift godtar du disse vilkårene. Vi har gjort dem korte og tydelige.</p>

<h2>1. Tjenesten</h2>
<p>MemoGift er en app som hjelper deg å holde oversikt over gavekortene dine, utløpsdatoene deres, ønskelisten din og gaveideene dine. Appen utgis av {PUBLISHER}. Den er gratis, med et valgfritt abonnement: MemoGift Premium.</p>

<h2>2. MemoGift Premium (valgfritt abonnement)</h2>
<p>I gratisversjonen kan du lagre et begrenset antall gavekort, ideer, lister og dine nærmeste med datoer; gjeldende grenser vises i appen. MemoGift Premium fjerner disse grensene og legger til funksjoner: invitere dine nærmeste til å koble til kontoen sin, velge når du får påminnelser på e-post, se datoene dine i kalenderen din og holde oversikt over gavebudsjettene dine.</p>
<ul>
  <li><strong>Varighet og pris</strong>: abonnementet er månedlig eller årlig. Prisen vises i appen før hvert kjøp. Betalingen trekkes av Apple eller Google via App Store- eller Google Play-kontoen din når du bekrefter kjøpet.</li>
  <li><strong>Fornyelse</strong>: abonnementet fornyes automatisk med samme varighet, med mindre du sier det opp minst 24 timer før inneværende periode er slutt.</li>
  <li><strong>Oppsigelse</strong>: du kan når som helst si opp i abonnementsinnstillingene i App Store eller Google Play. Premium er aktivt ut perioden du allerede har betalt for. Å slette appen eller MemoGift-kontoen din sier ikke opp abonnementet.</li>
  <li><strong>Refusjon</strong>: forespørsler behandles av Apple eller Google etter deres regler. Dine lovfestede rettigheter, inkludert en eventuell angrerett, påvirkes ikke.</li>
  <li><strong>Når abonnementet avsluttes</strong>: alt du har lagret, er fortsatt tilgjengelig. Premium-funksjonene stopper, og du kan ikke lenger legge til noe utover gratisgrensene.</li>
  <li><strong>Prisendringer</strong>: Apple eller Google varsler deg på forhånd og ber om samtykke når loven eller reglene deres krever det.</li>
</ul>

<h2>3. Kontoen din</h2>
<ul>
  <li>Du oppretter en konto med en gyldig e-postadresse og et passord du holder hemmelig.</li>
  <li>Du er ansvarlig for det som gjøres fra kontoen din.</li>
  <li>Du kan når som helst slette kontoen din i appen (Profile → Delete my account).</li>
</ul>

<h2>4. Innholdet ditt</h2>
<p>Informasjonen, bildene og dokumentene du lagrer, tilhører deg. Du gir oss bare lov til å lagre og vise dem for deg, slik at appen fungerer. Lagre bare innhold du har rett til å bruke, og ingenting ulovlig. Hvis du deler en liste eller et gavekort, viser vi det også til personene du har valgt, eller til alle som har lenken til en liste.</p>

<h2>5. Påminnelser</h2>
<p>MemoGift hjelper deg å huske, men kan ikke garantere at hver påminnelse kommer frem (varsler slått av, telefonen avslått, systeminnstillinger …). Sjekk alltid utløpsdatoen som utstederen av gavekortet oppgir: du er selv ansvarlig for å bruke gavene dine i tide.</p>

<h2>6. Gavekort</h2>
<p>MemoGift utsteder, selger eller bytter ikke gavekort og er ikke tilknyttet noen butikk eller kjede. Beløp, koder og datoer er de du selv legger inn. Har du spørsmål om et gavekort (saldo, gyldighet, bruk), må du kontakte butikken som utstedte det.</p>

<h2>7. Tilgjengelighet</h2>
<p>Vi gjør vårt beste for at appen skal fungere uten avbrudd og at opplysningene dine skal være beskyttet, men kan ikke garantere det 100 %. Appen kan utvikle seg: nye funksjoner kan legges til og andre endres.</p>

<h2>8. Ansvar</h2>
<p>Så langt loven tillater, kan utgiveren ikke holdes ansvarlig for at et gavekort mister verdien (for eksempel et utløpt gavekort), eller for indirekte skader knyttet til bruken av appen. Ingenting i disse vilkårene begrenser rettighetene du har etter loven som forbruker.</p>

<h2>9. Eiendomsrett</h2>
<p>Navnet MemoGift, logoen og selve appen tilhører utgiveren. Ikke kopier eller gjenbruk dem uten tillatelse.</p>

<h2>10. Endringer</h2>
<p>Disse vilkårene kan endres. Datoen øverst på siden viser siste oppdatering; ved viktige endringer gir vi deg beskjed i appen.</p>

<h2>11. Lovvalg og kontakt</h2>
<p>Vilkårene reguleres av fransk lov, uten at du mister vernet som ufravikelige regler i landet der du bor, gir deg. Har du et spørsmål? Skriv til oss: {MAIL}.</p>
""",
        },
        "support": {
            "title": "Support",
            "body": f"""
<p class="lead">Et spørsmål, et problem, en idé for å gjøre MemoGift bedre? Skriv til oss – vi hjelper gjerne.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Support">Skriv til {EMAIL}</a></p>
<p>For at vi skal kunne svare raskere: oppgi telefonmodellen din og legg gjerne ved et skjermbilde.</p>

<h2>Vanlige spørsmål</h2>
<details><summary>Hvilke språk finnes appen på?</summary>
<p>Foreløpig finnes appen på engelsk, fransk, tysk, spansk og italiensk. Menynavnene på denne siden står på engelsk, slik de vises i appen.</p></details>
<details><summary>Hvordan legger jeg til en gave?</summary>
<p>Trykk på knappen + nederst til høyre i «My gifts». Bare navnet er obligatorisk; legg til utløpsdatoen for å få påminnelser. Du kan legge ved opptil 5 bilder eller PDF-er og skanne koden på gavekortet med kameraet.</p></details>
<details><summary>Når får jeg påminnelser?</summary>
<p>1 måned, 1 uke og 1 dag før utløpsdatoen for hver gave. Sjekk at varsler er tillatt i appen (Profile → Notifications) og i innstillingene på telefonen din.</p></details>
<details><summary>Jeg har glemt passordet mitt</summary>
<p>Trykk på «Forgot password?» på innloggingsskjermen og skriv inn e-postadressen din: du får en lenke for å velge et nytt.</p></details>
<details><summary>Jeg har ikke fått bekreftelsese-posten</summary>
<p>Se i søppelpostmappen. Finner du den ikke, skriv til oss fra adressen du brukte for kontoen din.</p></details>
<details><summary>Hvordan sletter jeg kontoen min og opplysningene mine?</summary>
<p>I appen: Profile → Delete my account. Etter to bekreftelser slettes kontoen din, gavene, ønskene, ideene, bildene og PDF-ene dine permanent. Du kan også be oss om det på e-post.</p></details>
<details><summary>Er opplysningene mine trygge?</summary>
<p>Ja: hver bruker ser bare sine egne opplysninger, filene ligger i et privat lagringsområde og alt er kryptert under overføring. Ingen reklame, ingen salg av opplysninger. Les mer i <a href="../privacy/">personvernerklæringen</a> vår.</p></details>
""",
        },
        "confirmed": {
            "title": "E-postadressen er bekreftet!",
            "text": "Takk! MemoGift-kontoen din er nå aktiv. Gå tilbake til appen og logg inn med e-postadressen og passordet ditt.",
        },
        "privacy_hosting": """
<h2>Hosting av nettstedet memogift.com</h2>
<p>Nettstedet hostes av IONOS (Frankrike / Den europeiske union). Som alle hostingleverandører registrerer IONOS automatisk noen tekniske opplysninger ved hvert besøk (IP-adresse, dato og klokkeslett, forespurt side, nettleser) i loggfiler, for å holde tjenesten sikker og i drift. Loggene lagres en begrenset periode av hostingleverandøren og brukes ikke av MemoGift til å spore deg eller til reklame. Nettstedet bruker ingen informasjonskapsler, ingen besøksmåling og ingen annonsesporing.</p>
""",
        "legal": {
            "title": "Juridisk informasjon",
            "body": f"""
<h2>Utgiver</h2>
<p>Nettstedet memogift.com og appen MemoGift utgis av {PUBLISHER}, privatperson, uten næringsvirksomhet.<br>Kontakt: {MAIL}</p>
<p>I samsvar med artikkel 6-III-2 i den franske loven nr. 2004-575 av 21. juni 2004 (LCEN) er utgiverens personlige kontaktopplysninger gitt til hostingleverandøren og publiseres ikke her.</p>
<h2>Ansvarlig redaktør</h2>
<p>{PUBLISHER}</p>
<h2>Hosting av nettstedet</h2>
<p>{HOST}</p>
<h2>Appens opplysninger</h2>
<p>Kontoer og appens opplysninger (gaver, lister, bilder og PDF-er) lagres hos Supabase. E-post sendes via Brevo. Detaljene står i <a href="../privacy/">personvernerklæringen</a>.</p>
<h2>Immaterielle rettigheter</h2>
<p>Navnet MemoGift, logoen og innholdet på nettstedet tilhører utgiveren. Skrifttypene DM Sans, Fraunces og Lato brukes under lisensen SIL Open Font License 1.1.</p>
""",
        },
        "delete": {
            "title": "Slett kontoen min",
            "body": f"""
<p class="lead">Du kan når som helst slette MemoGift-kontoen din og alle tilhørende opplysninger, med eller uten appen.</p>
<h2>I appen</h2>
<p>Åpne <strong>Profile → Delete my account</strong> og bekreft to ganger. Slettingen skjer umiddelbart og er permanent.</p>
<h2>Uten appen</h2>
<p>Har du ikke appen lenger? Skriv til {MAIL} <strong>fra e-postadressen til MemoGift-kontoen din</strong>, med emnet «Slett kontoen min». Vi sletter kontoen og bekrefter det innen høyst én måned.</p>
<h2>Dette slettes</h2>
<p>Kontoen din (e-post, fornavn, etternavn, innstillinger), gavene dine, ønskelisten din, ideene dine, vedlagte bilder og PDF-er og historikken over påminnelser på e-post. Ingenting lagres, bortsett fra det loven eventuelt pålegger oss å lagre.</p>
""",
        },
        "not_found": ("Fant ikke siden", "Denne siden finnes ikke (eller finnes ikke lenger)."),
        "store_alt": ("Last ned fra App Store", "Tilgjengelig på Google Play"),
        "play_label": "Åpne",
        "follow_us": "Følg oss",
        "videos": {"title": "MemoGift på 30 sekunder", "bon-cadeau": "Det glemte gavekortet", "caisse": "Køen i kassen"},
        "og": ("Hver gave teller", "Gavekort, ønsker og gaveideer,", "med påminnelser før de utløper."),
    }
