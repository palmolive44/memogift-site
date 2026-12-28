"""
Textes du site en finnois, tutoiement (sinä) comme dans l'app (25/12/2026).
L'app n'existe pas encore en finnois : les noms des menus de l'app sont laissés en anglais.
À faire relire par un natif, surtout les pages légales.
"""


def texts(PUBLISHER: str, MAIL: str, EMAIL: str, HOST: str) -> dict:
    return {
        "lang_name": "Suomi",
        "tagline": "Jokainen lahja on tärkeä",
        "updated": "28.12.2026",
        "terms_updated": "28.12.2026",
        "updated_label": "Päivitetty viimeksi:",
        "og_locale": "fi_FI",
        "nav": {"privacy": "Tietosuoja", "terms": "Käyttöehdot", "support": "Tuki",
                "legal": "Oikeudelliset tiedot", "delete": "Poista tilini"},
        "home": {
            "title": "MemoGift — Jokainen lahja on tärkeä",
            "description": "MemoGift säilyttää lahjakorttisi, muistuttaa ennen kuin ne vanhenevat ja pitää toivelistasi ja lahjaideasi samassa paikassa.",
            "intro": "Älä enää koskaan anna lahjakortin vanhentua. MemoGift säilyttää lahjakorttisi, muistuttaa ennen viimeistä voimassaolopäivää ja pitää toivelistasi ja lahjaideasi samassa paikassa.",
            "soon": "Tulossa pian App Storeen",
        },
        "privacy": {
            "title": "Tietosuojakäytäntö",
            "body": f"""
<p class="lead">MemoGift on tehty pitämään lahjasi – ja tietosi – turvassa. Tällä sivulla kerromme selkeästi, mitä tietoja sovellus käyttää, miksi ja mitkä ovat oikeutesi.</p>

<h2>Kuka vastaa tiedoistasi?</h2>
<p>MemoGift-sovelluksen julkaisee {PUBLISHER} yksityishenkilönä. Kaikissa tietojasi koskevissa kysymyksissä: {MAIL}.</p>

<h2>Käyttämämme tiedot</h2>
<h3>Tilisi</h3>
<ul>
  <li>Sähköpostiosoitteesi ja salasanasi (salasana on salattu: kukaan ei voi lukea sitä, emme mekään).</li>
  <li>Etunimesi ja, jos lisäät sen, sukunimesi.</li>
  <li>Asetuksesi: sovelluksen kieli, muistutukset päällä tai pois.</li>
  <li>Jos kirjaudut Applella tai Googlella: sähköpostiosoite, jonka ne jakavat meille (Applella se voi olla välitysosoite, jos valitset sähköpostisi piilottamisen), ja nimesi, jos ne jakavat sen. Emme koskaan saa Apple- tai Google-salasanaasi.</li>
</ul>
<h3>Mitä tallennat sovellukseen</h3>
<ul>
  <li>Lahjasi: nimi, koodi tai viite, summa ja valuutta, viimeinen voimassaolopäivä, ”antaja”, tilaisuus, verkkosivusto, muistiinpanot.</li>
  <li>Toivelistasi ja lahjaideasi, mukaan lukien niiden ihmisten etunimet, joille haluat antaa jotain.</li>
  <li>Liittämäsi kuvat ja PDF-tiedostot (enintään 5 kohdetta kohden).</li>
</ul>
<p>Sovelluksen versiosta 1.2 alkaen:</p>
<ul>
  <li>Läheisesi: etunimi tai nimi, suhde, tärkeät päivät (syntymäpäivä, nimipäivä, häät…) ja muistiin merkitsemäsi lahjabudjetit.</li>
  <li>Maasi ja aikavyöhykkeesi, jotta juhlapäivät lasketaan oikein ja muistutukset lähetetään oikeaan aikaan.</li>
  <li>Profiilikuvasi, jos lisäät sellaisen. Se näkyy tiliisi yhdistetyille läheisille.</li>
</ul>
<h3>Yhteystietosi (valinnainen, versiosta 1.2 alkaen)</h3>
<p>Jos päätät tuoda päivämääriä, MemoGift lukee puhelimestasi yhteystietojesi nimet ja päivämäärät. Vain valitsemasi nimet ja päivämäärät tallennetaan tilillesi. Puhelinnumeroita, osoitteita ja sähköpostiosoitteita ei lueta. Voit perua luvan milloin tahansa puhelimen asetuksissa.</p>
<h3>Mitä jaat</h3>
<p>Mitään ei jaeta ilman omaa toimintaasi. Jakamasi lahjakortti tai lista näkyy valitsemillesi läheisille kuvineen ja PDF-tiedostoineen. Linkillä jaettu lista näkyy kaikille, joilla on linkki; voit poistaa linkin käytöstä. Jos joku varaa lahjan ilman tiliä, tallennamme annetun etunimen, ja hänen selaimeensa jää avain, jolla varauksen voi perua. Jos lisäät MemoGiftin kalenteriisi, kalenteripalvelusi lukee valitsemasi päivät.</p>
<h3>Mitä emme käytä</h3>
<ul>
  <li>Ei mainoksia, ei mainosseurantaa, ei tietojen myyntiä.</li>
  <li>Ei sijaintia. Yhteystietosi luetaan vain, jos pyydät tuontia.</li>
  <li>Kameraa käytetään vain lahjakortin kuvaamiseen tai sen koodin skannaamiseen, kun itse niin päätät. Skannaus tapahtuu puhelimessasi.</li>
</ul>

<h2>Miksi käytämme näitä tietoja</h2>
<ul>
  <li>Jotta sovellus toimii: tilisi luominen sekä lahjojesi, toiveidesi ja ideoidesi tallentaminen ja näyttäminen laitteillasi.</li>
  <li>Jotta voimme muistuttaa sinua lahjojesi viimeisistä voimassaolopäivistä, jos sallit sen.</li>
  <li>Jotta voimme vastata tukipyyntöihisi.</li>
</ul>
<p>Käsittely on tarpeen, jotta voimme tarjota palvelun, jota pyysit luomalla tilin (sopimuksen täytäntöönpano, tietosuoja-asetuksen 6 artiklan 1 kohdan b alakohta).</p>

<h2>Missä tietojasi säilytetään?</h2>
<p>Tietojasi ja tiedostojasi säilyttää <strong>Supabase</strong>, tietokanta- ja palvelintarjoajamme, datakeskuksessa <strong>Euroopan unionissa (Irlannissa)</strong>. Supabasea sitoo tietosuoja-asetuksen mukainen tietojenkäsittelysopimus. Jokainen käyttäjä pääsee vain omiin tietoihinsa ja siihen, mitä läheiset jakavat hänelle: sen varmistaa tietokanta itse. Kuvat ja PDF-tiedostot ovat yksityisessä tallennustilassa, johon pääsee vain väliaikaisilla linkeillä. Sovelluksen ja palvelinten välinen liikenne on salattu (HTTPS).</p>
<p>Jos tietoja käsiteltäisiin Euroopan unionin ulkopuolella, se tapahtuisi vain tietosuoja-asetuksen edellyttämin suojatoimin (esimerkiksi Euroopan komission vakiosopimuslausekkein).</p>
<p>Muistutukset ajastetaan puhelimessasi tai lähetetään palvelimeltamme ilmoituksena tai sähköpostitse (lahjat ja tärkeät päivät). Palvelimemme lähettämät ilmoitukset kulkevat Expon ja sitten Applen tai Googlen kautta. Ne saavat puhelimen teknisen tunnisteen ja viestin tekstin. Mainos- tai seurantapalvelimia ei käytetä.</p>
<h3>Muut palveluntarjoajamme</h3>
<ul>
  <li><strong>Brevo</strong> (Sendinblue SAS, Ranska) lähettää tiliisi liittyvät sähköpostit (rekisteröinnin vahvistus, unohtunut salasana, vaihdettu salasana) ja, jos olet ottanut ne käyttöön, vanhenemismuistutukset sähköpostitse. Brevo saa vain sähköpostiosoitteesi, etunimesi ja näiden viestien sisällön (muistutuksessa: kyseisten lahjojen nimi, saldo ja viimeinen voimassaolopäivä).</li>
  <li><strong>Apple</strong> ja <strong>Google</strong>, jos valitset kirjautumisen niiden kautta: kirjautuminen noudattaa niiden omia tietosuojasääntöjä. Saamme vain edellä kuvatut tiedot.</li>
  <li><strong>Expo</strong> (650 Industries, Yhdysvallat), työkalu, jolla sovellus on rakennettu, toimittaa sovelluksen päivitykset. Sitä varten se saa teknisiä tietoja (sovelluksen versio, puhelimen ja järjestelmän tyyppi), jotka eivät liity tilisi sisältöön.</li>
</ul>

<h2>Kuinka kauan säilytämme tietoja</h2>
<p>Tietojasi säilytetään niin kauan kuin tilisi on olemassa. Kun poistat lahjan, toiveen, idean tai tiedoston, se poistetaan. Kun poistat tilisi (Profile → Delete my account), kaikki tietosi ja tiedostosi poistetaan pysyvästi.</p>

<h2>Oikeutesi</h2>
<p>Voit milloin tahansa tarkastella tietojasi, korjata ne, poistaa ne, pyytää ne luettavassa muodossa (siirrettävyys) tai vastustaa käsittelyä. Useimmat näistä voit tehdä suoraan sovelluksessa. Muussa tapauksessa kirjoita osoitteeseen {MAIL}: vastaamme kuukauden kuluessa.</p>
<p>Jos katsot, ettei oikeuksiasi kunnioiteta, voit tehdä valituksen tietosuojavaltuutetun toimistolle (<a href="https://tietosuoja.fi">tietosuoja.fi</a>) tai oman maasi tietosuojaviranomaiselle.</p>

<h2>Muutokset</h2>
<p>Jos tämä käytäntö muuttuu, sivun yläreunan päivämäärä päivitetään. Tärkeistä muutoksista kerromme sinulle sovelluksessa.</p>
""",
        },
        "terms": {
            "title": "Käyttöehdot",
            "body": f"""
<p class="lead">Käyttämällä MemoGiftiä hyväksyt nämä ehdot. Olemme pitäneet ne lyhyinä ja selkeinä.</p>

<h2>1. Palvelu</h2>
<p>MemoGift on sovellus, joka auttaa sinua pitämään kirjaa lahjakorteistasi, niiden viimeisistä voimassaolopäivistä, toivelistastasi ja lahjaideoistasi. Sovelluksen julkaisee {PUBLISHER}. Se on maksuton, ja siihen on saatavilla valinnainen tilaus: MemoGift Premium.</p>

<h2>2. MemoGift Premium (valinnainen tilaus)</h2>
<p>Maksuttomassa versiossa voit tallentaa rajallisen määrän lahjakortteja, ideoita, listoja ja läheisiä, joilla on päivämääriä; voimassa olevat rajat näkyvät sovelluksessa. MemoGift Premium poistaa nämä rajat ja lisää toimintoja: voit kutsua läheisesi yhdistämään tilinsä, valita, milloin saat muistutukset sähköpostitse, nähdä päivämääräsi kalenterissasi ja seurata lahjabudjettejasi.</p>
<ul>
  <li><strong>Kesto ja hinta</strong>: tilaus on kuukausittainen tai vuosittainen. Hinta näytetään sovelluksessa ennen jokaista ostoa. Apple tai Google veloittaa maksun App Store- tai Google Play -tililtäsi, kun vahvistat oston.</li>
  <li><strong>Uusiutuminen</strong>: tilaus uusiutuu automaattisesti samaksi ajaksi, ellet peruuta sitä vähintään 24 tuntia ennen kuluvan jakson päättymistä.</li>
  <li><strong>Peruuttaminen</strong>: voit peruuttaa tilauksen milloin tahansa App Storen tai Google Playn tilausasetuksissa. Premium on voimassa jo maksetun jakson loppuun. Sovelluksen tai MemoGift-tilisi poistaminen ei peruuta tilausta.</li>
  <li><strong>Hyvitykset</strong>: Apple tai Google käsittelee pyynnöt omien sääntöjensä mukaan. Tämä ei vaikuta lakisääteisiin oikeuksiisi, kuten mahdolliseen peruuttamisoikeuteen.</li>
  <li><strong>Kun tilaus päättyy</strong>: kaikki tallentamasi pysyy käytettävissä. Premium-toiminnot päättyvät, etkä voi enää lisätä mitään maksuttomien rajojen yli.</li>
  <li><strong>Hinnanmuutokset</strong>: Apple tai Google ilmoittaa sinulle etukäteen ja pyytää suostumuksesi, kun laki tai niiden säännöt sitä edellyttävät.</li>
</ul>

<h2>3. Tilisi</h2>
<ul>
  <li>Luot tilin voimassa olevalla sähköpostiosoitteella ja salasanalla, jonka pidät salassa.</li>
  <li>Vastaat siitä, mitä tililläsi tehdään.</li>
  <li>Voit poistaa tilisi milloin tahansa sovelluksessa (Profile → Delete my account).</li>
</ul>

<h2>4. Sisältösi</h2>
<p>Tallentamasi tiedot, kuvat ja asiakirjat kuuluvat sinulle. Annat meille vain luvan säilyttää ja näyttää ne sinulle, jotta sovellus toimii. Tallenna vain sisältöä, jota sinulla on oikeus käyttää, äläkä mitään laitonta. Jos jaat listan tai lahjakortin, näytämme sen myös valitsemillesi henkilöille tai kaikille, joilla on listan linkki.</p>

<h2>5. Muistutukset</h2>
<p>MemoGift auttaa sinua muistamaan, mutta ei voi taata, että jokainen muistutus tulee perille (ilmoitukset pois päältä, puhelin sammutettuna, järjestelmän asetukset …). Tarkista aina lahjakortin myöntäjän ilmoittama viimeinen voimassaolopäivä: olet itse vastuussa lahjojesi käyttämisestä ajoissa.</p>

<h2>6. Lahjakortit</h2>
<p>MemoGift ei myönnä, myy eikä vaihda lahjakortteja, eikä se ole sidoksissa mihinkään kauppaan tai ketjuun. Summat, koodit ja päivämäärät ovat ne, jotka itse syötät. Kaikissa lahjakorttia koskevissa kysymyksissä (saldo, voimassaolo, käyttö) ota yhteyttä kauppaan, joka sen myönsi.</p>

<h2>7. Saatavuus</h2>
<p>Teemme parhaamme, jotta sovellus toimii keskeytyksettä ja tietosi ovat suojassa, mutta emme voi taata sitä sataprosenttisesti. Sovellus voi kehittyä: uusia toimintoja voidaan lisätä ja muita muuttaa.</p>

<h2>8. Vastuu</h2>
<p>Lain sallimissa rajoissa julkaisija ei vastaa lahjakortin arvon menetyksestä (esimerkiksi vanhentuneesta lahjakortista) eikä sovelluksen käyttöön liittyvistä välillisistä vahingoista. Mikään näissä ehdoissa ei rajoita oikeuksia, jotka sinulla on lain mukaan kuluttajana.</p>

<h2>9. Omistus</h2>
<p>MemoGift-nimi, logo ja itse sovellus kuuluvat julkaisijalle. Älä kopioi tai käytä niitä uudelleen ilman lupaa.</p>

<h2>10. Muutokset</h2>
<p>Nämä ehdot voivat muuttua. Sivun yläreunan päivämäärä kertoo viimeisimmän päivityksen; tärkeistä muutoksista kerromme sinulle sovelluksessa.</p>

<h2>11. Sovellettava laki ja yhteystiedot</h2>
<p>Näihin ehtoihin sovelletaan Ranskan lakia, kuitenkin niin, ettet menetä asuinmaasi pakottavien säännösten antamaa suojaa. Kysyttävää? Kirjoita meille: {MAIL}.</p>
""",
        },
        "support": {
            "title": "Tuki",
            "body": f"""
<p class="lead">Kysymys, ongelma tai idea MemoGiftin parantamiseksi? Kirjoita meille – autamme mielellämme.</p>
<p><a class="button" href="mailto:{EMAIL}?subject=MemoGift%20-%20Support">Kirjoita osoitteeseen {EMAIL}</a></p>
<p>Jotta voimme vastata nopeammin, kerro puhelimesi malli ja liitä mukaan kuvakaappaus, jos mahdollista.</p>

<h2>Usein kysytyt kysymykset</h2>
<details><summary>Millä kielillä sovellus on saatavilla?</summary>
<p>Tällä hetkellä sovellus on saatavilla englanniksi, ranskaksi, saksaksi, espanjaksi ja italiaksi. Tämän sivun valikkojen nimet ovat englanniksi, kuten sovelluksessa.</p></details>
<details><summary>Miten lisään lahjan?</summary>
<p>Napauta ”My gifts” -näkymässä oikeassa alakulmassa olevaa +-painiketta. Vain nimi on pakollinen; lisää viimeinen voimassaolopäivä saadaksesi muistutuksia. Voit liittää enintään 5 kuvaa tai PDF-tiedostoa ja skannata lahjakortin koodin kameralla.</p></details>
<details><summary>Milloin saan muistutuksia?</summary>
<p>1 kuukausi, 1 viikko ja 1 päivä ennen kunkin lahjan viimeistä voimassaolopäivää. Tarkista, että ilmoitukset on sallittu sovelluksessa (Profile → Notifications) ja puhelimesi asetuksissa.</p></details>
<details><summary>Unohdin salasanani</summary>
<p>Napauta kirjautumisnäkymässä ”Forgot password?” ja anna sähköpostiosoitteesi: saat linkin uuden salasanan valitsemiseen.</p></details>
<details><summary>En saanut vahvistussähköpostia</summary>
<p>Katso roskapostikansiosta. Jos et löydä sitä, kirjoita meille osoitteesta, jota käytit tiliisi.</p></details>
<details><summary>Miten poistan tilini ja tietoni?</summary>
<p>Sovelluksessa: Profile → Delete my account. Kahden vahvistuksen jälkeen tilisi, lahjasi, toiveesi, ideasi, kuvasi ja PDF-tiedostosi poistetaan pysyvästi. Voit myös pyytää sitä meiltä sähköpostitse.</p></details>
<details><summary>Ovatko tietoni turvassa?</summary>
<p>Kyllä: jokainen käyttäjä näkee vain omat tietonsa, tiedostot ovat yksityisessä tallennustilassa ja kaikki salataan siirron aikana. Ei mainoksia, ei tietojen myyntiä. Lisätietoja <a href="../privacy/">tietosuojakäytännössämme</a>.</p></details>
""",
        },
        "confirmed": {
            "title": "Sähköpostiosoite vahvistettu!",
            "text": "Kiitos! MemoGift-tilisi on nyt käytössä. Palaa sovellukseen ja kirjaudu sisään sähköpostiosoitteellasi ja salasanallasi.",
        },
        "privacy_hosting": """
<h2>Sivuston memogift.com ylläpito</h2>
<p>Sivustoa ylläpitää IONOS (Ranska / Euroopan unioni). Kuten kaikki palveluntarjoajat, IONOS tallentaa jokaisella käynnillä automaattisesti joitakin teknisiä tietoja (IP-osoite, päivämäärä ja kellonaika, pyydetty sivu, selain) lokitiedostoihin palvelun turvallisuuden ja toimivuuden varmistamiseksi. Palveluntarjoaja säilyttää lokit rajoitetun ajan, eikä MemoGift käytä niitä seuraamiseesi tai mainontaan. Sivusto ei käytä evästeitä, kävijämittausta eikä mainosseurantaa.</p>
""",
        "legal": {
            "title": "Oikeudelliset tiedot",
            "body": f"""
<h2>Julkaisija</h2>
<p>Sivuston memogift.com ja MemoGift-sovelluksen julkaisee {PUBLISHER}, luonnollinen henkilö, ei ammattimaisesti.<br>Yhteystiedot: {MAIL}</p>
<p>Ranskan 21. kesäkuuta 2004 annetun lain nro 2004-575 (LCEN) 6-III-2 artiklan mukaisesti julkaisijan henkilökohtaiset yhteystiedot on annettu palveluntarjoajalle, eikä niitä julkaista tässä.</p>
<h2>Vastaava julkaisija</h2>
<p>{PUBLISHER}</p>
<h2>Sivuston ylläpito</h2>
<p>{HOST}</p>
<h2>Sovelluksen tiedot</h2>
<p>Tilit ja sovelluksen tiedot (lahjat, listat, kuvat ja PDF-tiedostot) säilytetään Supabasessa. Sähköpostit lähetetään Brevon kautta. Tarkemmat tiedot ovat <a href="../privacy/">tietosuojakäytännössä</a>.</p>
<h2>Immateriaalioikeudet</h2>
<p>MemoGift-nimi, logo ja sivuston sisältö kuuluvat julkaisijalle. Fontteja DM Sans, Fraunces ja Lato käytetään SIL Open Font License 1.1 -lisenssillä.</p>
""",
        },
        "delete": {
            "title": "Poista tilini",
            "body": f"""
<p class="lead">Voit poistaa MemoGift-tilisi ja kaikki siihen liittyvät tiedot milloin tahansa, sovelluksella tai ilman sitä.</p>
<h2>Sovelluksessa</h2>
<p>Avaa <strong>Profile → Delete my account</strong> ja vahvista kahdesti. Poisto on välitön ja pysyvä.</p>
<h2>Ilman sovellusta</h2>
<p>Eikö sinulla ole enää sovellusta? Kirjoita osoitteeseen {MAIL} <strong>MemoGift-tilisi sähköpostiosoitteesta</strong> aiheella ”Poista tilini”. Poistamme tilin ja vahvistamme sen sinulle viimeistään kuukauden kuluessa.</p>
<h2>Mitä poistetaan</h2>
<p>Tilisi (sähköposti, etunimi, sukunimi, asetukset), lahjasi, toivelistasi, ideasi, liitetyt kuvat ja PDF-tiedostot sekä sähköpostimuistutusten historia. Mitään ei säilytetä, paitsi sitä, mitä laki velvoittaisi meitä säilyttämään.</p>
""",
        },
        "not_found": ("Sivua ei löytynyt", "Tätä sivua ei ole (tai sitä ei enää ole)."),
        "store_alt": ("Lataa App Storesta", "Nyt saatavilla Google Playsta"),
        "play_label": "Avaa",
        "follow_us": "Seuraa meitä",
        "videos": {"title": "MemoGift 30 sekunnissa", "bon-cadeau": "Unohtunut lahjakortti", "caisse": "Jono kassalla"},
        "og": ("Jokainen lahja on tärkeä", "Lahjakortit, toiveet ja lahjaideat,", "muistutuksin ennen kuin ne vanhenevat."),
    }
