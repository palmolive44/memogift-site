"""
Textes du site en suédois, « du » comme le tutoiement de l'app (25/12/2026).
L'app n'existe pas encore en suédois : les noms des menus de l'app sont laissés en anglais.
À faire relire par un natif, surtout les pages légales.
"""


def texts(PUBLISHER: str, MAIL: str, EMAIL: str, HOST: str) -> dict:
    return {
        "lang_name": "Svenska",
        "tagline": "Varje present räknas",
        "updated": "28 december 2026",
        "terms_updated": "28 december 2026",
        "updated_label": "Senast uppdaterad:",
        "og_locale": "sv_SE",
        "nav": {"privacy": "Integritet", "terms": "Användarvillkor", "support": "Support",
                "legal": "Juridisk information", "delete": "Radera mitt konto"},
        "home": {
            "title": "MemoGift — Varje present räknas",
            "description": "MemoGift sparar dina presentkort, påminner dig innan de går ut och samlar din önskelista och dina presentidéer på ett ställe.",
            "intro": "Låt aldrig mer ett presentkort gå ut. MemoGift sparar dina presentkort, påminner dig före sista giltighetsdag och samlar din önskelista och dina presentidéer på ett ställe.",
            "soon": "Snart i App Store",
        },
        "privacy": {
            "title": "Integritetspolicy",
            "body": f"""
<p class="lead">MemoGift har skapats för att hålla dina presenter – och dina uppgifter – säkra. På den här sidan förklarar vi enkelt vilka uppgifter appen använder, varför, och vilka rättigheter du har.</p>

<h2>Vem ansvarar för dina uppgifter?</h2>
<p>Appen MemoGift ges ut av {PUBLISHER} som privatperson. Har du frågor om dina uppgifter: {MAIL}.</p>

<h2>Uppgifter som vi använder</h2>
<h3>Ditt konto</h3>
<ul>
  <li>Din e-postadress och ditt lösenord (lösenordet är krypterat: ingen kan läsa det, inte ens vi).</li>
  <li>Ditt förnamn och, om du anger det, ditt efternamn.</li>
  <li>Dina inställningar: appens språk, påminnelser på eller av.</li>
  <li>Om du loggar in med Apple eller Google: den e-postadress som de delar med oss (hos Apple kan det vara en vidarebefordringsadress om du väljer att dölja din e-post) och ditt namn om de delar det. Vi får aldrig ditt lösenord till Apple eller Google.</li>
</ul>
<h3>Det du sparar i appen</h3>
<ul>
  <li>Dina presenter: namn, kod eller referens, belopp och valuta, sista giltighetsdag, ”från”, tillfälle, webbplats, anteckningar.</li>
  <li>Din önskelista och dina presentidéer, inklusive förnamnen på de personer du vill ge något till.</li>
  <li>Foton och pdf-filer som du bifogar (högst 5 per post).</li>
</ul>
<p>Från och med version 1.2 av appen:</p>
<ul>
  <li>Dina nära och kära: förnamn eller namn, relation, viktiga datum (födelsedag, namnsdag, bröllop …) och de presentbudgetar du antecknar.</li>
  <li>Ditt land och din tidszon, för att räkna ut högtider och skicka påminnelser vid rätt tid.</li>
  <li>Din profilbild, om du lägger till en. Den är synlig för personerna som är kopplade till ditt konto.</li>
</ul>
<h3>Dina kontakter (valfritt, från och med version 1.2)</h3>
<p>Om du väljer att importera datum läser MemoGift namnen och datumen i kontakterna på din telefon. Bara de namn och datum som du markerar sparas i ditt konto. Telefonnummer, adresser och e-postadresser läses inte. Du kan när som helst återkalla behörigheten i telefonens inställningar.</p>
<h3>Det du delar</h3>
<p>Inget delas utan att du själv gör det. Ett presentkort eller en lista som du delar är synlig för de personer du väljer, med foton och pdf-filer. En lista som delas via länk är synlig för alla som har länken; du kan stänga av den. Om någon reserverar en present utan konto sparar vi det förnamn som anges, och en nyckel sparas i personens webbläsare så att reservationen kan ångras. Om du lägger till MemoGift i din kalender läser din kalendertjänst de datum du valt.</p>
<h3>Det vi inte använder</h3>
<ul>
  <li>Ingen reklam, ingen annonsspårning, ingen försäljning av uppgifter.</li>
  <li>Ingen plats. Dina kontakter läses bara om du begär importen.</li>
  <li>Kameran används bara för att fotografera ett presentkort eller skanna dess kod, när du själv väljer det. Skanningen sker i din telefon.</li>
</ul>

<h2>Varför vi använder uppgifterna</h2>
<ul>
  <li>För att appen ska fungera: skapa ditt konto, spara och visa dina presenter, önskningar och idéer på dina enheter.</li>
  <li>För att påminna dig om när dina presenter går ut, om du tillåter det.</li>
  <li>För att svara på dina supportfrågor.</li>
</ul>
<p>Behandlingen är nödvändig för att tillhandahålla den tjänst du bad om när du skapade ditt konto (fullgörande av avtal, artikel 6.1 b i GDPR).</p>

<h2>Var lagras dina uppgifter?</h2>
<p>Dina uppgifter och filer lagras hos <strong>Supabase</strong>, vår leverantör av databas och hosting, i ett datacenter i <strong>Europeiska unionen (Irland)</strong>. Supabase är bundet av ett personuppgiftsbiträdesavtal som följer GDPR. Varje användare kommer bara åt sina egna uppgifter och det som nära och kära delar med sig av: det säkerställs av databasen själv. Foton och pdf-filer ligger i ett privat lagringsutrymme som bara nås via tillfälliga länkar. Trafiken mellan appen och servrarna är krypterad (HTTPS).</p>
<p>Om uppgifter skulle behandlas utanför Europeiska unionen sker det bara med de skyddsåtgärder som GDPR kräver (till exempel Europeiska kommissionens standardavtalsklausuler).</p>
<p>Påminnelserna schemaläggs i din telefon eller skickas från vår server, som notis eller via e-post (presenter och viktiga datum). Notiser från vår server går via Expo och sedan via Apple eller Google, som får en teknisk identifierare för telefonen och meddelandets text. Ingen reklam- eller spårningsserver används.</p>
<h3>Våra andra leverantörer</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, Frankrike) skickar e-post som rör ditt konto (bekräftelse av registrering, glömt lösenord, ändrat lösenord) och, om du har slagit på dem, påminnelser via e-post innan presenter går ut. Brevo får bara din e-postadress, ditt förnamn och innehållet i dessa meddelanden (för en påminnelse: namn, saldo och sista giltighetsdag för presenterna det gäller).</li>
  <li><strong>Apple</strong> och <strong>Google</strong>, om du väljer att logga in med dem: inloggningen följer deras egna integritetsregler. Vi får bara den information som beskrivs ovan.</li>
  <li><strong>Expo</strong> (650 Industries, USA), verktyget som appen är byggd med, levererar appens uppdateringar. För det får det teknisk information (appversion, typ av telefon och system), utan koppling till innehållet i ditt konto.</li>
</ul>

<h2>Hur länge vi sparar dem</h2>
<p>Dina uppgifter sparas så länge ditt konto finns. När du raderar en present, en önskan, en idé eller en fil raderas den. När du raderar ditt konto (Profile → Delete my account) raderas alla dina uppgifter och filer permanent.</p>

<h2>Dina rättigheter</h2>
<p>Du kan när som helst få tillgång till dina uppgifter, rätta dem, radera dem, be att få dem i ett läsbart format (dataportabilitet) eller invända mot en behandling. Det mesta gör du direkt i appen. För resten, skriv till {MAIL}: vi svarar inom en månad.</p>
<p>Om du anser att dina rättigheter inte respekteras kan du klaga hos Integritetsskyddsmyndigheten, IMY (<a href="https://www.imy.se">www.imy.se</a>), eller hos dataskyddsmyndigheten i ditt land.</p>

<h2>Ändringar</h2>
<p>Om policyn ändras uppdateras datumet högst upp på sidan. Vid viktiga ändringar meddelar vi dig i appen.</p>
""",
        },
        "terms": {
            "title": "Användarvillkor",
            "body": f"""
<p class="lead">Genom att använda MemoGift godkänner du de här villkoren. Vi har gjort dem korta och tydliga.</p>

<h2>1. Tjänsten</h2>
<p>MemoGift är en app som hjälper dig att hålla koll på dina presentkort, när de går ut, din önskelista och dina presentidéer. Appen ges ut av {PUBLISHER}. Den är gratis, med ett frivilligt abonnemang: MemoGift Premium.</p>

<h2>2. MemoGift Premium (frivilligt abonnemang)</h2>
<p>I gratisversionen kan du spara ett begränsat antal presentkort, idéer, listor och nära och kära med datum; de aktuella gränserna visas i appen. MemoGift Premium tar bort gränserna och lägger till funktioner: bjuda in dina nära och kära att koppla sitt konto, välja när du får påminnelser via e-post, se dina datum i din kalender och hålla koll på dina presentbudgetar.</p>
<ul>
  <li><strong>Längd och pris</strong>: abonnemanget är månadsvis eller årsvis. Priset visas i appen före varje köp. Betalningen dras av Apple eller Google via ditt App Store- eller Google Play-konto när du bekräftar köpet.</li>
  <li><strong>Förnyelse</strong>: abonnemanget förnyas automatiskt med samma längd, om du inte säger upp det minst 24 timmar innan den pågående perioden slutar.</li>
  <li><strong>Uppsägning</strong>: du kan när som helst säga upp abonnemanget i abonnemangsinställningarna i App Store eller Google Play. Premium är aktivt till slutet av den period du redan har betalat för. Att radera appen eller ditt MemoGift-konto säger inte upp abonnemanget.</li>
  <li><strong>Återbetalning</strong>: begäran hanteras av Apple eller Google enligt deras regler. Dina lagstadgade rättigheter, inklusive en eventuell ångerrätt, påverkas inte.</li>
  <li><strong>När abonnemanget upphör</strong>: allt du har sparat är fortfarande tillgängligt. Premiumfunktionerna upphör och du kan inte längre lägga till något utöver gratisgränserna.</li>
  <li><strong>Prisändringar</strong>: Apple eller Google meddelar dig i förväg och ber om ditt samtycke när lagen eller deras regler kräver det.</li>
</ul>

<h2>3. Ditt konto</h2>
<ul>
  <li>Du skapar ett konto med en giltig e-postadress och ett lösenord som du håller hemligt.</li>
  <li>Du ansvarar för det som görs från ditt konto.</li>
  <li>Du kan när som helst radera ditt konto i appen (Profile → Delete my account).</li>
</ul>

<h2>4. Ditt innehåll</h2>
<p>Den information, de foton och de dokument du sparar tillhör dig. Du ger oss bara rätt att lagra och visa dem för dig, så att appen fungerar. Spara bara innehåll som du har rätt att använda, och inget olagligt. Om du delar en lista eller ett presentkort visar vi det också för de personer du har valt, eller för alla som har länken till en lista.</p>

<h2>5. Påminnelser</h2>
<p>MemoGift hjälper dig att komma ihåg, men kan inte garantera att varje påminnelse kommer fram (aviseringar avstängda, telefonen avstängd, systeminställningar …). Kontrollera alltid den sista giltighetsdag som utfärdaren av presentkortet anger: du ansvarar själv för att använda dina presenter i tid.</p>

<h2>6. Presentkort</h2>
<p>MemoGift utfärdar, säljer eller byter inga presentkort och är inte knutet till någon butik eller kedja. Belopp, koder och datum är de du själv anger. Har du frågor om ett presentkort (saldo, giltighet, användning) ska du vända dig till butiken som utfärdade det.</p>

<h2>7. Tillgänglighet</h2>
<p>Vi gör vårt bästa för att appen ska fungera utan avbrott och att dina uppgifter ska vara skyddade, men kan inte garantera det till 100 %. Appen kan utvecklas: nya funktioner kan läggas till och andra ändras.</p>

<h2>8. Ansvar</h2>
<p>I den mån lagen tillåter kan utgivaren inte hållas ansvarig för att ett presentkort förlorar sitt värde (till exempel ett utgånget presentkort) eller för indirekta skador kopplade till användningen av appen. Inget i dessa villkor begränsar de rättigheter du har enligt lag som konsument.</p>

<h2>9. Äganderätt</h2>
<p>Namnet MemoGift, logotypen och själva appen tillhör utgivaren. Kopiera eller återanvänd dem inte utan tillstånd.</p>

<h2>10. Ändringar</h2>
<p>Villkoren kan ändras. Datumet högst upp på sidan visar senaste uppdateringen; vid viktiga ändringar meddelar vi dig i appen.</p>

<h2>11. Tillämplig lag och kontakt</h2>
<p>Villkoren regleras av fransk lag, utan att du förlorar det skydd som tvingande regler i landet där du bor ger dig. Har du en fråga? Skriv till oss: {MAIL}.</p>
""",
        },
        "support": {
            "title": "Support",
            "body": f"""
<p class="lead">En fråga, ett problem, en idé för att göra MemoGift bättre? Skriv till oss – vi hjälper gärna till.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Support">Skriv till {EMAIL}</a></p>
<p>För att vi ska kunna svara snabbare: ange vilken telefonmodell du har och bifoga gärna en skärmbild.</p>

<h2>Vanliga frågor</h2>
<details><summary>Vilka språk finns appen på?</summary>
<p>Just nu finns appen på engelska, franska, tyska, spanska och italienska. Menynamnen på den här sidan står på engelska, så som de visas i appen.</p></details>
<details><summary>Hur lägger jag till en present?</summary>
<p>Tryck på knappen + längst ned till höger i ”My gifts”. Bara namnet är obligatoriskt; lägg till sista giltighetsdag för att få påminnelser. Du kan bifoga upp till 5 foton eller pdf-filer och skanna presentkortets kod med kameran.</p></details>
<details><summary>När får jag påminnelser?</summary>
<p>1 månad, 1 vecka och 1 dag före varje presents sista giltighetsdag. Kontrollera att aviseringar är tillåtna i appen (Profile → Notifications) och i telefonens inställningar.</p></details>
<details><summary>Jag har glömt mitt lösenord</summary>
<p>Tryck på ”Forgot password?” på inloggningsskärmen och ange din e-postadress: du får en länk för att välja ett nytt.</p></details>
<details><summary>Jag har inte fått bekräftelsemejlet</summary>
<p>Titta i skräpposten. Hittar du det inte, skriv till oss från den adress du använde för ditt konto.</p></details>
<details><summary>Hur raderar jag mitt konto och mina uppgifter?</summary>
<p>I appen: Profile → Delete my account. Efter två bekräftelser raderas ditt konto, dina presenter, önskningar, idéer, foton och pdf-filer permanent. Du kan också be oss om det via e-post.</p></details>
<details><summary>Är mina uppgifter säkra?</summary>
<p>Ja: varje användare ser bara sina egna uppgifter, filerna ligger i ett privat lagringsutrymme och allt krypteras under överföringen. Ingen reklam, ingen försäljning av uppgifter. Läs mer i vår <a href="../privacy/">integritetspolicy</a>.</p></details>
""",
        },
        "confirmed": {
            "title": "E-postadressen är bekräftad!",
            "text": "Tack! Ditt MemoGift-konto är nu aktivt. Gå tillbaka till appen och logga in med din e-postadress och ditt lösenord.",
        },
        "privacy_hosting": """
<h2>Hosting av webbplatsen memogift.com</h2>
<p>Webbplatsen hostas av IONOS (Frankrike / Europeiska unionen). Som alla hostingleverantörer registrerar IONOS automatiskt vissa tekniska uppgifter vid varje besök (IP-adress, datum och tid, begärd sida, webbläsare) i loggfiler, för att hålla tjänsten säker och i drift. Loggarna sparas under en begränsad tid av hostingleverantören och används inte av MemoGift för att spåra dig eller för reklam. Webbplatsen använder inga cookies, ingen besöksmätning och inga annonsspårare.</p>
""",
        "legal": {
            "title": "Juridisk information",
            "body": f"""
<h2>Utgivare</h2>
<p>Webbplatsen memogift.com och appen MemoGift ges ut av {PUBLISHER}, fysisk person, utan näringsverksamhet.<br>Kontakt: {MAIL}</p>
<p>I enlighet med artikel 6-III-2 i den franska lagen nr 2004-575 av den 21 juni 2004 (LCEN) har utgivarens personliga kontaktuppgifter lämnats till hostingleverantören och publiceras inte här.</p>
<h2>Ansvarig utgivare</h2>
<p>{PUBLISHER}</p>
<h2>Hosting av webbplatsen</h2>
<p>{HOST}</p>
<h2>Appens uppgifter</h2>
<p>Konton och appens uppgifter (presenter, listor, foton och pdf-filer) lagras hos Supabase. E-post skickas via Brevo. Detaljerna finns i <a href="../privacy/">integritetspolicyn</a>.</p>
<h2>Immateriella rättigheter</h2>
<p>Namnet MemoGift, logotypen och webbplatsens innehåll tillhör utgivaren. Typsnitten DM Sans, Fraunces och Lato används under licensen SIL Open Font License 1.1.</p>
""",
        },
        "delete": {
            "title": "Radera mitt konto",
            "body": f"""
<p class="lead">Du kan när som helst radera ditt MemoGift-konto och alla tillhörande uppgifter, med eller utan appen.</p>
<h2>I appen</h2>
<p>Öppna <strong>Profile → Delete my account</strong> och bekräfta två gånger. Raderingen sker direkt och är permanent.</p>
<h2>Utan appen</h2>
<p>Har du inte appen längre? Skriv till {MAIL} <strong>från e-postadressen för ditt MemoGift-konto</strong>, med ämnet ”Radera mitt konto”. Vi raderar kontot och bekräftar det inom högst en månad.</p>
<h2>Det här raderas</h2>
<p>Ditt konto (e-post, förnamn, efternamn, inställningar), dina presenter, din önskelista, dina idéer, bifogade foton och pdf-filer samt historiken över påminnelser via e-post. Inget sparas, utom det som lagen skulle kräva att vi sparar.</p>
""",
        },
        "not_found": ("Sidan hittades inte", "Den här sidan finns inte (eller finns inte längre)."),
        "store_alt": ("Hämta i App Store", "Ladda ned på Google Play"),
        "play_label": "Öppna",
        "follow_us": "Följ oss",
        "videos": {"title": "MemoGift på 30 sekunder", "bon-cadeau": "Det bortglömda presentkortet", "caisse": "Kön i kassan"},
        "og": ("Varje present räknas", "Presentkort, önskningar och presentidéer,", "med påminnelser innan de går ut."),
    }
