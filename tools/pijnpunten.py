"""Pagina's per zorg van ouders (pijnpunt), met een kort uitlegfilmpje.

Wordt aangeroepen vanuit bouw.py. Voor nu alleen in het Nederlands; Duits volgt.
Filmpjes staan in assets/film/ en worden zelf gehost: geen YouTube, geen cookies, geen volgers.
Bron van de filmpjes (animatie en script): project-bestanden, map website-filmpjes/bron.
"""
import json

# Overzichtspagina in het menu ("Voor ouders"), per taal. Alleen talen met pagina's krijgen het menu-item.
OVERZICHT = {"nl": dict(pad="voor-ouders/", menu="Voor ouders",
                        titel="Voor ouders: tips over schermtijd, spelletjes en emigreren met kinderen · Nestmundo",
                        label="Voor ouders",
                        h1="Antwoord op de zorgen die je als ouder hebt",
                        lead="Over schermtijd, reclame in spelletjes en straks ook over emigreren met kinderen. Eerlijk uitgelegd, met praktische tips die je vandaag al kunt gebruiken. Ook als je Nestmundo (nog) niet gebruikt.")}


def menu_link(lang, p, actief=False):
    """Menu-item naar de overzichtspagina; leeg voor talen zonder pagina's."""
    o = OVERZICHT.get(lang)
    if not o:
        return ""
    return f'<a href="{p}{o["pad"]}"{" aria-current=page" if actief else ""}>{o["menu"]}</a>'


# Pad per pagina (vanaf de root) en de inhoud. Nieuwe zorgen: hier toevoegen.
PAGINAS = {}

PAGINAS["spelletjes-zonder-reclame/"] = dict(
    lang="nl",
    titel="Spelletjes zonder reclame voor kinderen · Nestmundo",
    omschrijving="Waarom zitten er zoveel reclames en aankopen in kinderspelletjes, en hoe kies je spelletjes zonder? Met tips voor ouders en een kort uitlegfilmpje.",
    label="Spelletjes zonder reclame",
    kaart="Waarom zitten er zoveel reclames en aankopen in kinderspelletjes? Hoe herken je ze, en wat kun je vandaag al doen.",
    h1="Spelletjes zonder reclame voor kinderen. Echt waar.",
    lead="Na dertig seconden spelen komt er een reclame van dertig seconden. En daarna: koop 500 diamanten. Herkenbaar? Zo zit het, en zo kan het anders.",
    film=dict(bestand="spelletjes-zonder-reclame-nl", duur="PT34S", datum="2026-12-10",
              naam="Spelletjes zonder reclame: zo werkt het in Nestmundo",
              uitleg="Kort filmpje met Mila en Nesto over reclame en aankopen in kinderspelletjes."),
    blokken=[
        dict(h="Waarom zitten er zoveel reclames in kinderspelletjes?", p=[
            "Veel spelletjes zijn gratis te downloaden. De makers verdienen hun geld dan op een andere manier: met reclames tussen het spelen door, en met aankopen in het spel, zoals diamanten, munten of extra levens.",
            "Hoe langer je kind speelt en hoe vaker het op een knop tikt, hoe meer zo'n spelletje oplevert. Daarom duren reclames vaak precies zo lang dat je kind wacht, en staat de koopknop precies waar je kind net tikte.",
        ]),
        dict(h="Zo herken je een spelletje vol reclame", lijst=[
            "In de Google Play Store staat bij zo'n app \"Bevat advertenties\" of \"Aankopen in app\". In de App Store van Apple staat \"In-app aankopen\".",
            "Het spelletje is gratis, maar je kind moet steeds wachten, of het raakt \"energie\" of levens kwijt die het kan bijkopen.",
            "Er zijn munten, diamanten of kisten die je met echt geld kunt kopen.",
            "Na een paar minuten spelen komt er een filmpje dat je kind niet kan wegklikken.",
        ]),
        dict(h="Wat je vandaag al kunt doen", lijst=[
            "Zet aankopen op slot: in Google Play en de App Store kun je instellen dat elke aankoop jouw wachtwoord vraagt.",
            "Veel reclames hebben internet nodig. In de vliegtuigmodus verdwijnen ze bij een deel van de spelletjes, maar niet bij allemaal.",
            "Kies liever één betaalde app zonder aankopen dan tien gratis apps vol reclame.",
            "Speel een nieuw spelletje eerst zelf vijf minuten. Dan zie je meteen wat je kind te zien krijgt.",
        ]),
    ],
    wij=dict(h="Zo werkt het in Nestmundo", lijst=[
        "Ruim 60 spelletjes: memory, tekenen, sorteren, rekenen en het 3D-racespel Turbosprint.",
        "Geen reclames, geen knoppen om iets te kopen en geen spelletjes die stoppen tot je betaalt.",
        "Alles werkt offline: in de auto, in het vliegtuig en zonder wifi.",
        "Je betaalt één abonnement per gezin. Daar verdienen we ons geld mee, niet aan je kind.",
    ], eerlijk="Eerlijk is eerlijk: filmpjes van YouTube spelen af in de speler van YouTube. Nestmundo toont zelf nooit reclame, maar YouTube kan dat in zijn speler wel doen."),
    vragen=[
        ("Bestaan er gratis spelletjes zonder reclame?",
         "Ja, maar ze zijn zeldzaam. Kijk in de app-winkel of er \"Bevat advertenties\" of \"Aankopen in app\" bij staat. Staat er geen van beide, dan is de kans groot dat het spelletje rustig is. Speel het toch eerst even zelf."),
        ("Werken de spelletjes van Nestmundo zonder internet?",
         "Ja. Alle spelletjes werken offline, dus ook in de auto, in het vliegtuig en op plekken zonder wifi."),
        ("Kan mijn kind in Nestmundo per ongeluk iets kopen?",
         "Nee. Er zit niets te koop in de spelletjes. Het abonnement regel jij als ouder, buiten het kinderscherm."),
    ],
    verder=[("schermtijd/", "Schermtijd voor kinderen: hoeveel is genoeg?")],
)

PAGINAS["schermtijd/"] = dict(
    lang="nl",
    titel="Schermtijd voor kinderen: hoeveel is genoeg? · Nestmundo",
    omschrijving="Hoeveel schermtijd is goed voor je kind? Het advies per leeftijd, wat er belangrijker is dan het aantal minuten, en praktische tips om grip te houden.",
    label="Schermtijd",
    kaart="Het advies per leeftijd, wat belangrijker is dan het aantal minuten, en tips om grip te houden zonder ruzie.",
    h1="Schermtijd voor kinderen: hoeveel is genoeg?",
    lead="Hij begon bij een filmpje over treinen. Twintig minuten later keek hij iets wat je echt niet wilde. Het gaat niet alleen om hoe lang je kind kijkt, maar ook om wat.",
    film=dict(bestand="schermtijd-nl", duur="PT35S", datum="2026-12-10",
              naam="Schermtijd: jij bepaalt wat je kind ziet, en hoe lang",
              uitleg="Kort filmpje met Teo en Nesto over filmpjes die vanzelf doorgaan, en hoe je daar grip op houdt."),
    blokken=[
        dict(h="Het advies per leeftijd", p=[
            "In Nederland geldt de Richtlijn gezond schermgebruik. Het Nederlands Jeugdinstituut (NJi) zet die op een rij. Het advies is ongeveer zo, zonder de tijd op school:",
        ], tabel=[
            ("Tot 2 jaar", "Liever geen schermen"),
            ("2 tot 4 jaar", "Hooguit een half uur per dag"),
            ("4 tot 8 jaar", "Hooguit een uur per dag"),
            ("8 tot 10 jaar", "Hooguit anderhalf uur per dag"),
            ("10 tot 12 jaar", "Hooguit twee uur per dag"),
        ], na=[
            "Kijk voor het actuele advies altijd even op de website van het NJi. Richtlijnen worden af en toe aangepast.",
        ], bron=("https://www.nji.nl/kennis/mediaopvoeding/wat-is-goede-schermtijd-mijn-kind", "NJi: Wat is een goede schermtijd voor mijn kind?")),
        dict(h="Belangrijker dan het aantal minuten", p=[
            "Twintig minuten een rustig spelletje of een filmpje dat jij hebt uitgekozen, is iets heel anders dan twintig minuten eindeloos doorklikken. Let daarom ook op:",
        ], lijst=[
            "Wat kijkt of speelt je kind? Past het bij de leeftijd?",
            "Wie bepaalt wat er daarna komt: jij, of een algoritme?",
            "Doen jullie het soms samen? Even meekijken zegt veel.",
            "Is er genoeg tijd over voor buiten spelen, slapen en vrienden?",
        ]),
        dict(h="Tips om grip te houden", lijst=[
            "Maak vooraf afspraken: hoe lang, en wanneer. Een klok of zandloper helpt jonge kinderen.",
            "Kies zelf de kanalen en spelletjes, in plaats van een zoekbalk.",
            "Geen schermen in het uur voor het slapengaan.",
            "Laat schermtijd iets zijn dat je kind kan verdienen, bijvoorbeeld met leren of een klusje.",
            "Kondig het einde aan: \"Nog vijf minuten, dan stoppen we.\"",
        ]),
    ],
    wij=dict(h="Zo helpt Nestmundo", lijst=[
        "Jij kiest per kind de YouTube-kanalen en de spelletjes. Geen zoekbalk en geen eindeloze aanbevelingen.",
        "Een speeltijdklok per kind, per onderdeel. Jij stelt zelf in hoeveel speeltijd er per dag is, bijvoorbeeld voor filmpjes of spelletjes.",
        "Leren levert speeltijd op: een vol stickerboek geeft extra minuten.",
        "Zet de tablet vast als je wilt: alleen Nestmundo, of Nestmundo met een paar andere apps die jij kiest. Dat regel je in de instellingen van de tablet zelf, en wij leggen uit hoe. Hoeft niet: zonder vastzetten werkt alles ook.",
    ], eerlijk="Nestmundo regelt de tijd binnen de app. Wil je ook andere apps op het toestel beperken, dan kun je Nestmundo combineren met de instellingen van Android of Apple."),
    vragen=[
        ("Telt de tijd op school mee?",
         "Nee. Het advies gaat over de vrije tijd thuis. Wat je kind op school op een scherm doet, telt daar niet bij."),
        ("Is leren op een tablet ook schermtijd?",
         "Ja, maar het is wel een ander soort schermtijd dan eindeloos filmpjes kijken. In Nestmundo stel je per onderdeel een eigen tijd in, dus leren kan meer ruimte krijgen dan filmpjes."),
        ("Hoe voorkom ik ruzie als de tijd om is?",
         "Spreek de tijd vooraf af en kondig het einde aan. Een klok die je kind zelf ziet aflopen helpt: dan is het niet jij die \"nee\" zegt, maar de klok."),
    ],
    verder=[("spelletjes-zonder-reclame/", "Spelletjes zonder reclame voor kinderen")],
)


PAGINAS["veilig-en-prive/"] = dict(
    lang="nl",
    titel="Veilige apps voor kinderen: privacy en geen datalekken · Nestmundo",
    omschrijving="Veel gratis kinderapps verdienen aan de gegevens van je kind. Zo herken je een veilige app, en zo beschermt Nestmundo de privacy van je gezin.",
    label="Veilig en privé",
    kaart="Wat apps met de gegevens van je kind doen, waar je op let, en wat Nestmundo bewaart (en wat niet).",
    h1="Veilig en privé: de gegevens van je kind zijn niet te koop",
    lead="Wat je kind kijkt, waar het is en met wie het praat: voor veel gratis apps is dat geld waard. Zo zit het, en zo doen wij het anders.",
    film=dict(bestand="veilig-en-prive-nl", duur="PT35S", datum="2026-12-10",
              naam="Veilig en privé: zo beschermt Nestmundo je gezin",
              uitleg="Kort filmpje met Mila en Nesto over gegevens, datalekken en privacy."),
    blokken=[
        dict(h="Waarom zijn gegevens van kinderen zo waardevol?", p=[
            "Een gratis app moet ergens zijn geld verdienen. Vaak is dat met reclame, en reclame werkt beter als de app weet wie er kijkt. Daarom verzamelen veel apps wat je kind doet: welke filmpjes, hoe lang, waar, en soms met wie.",
            "Hoe meer gegevens een bedrijf bewaart, hoe meer er mis kan gaan. Bij een datalek kunnen namen, foto's of berichten op straat komen te liggen. Gegevens die niet bewaard worden, kunnen ook niet lekken.",
        ]),
        dict(h="Zo herken je een veilige app voor je kind", lijst=[
            "De app vraagt niet om het e-mailadres, telefoonnummer of adres van je kind.",
            "Er is geen reclame. Dan hoeft de app je kind ook niet te volgen.",
            "Je kind kan niet chatten met onbekenden.",
            "Er staat duidelijk wat de app bewaart, waarom en hoe lang.",
            "Je kunt alles zelf verwijderen, en dan is het ook echt weg.",
            "De gegevens staan in de Europese Unie, waar de strenge Europese privacyregels (AVG) gelden.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Je kind heeft geen e-mailadres of telefoonnummer. Een voornaam of bijnaam is genoeg.",
        "We vragen geen adres en houden de locatie van je kind niet bij.",
        "Alles staat op servers in de Europese Unie.",
        "We verkopen geen gegevens en tonen geen reclame. We verdienen aan het abonnement, niet aan je kind.",
        "Kinderen chatten nooit met mensen die jij niet hebt goedgekeurd. Videobellen wordt nooit opgenomen.",
        "Verwijder je je account, dan is alles van je gezin direct weg. Uit de back-ups binnen 30 dagen. Wat je met andere gezinnen deelde, blijft zonder naam staan, tenzij je ook dat wist.",
    ], eerlijk="Precies wat we bewaren, waarom en hoe lang, staat op onze privacypagina."),
    vragen=[
        ("Ziet Nestmundo wat mijn kind doet?",
         "Alleen wat nodig is om de app te laten werken: het niveau, de stickers en hoeveel speeltijd er nog is. Dat ziet alleen jullie gezin."),
        ("Kan een vreemde contact zoeken met mijn kind?",
         "Nee. Kinderen kunnen alleen contact hebben met mensen die jij hebt goedgekeurd, zoals familie en vrienden. Lessen met een taalcoach gaan alleen via de app, en jij kijkt mee."),
        ("Wat gebeurt er als ik stop?",
         "Verwijder je je account, dan halen we alles van je gezin direct weg: profielen, voortgang, tekeningen, opnames en prikbordberichten. Wat je met andere gezinnen deelde, zoals foto's bij uitjes en antwoorden in de community, blijft staan zonder naam, tenzij je kiest om ook dat te wissen. Alleen facturen bewaren we langer, omdat de wet dat vraagt."),
    ],
    verder=[("privacy/", "Wat we precies bewaren, en hoe lang"), ("schermtijd/", "Schermtijd voor kinderen: hoeveel is genoeg?")],
)

PAGINAS["nederlands-blijven-spreken/"] = dict(
    lang="nl",
    titel="Nederlands blijven spreken in het buitenland: tips voor ouders · Nestmundo",
    omschrijving="Je kind leert Spaans op school, maar het Nederlands wordt lastiger. Tips om de eigen taal levend te houden, en hoe een taalcoach daarbij helpt.",
    label="Nederlands blijven spreken",
    kaart="Op school Spaans, thuis steeds vaker ook. Zo houd je het Nederlands van je kind op peil, met tips en een echte taalcoach.",
    h1="Nederlands blijven spreken, ook als je kind de hele dag Spaans hoort",
    lead="De eerste maanden draait alles om de nieuwe taal. Maar na een jaar merkt oma het: Nederlandse woordjes worden lastiger. Dat is normaal, en je kunt er veel aan doen.",
    film=dict(bestand="nederlands-blijven-spreken-nl", duur="PT36S", datum="2026-12-10",
              naam="Nederlands blijven spreken, met een taalcoach erbij",
              uitleg="Kort filmpje met Mila, oma Rosa en Nesto over de eigen taal en de taalcoach."),
    blokken=[
        dict(h="Waarom het Nederlands vaak wegzakt", p=[
            "Kinderen leren een nieuwe taal snel als ze er de hele dag in zitten. Op school, op het plein en bij vriendjes gaat alles in het Spaans. Het Nederlands hoort je kind dan alleen nog thuis, en ook daar sluipt het Spaans erin.",
            "Spreken gaat vaak nog wel, maar lezen en schrijven blijven achter. Dat merk je pas als je kind een Nederlands boek wil lezen, of als jullie ooit teruggaan naar een Nederlandse school.",
        ]),
        dict(h="Tips om de eigen taal levend te houden", lijst=[
            "Spreek thuis Nederlands, ook als je kind in het Spaans antwoordt. Herhaal het antwoord gewoon in het Nederlands.",
            "Lees elke dag voor in het Nederlands, of laat opa en oma voorlezen.",
            "Bel vaak met familie in Nederland. Samen een spelletje doen werkt beter dan alleen praten.",
            "Oefen ook lezen en schrijven, niet alleen spreken.",
            "Kijk of er in de buurt Nederlands onderwijs is voor kinderen in het buitenland, zoals een NTC-school.",
        ]),
        dict(h="Hoe een les met de taalcoach werkt", lijst=[
            "Je kind ziet de coach op de tablet, gewoon in de app.",
            "Jij kijkt mee op je telefoon, waar je ook bent. Je microfoon en camera staan dan uit, dus je stoort niet.",
            "Je kind kan de les pas in als jij meekijkt of bevestigt dat je in de buurt bent.",
            "Na de les krijg je een kort verslag van de coach, met huiswerk dat je kind in de app kan oefenen.",
        ]),
    ],
    wij=dict(h="Zo helpt Nestmundo", lijst=[
        "Nederlands oefenen op het niveau van de Nederlandse groepen, met uitleg die wordt voorgelezen.",
        "Lessen met een echte taalcoach, voor je kind of voor jezelf. Begin met een gratis kennismaking van 15 minuten.",
        "Alle coaches zijn door ons gescreend, met een bewijs van goed gedrag.",
        "De coach ziet alleen de voornaam en de leeftijdsgroep van je kind.",
        "Opa en oma lezen voor in hun eigen stem, ook van 2.000 kilometer ver.",
    ], eerlijk="De taalcoaches zijn een extra, apart te boeken. Het oefenen in de app zit gewoon in het abonnement."),
    vragen=[
        ("Vanaf welke leeftijd kan mijn kind les krijgen?",
         "Dat bespreek je in de gratis kennismaking. De coach past de les aan op de leeftijd van je kind, en de coach ziet alleen de voornaam en de leeftijdsgroep."),
        ("Moet ik bij de les zijn?",
         "Je hoeft niet naast je kind te zitten. Wel moet je meekijken op je telefoon of bevestigen dat je in de buurt bent, anders kan je kind de les niet in."),
        ("Wat kost een les?",
         "Dat verschilt per coach; je ziet de prijs voordat je boekt. De eerste kennismaking van 15 minuten is gratis."),
    ],
    verder=[("online-bijles-meekijken/", "Online bijles: zie zelf wat er in de les gebeurt"), ("veilig-en-prive/", "Veilig en privé: de gegevens van je kind zijn niet te koop")],
)


PAGINAS["online-bijles-meekijken/"] = dict(
    lang="nl",
    titel="Online bijles voor je kind: zie wat er in de les gebeurt · Nestmundo",
    omschrijving="Je kind krijgt online bijles, maar wat gebeurt er eigenlijk? In Nestmundo kijk je mee op je telefoon als je wilt, en lees je na elke les het verslag.",
    label="Meekijken bij de les",
    kaart="Je kind krijgt les, maar je hoort alleen een kort verslagje. Zo kijk je mee als je wilt, ook vanaf je werk.",
    h1="Online bijles voor je kind: zie zelf wat er in de les gebeurt",
    lead="Je betaalt voor de les, je kind zit achter de tablet, en na afloop hoor je: het ging goed. Maar wat deden ze eigenlijk? In Nestmundo kun je gewoon meekijken. Het hoeft niet, het kan.",
    film=dict(bestand="online-bijles-meekijken-nl", duur="PT35S", datum="2026-12-10",
              naam="Meekijken bij de les van je kind",
              uitleg="Kort filmpje met Mila, coach Lucía en Nesto over meekijken bij een online les."),
    blokken=[
        dict(h="Waarom ouders vaak niet weten wat er in de les gebeurt", p=[
            "Bij de meeste online bijles zit je kind alleen met de leraar in een videogesprek. Jij bent aan het werk, kookt of zit met een ander kind. Achteraf krijg je een paar zinnen, of helemaal niets.",
            "Dan weet je niet wat je kind al kan, waar het moeite mee heeft en wat je thuis kunt oefenen. En je weet ook niet wie er precies met je kind praat.",
        ]),
        dict(h="Wat je ziet als je meekijkt", lijst=[
            "Wat de coach uitlegt, bijvoorbeeld de kleuren, tellen tot tien of de woordjes voor dieren.",
            "Hoe je kind meedoet: durft het te praten, gaat het snel of heeft het even tijd nodig?",
            "Welke spelletjes, plaatjes en liedjes de coach gebruikt, zodat je die thuis kunt herhalen.",
        ]),
        dict(h="Zo werkt meekijken in Nestmundo", lijst=[
            "Je kijkt mee op je telefoon, waar je ook bent. Ook vanaf je werk.",
            "Je microfoon en camera staan uit. De coach en je kind merken er niets van, dus je stoort niet.",
            "Geen tijd om te kijken? Dan tik je op \u201cIk ben in de buurt\u201d. Een van de twee is nodig voordat je kind de les in kan.",
            "Na de les lees je het verslag van de coach: wat je kind nu kan, en wat je thuis kunt oefenen.",
            "Het huiswerk staat klaar in de app, zodat je kind zelf verder oefent.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Meekijken kan bij elke les, en het hoeft niet.",
        "Lessen gaan alleen via de app, nooit via een ander programma of telefoonnummer.",
        "Alle coaches zijn door ons gescreend, met een bewijs van goed gedrag.",
        "De coach ziet alleen de voornaam en de leeftijdsgroep van je kind.",
        "Zie je iets wat niet klopt? Met \u201cMelden\u201d laat je het ons direct weten.",
    ], eerlijk="Lessen worden niet opgenomen. Meekijken kan dus alleen live, tijdens de les."),
    vragen=[
        ("Moet ik elke les meekijken?",
         "Nee. Meekijken is een mogelijkheid. Kijk je niet mee, dan tik je dat je in de buurt bent. Na de les lees je altijd het verslag."),
        ("Ziet de coach dat ik meekijk?",
         "Niemand hoort of ziet je: je microfoon en camera staan uit. Zo stoor je de les niet."),
        ("Kan ik de les later terugkijken?",
         "Nee. Lessen worden niet opgenomen, voor de privacy van je kind en de coach. Je leest wel het verslag en ziet het huiswerk in de app."),
    ],
    verder=[("nederlands-blijven-spreken/", "Nederlands blijven spreken, ook als je kind de hele dag Spaans hoort"), ("veilig-en-prive/", "Veilig en privé: de gegevens van je kind zijn niet te koop")],
)


PAGINAS["samen-spelen-met-vriendjes/"] = dict(
    lang="nl",
    titel="Online spelen met vrienden, veilig voor kinderen · Nestmundo",
    omschrijving="Online spelen met vrienden, ook na de verhuizing: tegen elkaar met vriendjes in Nederland, alleen met vriendjes die beide ouders goedkeuren, zonder chat en zonder echte namen.",
    label="Online spelen met vrienden",
    kaart="Verhuisd, maar het beste vriendje woont nog in Nederland. Zo spelen ze veilig online tegen elkaar, met klassement.",
    h1="Online spelen met vrienden, ook als je ver weg woont",
    lead="Na een verhuizing mist je kind vaak het meest de vriendjes van vroeger. In Nestmundo spelen ze gewoon online tegen elkaar. Veilig: alleen met vriendjes die jij kent, zonder chat en zonder echte namen.",
    film=dict(bestand="samen-spelen-met-vriendjes-nl", duur="PT31S", datum="2026-12-10",
              naam="Online spelen met vrienden, ook van ver weg",
              uitleg="Kort filmpje met Mila, Teo en Nesto over online spelen tegen vriendjes."),
    blokken=[
        dict(h="Waarom online spelen met vriendjes vaak niet veilig voelt", p=[
            "In veel online spellen speelt je kind met onbekenden. Er is een chat, iedereen kan een bericht sturen, en je weet niet wie er aan de andere kant zit.",
            "Daarom zeggen veel ouders liever nee. Maar dan mist je kind juist het contact met de vriendjes die het na de verhuizing zo mist.",
        ]),
        dict(h="Welke spellen kunnen ze samen spelen?", lijst=[
            "Vier in het Nest: om de beurt een eitje in het rek, wie heeft er vier op een rij? Voor kleuters is er een klein rek met drie op een rij.",
            "Zeezoeker: ons eigen zeeslagspel. Zoek de bootjes in de zee van de ander. Raak? Dan mag je nog een keer.",
            "Hokjespik: om de beurt een streepje trekken. Maak je een hokje dicht, dan is het van jou.",
            "Drie op een Tak: drie op een rij, voor de jongste kinderen.",
            "Er komen steeds meer spellen bij. Tegen de computer spelen kan altijd, ook zonder internet.",
        ]),
        dict(h="Zo komt een vriendje erbij", lijst=[
            "Jij geeft de code van je kind aan de ouder van het vriendje, of andersom.",
            "De andere ouder vult de code in, en jij keurt het verzoek goed op je telefoon.",
            "Pas als beide ouders ja zeggen, kunnen de kinderen elkaar uitnodigen.",
            "Broertjes en zusjes kunnen altijd al samen spelen.",
        ]),
    ],
    wij=dict(h="Zo houden we het veilig", lijst=[
        "Alleen vriendjes die beide ouders hebben goedgekeurd.",
        "Andere kinderen zien nooit een echte naam of foto, alleen een speelnaam van vaste woorden, zoals \u201cDappere Vos 17\u201d.",
        "Geen chat. Kinderen kunnen elkaar alleen uitnodigen, zetten doen en na afloop een vast plaatje sturen, zoals een duimpje.",
        "Een klassement met vriendjes. Het klassement van het land staat standaard uit; zet je het aan, dan staan alleen speelnaam en punten erin.",
        "Online spelen telt mee als speeltijd voor spelletjes.",
        "Haal je een vriendje weg of zet je samen spelen uit, dan stoppen lopende spellen meteen.",
    ], eerlijk="Het vriendje heeft zelf ook Nestmundo nodig, want ook die ouder moet het goedkeuren."),
    vragen=[
        ("Kan mijn kind met onbekenden spelen?",
         "Nee. Alleen met broertjes en zusjes en met vriendjes die beide ouders hebben goedgekeurd. In het klassement van het land staan alleen speelnamen en punten, en dat staat standaard uit."),
        ("Kunnen de kinderen berichtjes sturen?",
         "Nee, er is geen chat. Ze kunnen elkaar alleen uitnodigen voor een spel en zetten doen. Na afloop kunnen ze de ander één van zes vaste plaatjes sturen: 👍 🎉 👏 😄 🤝 😮."),
        ("Hoe werken de punten?",
         "Winnen levert 3 punten op, gelijkspel 2 en meedoen 1. Na 10 spellen per dag tegen hetzelfde vriendje tellen de punten niet meer, zodat niemand eindeloos doorspeelt voor punten."),
    ],
    verder=[("spelletjes-zonder-reclame/", "Spelletjes zonder reclame. Echt waar."), ("veilig-en-prive/", "Veilig en privé: de gegevens van je kind zijn niet te koop")],
)


PAGINAS["ouderlijk-toezicht-tablet/"] = dict(
    lang="nl",
    titel="Ouderlijk toezicht op de tablet: zo stel je hem in voor je kind · Nestmundo",
    omschrijving="Staan er steeds nieuwe apps op de tablet van je kind? Zo stel je ouderlijk toezicht in op iPad en Android, en geef je je kind één app voor alles.",
    label="Ouderlijk toezicht op de tablet",
    kaart="Steeds nieuwe apps op de tablet, en geen idee wat je kind ziet? Stap voor stap de tablet instellen, voor iPad en Android.",
    h1="Ouderlijk toezicht op de tablet: één app, en jij houdt het overzicht",
    lead="Je geeft je kind de tablet, en een week later staan er apps op die je niet kent. Met reclame, met chats, met filmpjes die je nooit hebt gezien. Zo krijg je weer zicht op wat je kind doet.",
    film=dict(bestand="ouderlijk-toezicht-tablet-nl", duur="PT36S", datum="2026-12-10",
              naam="Eén app voor alles, en jij houdt het overzicht",
              uitleg="Kort filmpje met Teo en Nesto over een tablet vol apps, en hoe je hem vastzet op Nestmundo."),
    blokken=[
        dict(h="Waarom ouders het overzicht kwijtraken", p=[
            "Elke app heeft eigen regels, eigen instellingen en vaak eigen reclame. Kinderen leren snel hoe ze zelf iets downloaden, en een gratis spelletje is zo geïnstalleerd.",
            "Daardoor weet je niet meer wat je kind ziet, met wie het praat en hoe lang het speelt. En elke app apart instellen kost veel tijd.",
        ]),
        dict(h="Stap 1: zorg dat je kind niet zelf apps kan downloaden", lijst=[
            "iPad: ga naar Instellingen, Schermtijd, Beperkingen voor inhoud en privacy. Zet de beperkingen aan, kies Aankopen in iTunes en App Store en zet Apps installeren op Sta niet toe.",
            "iPad: stel bij Schermtijd een eigen code in, zodat je kind de instellingen niet kan veranderen.",
            "Android: gebruik Google Family Link. Dan krijg je een melding op je telefoon als je kind een app wil downloaden, en keur jij die goed of niet.",
        ], na=["De namen in de menu's kunnen per toestel en versie iets verschillen. Zoek in de Instellingen op \u201cSchermtijd\u201d of \u201cFamily Link\u201d als je het niet direct ziet."]),
        dict(h="Stap 2 (als je wilt): zet de tablet vast", lijst=[
            "Vastzetten is een keuze, geen moet. Je kiest zelf: helemaal vast op Nestmundo, of Nestmundo met een paar andere apps die jij goedkeurt.",
            "iPad: ga naar Instellingen, Toegankelijkheid, Begeleide toegang en zet het aan. Stel een code in. Open Nestmundo en druk drie keer op de bovenste knop (of de thuisknop). Je kind blijft nu in Nestmundo. Eruit kan alleen met jouw code.",
            "Android: zoek in Instellingen op \u201cvastzetten\u201d (bij Samsung heet het Vensters vastmaken) en zet het aan, met de vraag om je pincode bij losmaken. Open Nestmundo, tik op de knop met alle open apps, tik op het icoon van Nestmundo en kies Vastzetten.",
            "Liever een paar apps erbij, zoals een tekenapp of de app van school? iPad: zet bij Schermtijd de Uitvaltijd aan en zet Nestmundo en die apps bij Altijd toegestaan. Android: blokkeer in Family Link bij App-limieten alle andere apps.",
            "Zo kan je kind niet stiekem naar een andere app. Speeltijd, filmpjes en spelletjes regel je daarna allemaal binnen Nestmundo.",
        ]),
        dict(h="Stap 3: alles in één app", lijst=[
            "Spelletjes: ruim 60, zonder reclame en offline speelbaar.",
            "Filmpjes: alleen de YouTube-kanalen die jij kiest, zonder zoekbalk.",
            "Leren en voorlezen: op het niveau van je kind, ook in je eigen taal.",
            "Samen spelen: alleen met vriendjes die beide ouders goedkeuren.",
            "Een speeltijdklok per kind en per onderdeel.",
        ]),
    ],
    wij=dict(h="Mist je kind een spel?", lijst=[
        "Laat het ons weten. Dan maken wij er een eigen versie van, met een eigen naam en ontwerp, zonder reclame.",
        "Elke maand komen er nieuwe spelletjes bij.",
        "Founder-gezinnen stemmen mee over welke spellen en functies er als eerste komen.",
    ], eerlijk="Vastzetten hoeft niet, het is een extra stap voor wie meer grip wil. Zonder vastzetten geldt de speeltijd alleen binnen Nestmundo, en kan je kind via het YouTube-logo bij filmpjes de app uit."),
    vragen=[
        ("Moet ik Google Family Link gebruiken?",
         "Dat hoeft niet, maar het helpt wel. Met Family Link bepaal jij welke apps er op de Android-tablet komen. Vastzetten op Nestmundo zorgt dat je kind in Nestmundo blijft. Allebei is een keuze, geen moet."),
        ("Kan mijn kind de tablet zelf weer losmaken?",
         "Niet als je een code of pincode hebt ingesteld. Die heb je nodig om eruit te gaan."),
        ("Werkt dit ook op een telefoon?",
         "Ja, vastzetten werkt op de meeste iPhones en Android-telefoons op dezelfde manier. Voor spelletjes en leren is een tablet wel fijner."),
    ],
    verder=[("schermtijd/", "Schermtijd voor kinderen: hoeveel is genoeg?"), ("spelletjes-zonder-reclame/", "Spelletjes zonder reclame. Echt waar.")],
)


PAGINAS["emigreren-naar-spanje-met-kinderen/"] = dict(
    lang="nl",
    titel="Emigreren naar Spanje met kinderen: stap voor stap · Nestmundo",
    omschrijving="Emigreren naar Spanje met kinderen? Uitschrijven, school, NIE-nummer, zorgverzekering: in Nestmundo staat alles op een tijdlijn bij je vertrekdatum, met uitleg en de officiële bron.",
    label="Emigreren naar Spanje",
    kaart="Uitschrijven, een school, een NIE-nummer, de zorgverzekering. Waar begin je? Alles op een tijdlijn, bij jullie vertrekdatum.",
    h1="Emigreren naar Spanje met kinderen: stap voor stap",
    lead="Uitschrijven, een school zoeken, een NIE-nummer aanvragen, de zorgverzekering regelen. En dat allemaal naast je werk en de kinderen. Waar begin je, en wat moet eerst? In Nestmundo staat het op een tijdlijn, bij jullie eigen vertrekdatum.",
    film=dict(bestand="emigreren-naar-spanje-met-kinderen-nl", duur="PT32S", datum="2026-12-10",
              naam="Emigreren naar Spanje met kinderen, stap voor stap",
              uitleg="Kort filmpje met Mila, Teo en Nesto over de verhuisgids in Nestmundo."),
    blokken=[
        dict(h="Waarom emigreren met kinderen zo veel lijkt", p=[
            "Alleen al de papieren zijn een flinke lijst. En met kinderen komt er nog meer bij: een school kiezen, ze afmelden bij de oude school, de kinderbijslag, de huisarts.",
            "Veel informatie staat verspreid over websites van gemeentes, ministeries en forums. Wat geldt er voor jullie, en in welke volgorde? Dat moet je zelf uitzoeken.",
        ]),
        dict(h="Wat er ongeveer wanneer aan de beurt is", p=[
            "Elk gezin is anders, maar zo ziet de volgorde er voor een verhuizing van Nederland naar Spanje meestal uit:",
        ], tabel=[
            ("Een half jaar ervoor", "Paspoorten en ID-kaarten nakijken, een school kiezen en aanmelden, het NIE-nummer aanvragen, de kinderen alvast Spaans laten oefenen"),
            ("Drie maanden ervoor", "Zorgverzekering in Spanje regelen, een verhuizer boeken, een gestor of fiscalist zoeken"),
            ("Een maand ervoor", "Kinderen afmelden bij school, de kinderbijslag (SVB) en toeslagen regelen, de Nederlandse zorgverzekering stoppen, medische papieren verzamelen"),
            ("Vlak voor vertrek", "Uitschrijven bij de gemeente, je DigiD houden"),
            ("De eerste maanden", "Inschrijven bij de gemeente (empadronamiento), een bankrekening openen, de school afronden, registreren als EU-burger, zorgkaart en huisarts"),
        ], na=[
            "Regels veranderen. Kijk daarom bij elke stap altijd even op de officiële website. In Nestmundo staat die link er steeds bij.",
        ]),
        dict(h="Zo helpt de verhuisgids in Nestmundo", lijst=[
            "Je kiest waar jullie nu wonen en waar jullie heen gaan. Bijvoorbeeld van Nederland naar Spanje.",
            "Je vult (ongeveer) jullie vertrekdatum in. Dan zie je bij elke stap wanneer hij aan de beurt is, en wat er binnenkort komt.",
            "Bij elke stap staat uitleg in gewone taal en een link naar de officiële bron.",
            "Je zet een stap op “Hier ben ik mee bezig” of vinkt hem af als hij klaar is. Bovenaan zie je waar je staat.",
            "Ergens niet uit? Stel je vraag bij die stap aan andere gezinnen die het al gedaan hebben.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "De stappen zijn in december 2026 nagekeken, en we houden ze bij.",
        "Andere gezinnen zien nooit je naam. Bij een vraag of antwoord staat alleen “Een gezin”.",
        "Telefoonnummers, e-mailadressen en links worden automatisch uit vragen en antwoorden gehaald.",
        "De verhuisgids werkt ook zonder internet, met de laatst bewaarde stand.",
        "Voor de kinderen is er het verhuisavontuur: korte hoofdstukken die ze voorbereiden op de grote reis.",
        "Hulp nodig van een gestor, advocaat of accountant? Bij \"Partners van Nestmundo\" in de app vind je er een in jullie regio, door ons gekozen. Dit zijn betaalde partners, en dat staat er ook bij.",
    ], eerlijk="De verhuisgids geeft uitleg en de volgorde, maar is geen juridisch of fiscaal advies. Voor je eigen situatie blijft een gestor of adviseur slim."),
    vragen=[
        ("Werkt de verhuisgids ook voor andere landen?",
         "Ja. Je kiest waar jullie nu wonen (Nederland, Spanje, Italië of een ander land) en waar jullie heen gaan (Spanje, Italië of Nederland). De stappen passen zich daarop aan."),
        ("Wat is een NIE-nummer?",
         "Het NIE is je Spaanse identificatienummer, een soort BSN. Je hebt het nodig voor bijna alles, van een huurcontract tot een bankrekening. Je vraagt het aan bij het Spaanse consulaat, of na aankomst bij de politie (Extranjería)."),
        ("Moet ik eerst een school hebben voordat we gaan?",
         "Het is slim om dat ruim van tevoren te regelen. Aanmelden voor openbare scholen gaat per regio en heeft vaste periodes, vaak in het voorjaar. In de verhuisgids staat dit daarom een half jaar voor vertrek."),
    ],
    verder=[("kind-voorbereiden-op-verhuizing/", "Je kind voorbereiden op de verhuizing"), ("kind-naar-spaanse-school/", "Je kind naar een Spaanse school: zo went het sneller")],
)


PAGINAS["opa-en-oma-op-afstand/"] = dict(
    lang="nl",
    titel="Opa en oma op afstand: voorlezen in hun eigen stem · Nestmundo",
    omschrijving="Opa en oma wonen ver weg? In Nestmundo lezen ze een boekje voor in hun eigen stem, via een link in WhatsApp. Zonder account, en de opnames blijven binnen jullie gezin.",
    label="Opa en oma op afstand",
    kaart="Oma woont in Nederland, jullie in Spanje. Zo leest oma toch voor het slapengaan voor, in haar eigen stem.",
    h1="Opa en oma op afstand: toch samen voorlezen",
    lead="Voorlezen voor het slapengaan, dat deden ze altijd samen. Nu woont oma in Nederland en jullie in Spanje. In Nestmundo leest oma gewoon voor, in haar eigen stem. Ook als ze niet naast het bed zit.",
    film=dict(bestand="opa-en-oma-op-afstand-nl", duur="PT30S", datum="2026-12-10",
              naam="Oma's stem, altijd dichtbij",
              uitleg="Kort filmpje met Mila, Oma Rosa en Nesto over voorlezen op afstand."),
    blokken=[
        dict(h="Waarom de afstand zo voelt", p=[
            "Voor opa en oma is een verhuizing van de kleinkinderen vaak het zwaarst. Even langskomen kan niet meer, en een videogesprek met een kleuter duurt meestal maar een paar minuten.",
            "Kinderen vergeten snel. Juist kleine, vaste dingen, zoals de stem van oma bij het slapengaan, houden het contact warm.",
        ]),
        dict(h="Zo leest oma voor in Nestmundo", lijst=[
            "Jij maakt in de app een persoonlijke inspreeklink voor opa of oma, en stuurt die via WhatsApp.",
            "Opa of oma opent de link en spreekt een boekje in, bladzijde voor bladzijde. Zonder account en zonder wachtwoord.",
            "Ze mogen de tekst ook aanpassen, of op hun eigen manier vertellen.",
            "Je kind kiest daarna wie er voorleest: “Oma leest voor”. De bladzijde slaat vanzelf om als oma klaar is.",
            "De opname staat ook op de tablet, dus voorlezen werkt ook zonder internet.",
        ]),
        dict(h="Welke boekjes?", p=[
            "Nestmundo heeft eigen voorleesboekjes, zelf geschreven en getekend, voor elke leeftijdsgroep. Bestaande boeken van uitgevers staan er niet in: die mogen we niet zonder licentie aan andere gezinnen aanbieden.",
        ]),
        dict(h="Bellen, samen spelen en iets sturen", lijst=[
            "Je kind belt opa en oma met beeld, en samen kiezen ze een spelletje met een plaatje. Ieder speelt op het eigen scherm.",
            "In het abonnement zit 5 uur video per maand. Daarna gaat het gesprek gewoon door, met alleen geluid.",
            "Opa en oma zien per kleinkind wat het deze week heeft geleerd: rondjes, sterren en stickers. Nooit de fouten.",
            "Ze sturen een duimpje, hartje, ster of knuffel, of één sticker per dag. Extra speeltijd kan ook, binnen wat jij toestaat.",
            "Jij zet per opa of oma en per kind aan wat mag. Alles staat eerst uit, en gesprekken worden nooit opgenomen.",
        ]),
    ],
    wij=dict(h="Zo blijft het privé", lijst=[
        "Alleen jullie eigen gezin hoort de opnames.",
        "Met de link kan opa of oma alleen de eigen opnames maken, beluisteren en weghalen. Verder niets van het gezin.",
        "Je kunt een link altijd intrekken.",
        "Haal je opa of oma weg uit het gezin, dan gaan ook alle opnames weg.",
        "Wil je een ingesproken boekje bewaren? Dan zet je het als bestand op je eigen telefoon.",
    ]),
    vragen=[
        ("Moet oma een app installeren?",
         "Nee. Oma opent gewoon de link uit WhatsApp op haar telefoon. Geen account, geen wachtwoord."),
        ("Kan opa ook voorlezen?",
         "Ja. Opa, oma, jijzelf of je partner: iedereen kan een boekje inspreken. Je kind kiest wie er voorleest."),
        ("Wat als er nog geen opname is?",
         "Dan leest de voorleesstem van de tablet voor, en licht het woord op dat wordt gelezen. Vanaf 6 jaar kan je kind ook zelf lezen: tik op een woord om het te horen."),
    ],
    verder=[("nederlands-blijven-spreken/", "Nederlands blijven spreken, ook als je kind de hele dag Spaans hoort"), ("samen-spelen-met-vriendjes/", "Online spelen met vrienden, ook als je ver weg woont")],
)


PAGINAS["kind-naar-spaanse-school/"] = dict(
    lang="nl",
    titel="Je kind naar een Spaanse school: zo went het sneller · Nestmundo",
    omschrijving="Je kind gaat naar een Spaanse school en verstaat nog bijna niets? In Nestmundo leert het Spaanse woordjes met spelletjes en plaatjes, alles voorgelezen, op het eigen niveau.",
    label="Naar een Spaanse school",
    kaart="De juf praat snel, en je kind verstaat er bijna niets van. Zo leert het thuis alvast Spaans, met spelletjes en plaatjes.",
    h1="Je kind naar een Spaanse school: zo voelt het sneller vertrouwd",
    lead="De eerste dag op een Spaanse school. De juf praat snel, de andere kinderen kennen elkaar al, en je kind verstaat er bijna niets van. Elke dag een beetje Spaans oefenen maakt die eerste weken een stuk makkelijker.",
    film=dict(bestand="kind-naar-spaanse-school-nl", duur="PT27S", datum="2026-12-10",
              naam="Je kind naar een Spaanse school",
              uitleg="Kort filmpje met Teo, de juf en Nesto over Spaans leren voor de nieuwe school."),
    blokken=[
        dict(h="Waarom de eerste weken zo zwaar zijn", p=[
            "Kinderen leren een nieuwe taal snel, maar niet in een week. In het begin snappen ze de uitleg niet, durven ze niets te vragen en spelen ze in de pauze soms alleen.",
            "Een paar honderd woordjes maken al veel verschil: jas, wc, eten, drinken, spelen, de getallen en de kleuren. Dan kan je kind zich redden, en durft het meer.",
        ]),
        dict(h="Zo oefent je kind Spaans in Nestmundo", lijst=[
            "Je zet in de app de taal die je kind leert op Spaans.",
            "Je kind hoort een Spaans woord en kiest het goede plaatje. Alles wordt voorgelezen, dus ook kleuters die nog niet lezen kunnen meedoen.",
            "Ook klokkijken en het winkeltje kunnen in het Spaans, met de uitleg in het Nederlands erbij.",
            "Het niveau past zich aan: gaat het goed, dan wordt het moeilijker. Gaat het nog niet, dan oefent je kind wat langer op hetzelfde niveau.",
            "Bij goed oefenen verdient je kind sterren en stickers. Een vol stickerboek geeft extra speeltijd.",
        ]),
        dict(h="Wil je meer? Een taalcoach", p=[
            "Wil je dat je kind sneller vooruitgaat, of heeft het extra hulp nodig bij de nieuwe school? Dan boek je in de app online les bij een taalcoach Spaans. Je begint met een gratis kennismaking van 15 minuten.",
            "Tijdens de les kun je meekijken op je telefoon, als je wilt. Na elke les lees je het verslag van de coach.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Geen reclame, en geen knoppen die je kind naar andere apps of filmpjes sturen.",
        "Alle taalcoaches zijn door ons gescreend, met een bewijs van goed gedrag.",
        "De verhuisgids herinnert je er een half jaar voor vertrek aan om je kind alvast Spaans te laten oefenen.",
    ]),
    vragen=[
        ("Vanaf welke leeftijd kan mijn kind Spaans oefenen?",
         "Vanaf 3 jaar. Voor kleuters gaat alles met plaatjes en wordt alles voorgelezen. Hoe ouder je kind, hoe meer uitdaging."),
        ("Vergeet mijn kind dan zijn Nederlands niet?",
         "Daar letten we ook op. Je kunt kiezen welke taal je kind oefent, en met een taalcoach Nederlands blijft het Nederlands op peil."),
        ("Hoe kies ik een school in Spanje?",
         "Je kind wordt meestal ingedeeld bij een school in de buurt van jullie adres. Aanmelden gaat per regio, met vaste periodes. In de verhuisgids van Nestmundo staat precies wanneer je wat doet, met de officiële bron."),
    ],
    verder=[("nederlands-blijven-spreken/", "Nederlands blijven spreken, ook als je kind de hele dag Spaans hoort"), ("online-bijles-meekijken/", "Online bijles: zie zelf wat er in de les gebeurt")],
)


PAGINAS["kind-voorbereiden-op-verhuizing/"] = dict(
    lang="nl",
    titel="Je kind voorbereiden op de emigratie: zo neem je het mee · Nestmundo",
    omschrijving="Verhuizen naar het buitenland is voor je kind een grote stap. In Nestmundo gaat je kind op verhuisavontuur: 18 korte hoofdstukken op weg naar de vertrekdatum, met een praatkaartje voor jou.",
    label="Je kind voorbereiden op de verhuizing",
    kaart="Voor jou een avontuur, voor je kind een hele grote stap. Zo bereid je je kind voor, met korte hoofdstukken tot de vertrekdatum.",
    h1="Je kind voorbereiden op de verhuizing: samen klaar voor de grote reis",
    lead="Jullie hebben besloten te emigreren, en op een dag vertel je het aan je kind. Maar wat betekent dat eigenlijk, voor een kind? Terwijl jij het huis, de papieren en de school regelt, gaat je kind in Nestmundo op verhuisavontuur. Zo neem je je kind stap voor stap mee, en weet jij waar je samen over kunt praten.",
    film=dict(bestand="kind-voorbereiden-op-verhuizing-nl", duur="PT29S", datum="2026-12-10",
              naam="Samen klaar voor de grote reis",
              uitleg="Kort filmpje met Mila en Nesto over het verhuisavontuur in Nestmundo."),
    blokken=[
        dict(h="Waarom kinderen het moeilijk vinden", p=[
            "Kinderen kiezen niet zelf voor een verhuizing. Ze laten vriendjes, school, opa en oma en hun eigen kamer achter, en weten niet goed wat er komt.",
            "Vaak praten ze er niet uit zichzelf over. Dan merk je het pas aan slecht slapen, boosheid of stil zijn. Het helpt als je kind er rustig en stap voor stap aan kan wennen, en als jij weet wat er in dat hoofdje omgaat.",
        ]),
        dict(h="Jij bent al maanden bezig, je kind hoort het net", p=[
            "Voor jou begon de emigratie lang geleden: met twijfelen, rekenen, kijken naar huizen en scholen. Je kind hoort het vaak pas als alles al vaststaat. Dan komt er ineens veel tegelijk: een ander land, een andere taal, afscheid van vriendjes.",
            "Een kind snapt niet vanzelf wat dat betekent. Waarom gaan we? Mag mijn knuffel mee? Zie ik opa en oma nog? Die vragen komen vaak pas later, en niet altijd hardop.",
        ], lijst=[
            "Vertel het op tijd, en vertel eerlijk waarom jullie gaan, in woorden die passen bij de leeftijd.",
            "Laat je kind ook iets kiezen, zoals wat er in de verhuisdoos gaat of hoe de nieuwe kamer wordt.",
            "Het mag verdrietig of boos zijn. Afscheid nemen hoort erbij.",
            "Praat er vaker over, in kleine stukjes, in plaats van in één groot gesprek.",
        ]),
        dict(h="Samen in de pas met jouw voorbereidingen", p=[
            "In Nestmundo hangt het verhuisavontuur van je kind aan dezelfde vertrekdatum als jouw verhuisgids. Terwijl jij de stappen voor het huis, de papieren en de school afvinkt, gaan voor je kind de hoofdstukken open die op dat moment passen: eerst waarom jullie gaan en hoe het nieuwe land eruitziet, later de koffer, het afscheid en de reis.",
            "De dag voordat er een hoofdstuk opengaat, krijg jij een seintje met uitleg. Zo weet je waar je kind morgen mee bezig is, en kun je er samen over praten.",
        ]),
        dict(h="Zo werkt het verhuisavontuur", lijst=[
            "Het avontuur heeft 18 korte hoofdstukken: waarom we gaan, het nieuwe land, wie ga ik missen, gevoelens, een herinneringen-doos, de koffer, afscheid, contact houden, de reis en de eerste weken.",
            "De hoofdstukken gaan vanzelf open, op weg naar de vertrekdatum. In het half jaar ervoor ongeveer eens per tien dagen. Is de aanloop korter, dan worden ze eerlijk over de tijd verdeeld.",
            "Voor 3 tot 7 jaar wordt alles voorgelezen, kiest je kind met plaatjes en tekent het in plaats van te schrijven.",
            "Voor 8 tot 12 jaar zijn er dagboekvragen, en vanaf 10 jaar diepere vragen.",
            "Elk hoofdstuk geeft een stempel op het eigen pad. Geen punten of speeltijd: het gaat om het verhaal.",
        ]),
        dict(h="Wat jij als ouder ziet", lijst=[
            "Per hoofdstuk zie je wat je kind koos en schreef.",
            "Je krijgt een praatkaartje voor aan tafel, met een vraag om samen over te praten.",
            "De dag voordat een hoofdstuk opengaat, krijg je een melding met uitleg hoe je je kind kunt begeleiden.",
            "Wil je een hoofdstuk eerder openzetten? Dat kan.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Wat je kind kiest en schrijft, blijft binnen jullie gezin.",
        "Het avontuur werkt ook zonder internet.",
        "Het begint vanzelf zodra je in de verhuisgids een vertrekdatum invult.",
    ]),
    vragen=[
        ("Vanaf welke leeftijd is het verhuisavontuur?",
         "Vanaf 3 jaar. Er zijn twee niveaus: 3 tot 7 jaar met plaatjes en voorlezen, en 8 tot 12 jaar met dagboekvragen."),
        ("Wanneer vertel ik mijn kind dat we gaan emigreren?",
         "Liever niet op het laatste moment. Als de beslissing vaststaat, geef je je kind tijd om eraan te wennen. Het verhuisavontuur begint met het hoofdstuk over waarom jullie gaan, zodat jullie daar samen over kunnen praten."),
        ("Hoe lang van tevoren begin ik?",
         "Het liefst een half jaar voor vertrek. Dan gaat er ongeveer elke tien dagen een hoofdstuk open. Is het korter, dan past het avontuur zich aan."),
        ("Kunnen broertjes en zusjes het allebei doen?",
         "Ja. Elk kind heeft een eigen pad, op het eigen niveau. Jij ziet per kind wat het koos en schreef."),
    ],
    verder=[("emigreren-naar-spanje-met-kinderen/", "Emigreren naar Spanje met kinderen: stap voor stap"), ("opa-en-oma-op-afstand/", "Opa en oma op afstand: toch samen voorlezen")],
)


PAGINAS["nieuw-in-spanje/"] = dict(
    lang="nl",
    titel="Nieuw in Spanje met kinderen: uitjes en vragen aan andere gezinnen · Nestmundo",
    omschrijving="Net verhuisd naar Spanje? Vind speeltuinen, stranden en restaurants met speelhoek, getipt door andere gezinnen. En stel je vragen over school, papieren of de huisarts.",
    label="Nieuw in Spanje",
    kaart="Waar is een leuke speeltuin? En hoe vind je een huisarts? Uitjes getipt door gezinnen, en antwoorden van wie je voorging.",
    h1="Nieuw in Spanje met kinderen: zo voel je je sneller thuis",
    lead="Net verhuisd. Waar is een leuke speeltuin? Een strand voor kleine kinderen? Een restaurant met een speelhoek? En hoe zit het met school, papieren of de huisarts? In Nestmundo helpen gezinnen die je voorgingen.",
    film=dict(bestand="nieuw-in-spanje-nl", duur="PT29S", datum="2026-12-10",
              naam="Nieuw in Spanje: uitjes en vragen",
              uitleg="Kort filmpje met Mila, Teo en Nesto over de uitjeskaart en de community in Nestmundo."),
    blokken=[
        dict(h="Waarom de eerste maanden zo zoeken is", p=[
            "In een nieuw land weet je de weg nog niet. Welke speeltuin is leuk? Waar kun je met kleine kinderen eten? Kaarten en reviewsites zijn vaak niet voor gezinnen gemaakt.",
            "En voor de echte vragen, over school, papieren of de huisarts, kom je op grote groepen op sociale media terecht. Met je naam en foto erbij, en tussen honderden berichten.",
        ]),
        dict(h="De uitjeskaart", lijst=[
            "Eén kaart met leuke plekken van alle gezinnen: speeltuinen, stranden, pretparken, dierentuinen, zwembaden, restaurants met speelhoek, minigolf en meer.",
            "Filter op soort, of bekijk wat er bij jou in de buurt is.",
            "Per plek zie je foto's, duimpjes en tips van andere gezinnen. Met één tik naar de route.",
            "Zelf een plek toevoegen kan ook, als het een openbare plek is.",
        ]),
        dict(h="Vragen aan andere gezinnen", lijst=[
            "In de community stel je vragen per onderwerp: papieren, verhuizen, wonen, school, zorg, geld en belasting, de auto, taal.",
            "Antwoorden komen van gezinnen die het al hebben meegemaakt.",
            "Alles wordt vertaald naar je eigen taal. Met “Toon origineel” zie je de oorspronkelijke tekst.",
            "Je volgt je eigen vraag, en ziet in de app wanneer er een nieuw antwoord is.",
        ]),
    ],
    wij=dict(h="Zo blijft het veilig en privé", lijst=[
        "Andere gezinnen zien nooit je naam. Er staat alleen “Een gezin”.",
        "Telefoonnummers, e-mailadressen, links en jullie namen worden automatisch uit berichten gehaald.",
        "Gezichten op foto's worden op je eigen telefoon vervaagd, voordat er iets wordt gedeeld.",
        "Je locatie blijft op je eigen toestel.",
        "Eén melding is genoeg om een bericht of plek direct te verbergen.",
    ], eerlijk="De eerste plekken liggen rond Málaga. Speeltuinen, minigolf en bowlingbanen uit OpenStreetMap staan er overal bij. Hoe meer gezinnen plekken toevoegen, hoe voller de kaart wordt."),
    vragen=[
        ("Kunnen mijn kinderen de kaart en de community zien?",
         "Nee. De uitjeskaart en de community zijn alleen voor ouders. Familie en vrienden kunnen de uitjeskaart wel bekijken."),
        ("Wie ziet de plekken die ik toevoeg?",
         "Alle gezinnen in Nestmundo, maar niemand ziet wie een plek of een duimpje gaf."),
        ("Hoe werkt het vertalen?",
         "Een tip of bericht wordt automatisch vertaald naar de taal van de lezer. Naar de vertaaldienst gaat alleen de tekst zelf, niet wie het schreef."),
    ],
    verder=[("emigreren-naar-spanje-met-kinderen/", "Emigreren naar Spanje met kinderen: stap voor stap"), ("kind-naar-spaanse-school/", "Je kind naar een Spaanse school: zo went het sneller")],
)


PAGINAS["online-spelen-zonder-chat/"] = dict(
    lang="nl",
    titel="Online spelen zonder chat: geen vreemden die je kind benaderen · Nestmundo",
    omschrijving="In veel online games kan iedereen je kind een bericht sturen, ook privé. In Nestmundo is er bewust geen chat: je kind speelt alleen tegen vriendjes die beide ouders goedkeuren.",
    label="Online spelen zonder chat",
    kaart="In veel bouw- en speelwerelden kan iedereen je kind een privébericht sturen. Bij ons is er bewust geen chat.",
    h1="Online spelen zonder chat: wel samen, geen vreemden",
    lead="Je kind bouwt en speelt online. Leuk, tot er in de chat iemand vraagt: hoe oud ben jij? Zullen we privé verder praten? In Nestmundo kan dat niet. Niet omdat we het goed in de gaten houden, maar omdat er bewust geen chat is.",
    film=dict(bestand="online-spelen-zonder-chat-nl", duur="PT28S", datum="2026-12-11",
              naam="Wel samen spelen, geen vreemden in de chat",
              uitleg="Kort filmpje met Teo, Mila en Nesto over online spelen zonder chat."),
    blokken=[
        dict(h="Waarom chat in games een risico is", p=[
            "In veel populaire bouw- en speelwerelden spelen kinderen samen met onbekenden. Er is een chat, en vaak kan iedereen je kind ook een privébericht sturen of uitnodigen in een eigen kanaal.",
            "De meeste spelers bedoelen het goed. Maar er zitten ook volwassenen tussen met andere bedoelingen. Ze beginnen met complimentjes en cadeautjes in het spel, en vragen later om naar een andere app te gaan, om foto's of om geheim te houden dat ze praten. Dit heet online grooming.",
            "Filters en moderators vangen veel op, maar niet alles. En jij ziet als ouder meestal niet wat er in de chat gebeurt.",
        ]),
        dict(h="Waar je op kunt letten", lijst=[
            "Weet in welke spellen je kind zit, en of er een chat in zit.",
            "Zet chat en privéberichten uit als dat kan, en houd ze uit.",
            "Spreek af dat je kind nooit naar een andere app of een privégesprek gaat met iemand die het alleen van een spel kent.",
            "Leg uit dat niemand om foto's, geheimen of persoonlijke gegevens mag vragen. Gebeurt dat toch, dan is het nooit de schuld van je kind.",
            "Houd het gesprek open: vraag geregeld met wie je kind speelt, zonder meteen te straffen.",
        ], na=[
            "Zit je met een zorg of is er iets gebeurd? Bij Helpwanted kun je anoniem en gratis advies vragen over online misbruik.",
        ], bron=("https://www.helpwanted.nl/", "Helpwanted: hulp bij online seksueel misbruik")),
        dict(h="Zo spelen kinderen samen in Nestmundo", lijst=[
            "Je kind speelt online tegen broertjes en zusjes, of tegen vriendjes die beide ouders hebben goedgekeurd.",
            "Een vriendje komt erbij met een vriendcode. De ene ouder vult hem in, de andere ouder keurt goed op de telefoon.",
            "Andere kinderen zien nooit een echte naam of foto, alleen een speelnaam van vaste woorden, zoals “Dappere Vos 17”.",
            "Er is een klassement met vriendjes. Een klassement per land kan alleen als jij het aanzet, en dan met alleen speelnaam en punten.",
            "Na een potje kunnen ze elkaar een vast plaatje sturen, zoals 👍 of 🎉. Alleen naar die tegenstander, en alleen als het spel klaar is.",
        ]),
    ],
    wij=dict(h="Wat we bewust niet doen", lijst=[
        "Geen chat, geen eigen tekst en dus ook geen privéberichten of eigen kanalen. Alleen zes vaste plaatjes na een potje.",
        "Geen spelen met onbekenden.",
        "Geen echte namen of foto's van je kind voor andere kinderen.",
        "Haal jij een vriendje weg of zet je samen spelen uit, dan stoppen lopende spellen meteen.",
        "Geen reclame en geen aankopen in het spel.",
    ]),
    vragen=[
        ("Kunnen kinderen in Nestmundo helemaal niets tegen elkaar zeggen?",
         "Alleen iets heel kleins. Als een potje klaar is, kan je kind de tegenstander één van zes vaste plaatjes sturen: 👍 🎉 👏 😄 🤝 😮. Typen of praten kan niet, dus niemand kan je kind iets vragen of ergens heen lokken."),
        ("Kan een onbekende mijn kind toevoegen als vriendje?",
         "Nee. Een vriendje komt er alleen bij als jij het goedkeurt, en de andere ouder ook."),
        ("Is dit niet saai zonder chat?",
         "Kinderen spelen vooral om het spel en om te winnen. Met het klassement zien ze wie er bovenaan staat. Praten doen ze gewoon samen, aan de telefoon of op school."),
    ],
    verder=[("samen-spelen-met-vriendjes/", "Online spelen met vrienden, ook als je ver weg woont"), ("veilig-en-prive/", "Veilig en privé: de gegevens van je kind zijn niet te koop")],
)


PAGINAS["spaans-voor-ouders/"] = dict(
    lang="nl",
    titel="Spaanse zinnen voor ouders: bij de huisarts, op school en de gemeente · Nestmundo",
    omschrijving="Je woont in Spanje maar spreekt nog geen Spaans? Geen hele cursus, wel precies de Spaanse zinnen die je nu nodig hebt: bij de huisarts, op school, bij de gemeente. Met uitspraak en stem.",
    label="Spaans voor ouders",
    kaart="Je kind heeft koorts, en jij spreekt geen Spaans. Precies de zinnen die je nu nodig hebt, met uitspraak en stem.",
    h1="Spaanse zinnen voor ouders: precies wat je nu nodig hebt",
    lead="Je kind heeft koorts, je staat bij de huisarts, en jij spreekt geen Spaans. Een hele cursus heb je op dat moment niks aan. In Nestmundo krijg je precies de zinnen voor jouw situatie: voor de huisarts, de school of de gemeente.",
    film=dict(bestand="spaans-voor-ouders-nl", duur="PT28S", datum="2026-12-11",
              naam="Spaans voor jou, precies wanneer je het nodig hebt",
              uitleg="Kort filmpje met een vader, Teo, Mila en Nesto over Spaanse zinnen voor ouders."),
    blokken=[
        dict(h="Waarom een cursus je in het begin niet helpt", p=[
            "Na een emigratie leren de kinderen Spaans op school. Maar jij moet vanaf dag één regelen: inschrijven bij de gemeente, een bankrekening, de school, de huisarts. Allemaal in het Spaans.",
            "Een cursus begint bij het begin: de tijden, de lidwoorden, de getallen. Dat is nuttig voor later. Maar morgen moet je de huisarts vertellen dat je kind al twee dagen koorts heeft.",
        ]),
        dict(h="Voorbeelden van zinnen in de app", p=[
            "Elke zin staat er met de betekenis en de uitspraak, geschreven zoals je het in het Nederlands leest. De hoofdletters geven aan waar de klemtoon ligt.",
        ], tabel=[
            ("Perdone, no hablo bien español.", "Sorry, ik spreek niet goed Spaans. Zeg: per-DO-ne, no A-blo bjen es-pa-NJOL"),
            ("Mi hijo tiene fiebre desde ayer.", "Mijn zoon heeft koorts sinds gisteren. Zeg: mi I-cho TJE-ne FJE-bre DES-de a-JER"),
            ("Todavía no habla español.", "Hij of zij spreekt nog geen Spaans (op school). Zeg: to-da-BI-a no A-bla es-pa-NJOL"),
            ("¿Hay apoyo para niños que aprenden español?", "Is er extra hulp voor kinderen die Spaans leren? Zeg: ai a-PO-jo PA-ra NI-njos ke a-PREN-den es-pa-NJOL"),
            ("Quería empadronarme.", "Ik wil me inschrijven bij de gemeente. Zeg: ke-RI-a em-pa-dro-NAR-me"),
            ("¿Me lo puede escribir?", "Kunt u het voor me opschrijven? Zeg: me lo PWE-de es-kri-BIER"),
        ]),
        dict(h="Zo werkt Spaans voor jou", lijst=[
            "Zinnen per situatie: eerste hulp bij Spaans, huisarts en apotheek, school en opvang, gemeente en papieren, bank, huis en huur, winkel, restaurant, buren en andere ouders, noodgeval, bellen en de auto.",
            "Tik op 🔊 om de zin te horen, of op 🐢 om hem langzaam te horen.",
            "Met 📣 laat je de zin groot zien op je telefoon, om aan de ander te laten zien.",
            "Bewaar je vaste zinnen met ☆ in “Mijn zinnen”.",
            "Per situatie staat ook wat je misschien terug hoort, zodat je het antwoord herkent.",
            "Kies zelf de details, zoals mijn zoon of mijn dochter, of waar het pijn doet. Dan klopt de zin precies.",
        ]),
        dict(h="Gericht op jullie situatie", p=[
            "Spaans voor jou kijkt mee met de verhuisgids. Onder “Voor jullie nu” zie je de zinnen die passen bij waar jullie nu zijn: vlak voor vertrek, of in de eerste maanden. Zinnen voor de leeftijd van je eigen kinderen staan vooraan.",
            "En bij stappen in de verhuisgids, zoals inschrijven bij de gemeente of een bankrekening openen, staat een link naar de zinnen die je daar nodig hebt.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Werkt zonder internet, dus ook in de wachtkamer zonder bereik.",
        "Geen vrije tekst: je kiest uit vaste woorden. Zo gaan er geen namen of adressen naar de stemdienst.",
        "Je bewaarde zinnen blijven op je eigen telefoon.",
        "Wil je het echt leren spreken? Dan kun je ook les boeken bij een taalcoach Spaans, voor ouders en kinderen.",
    ], eerlijk="Spaans voor jou is geen cursus. Het helpt je de eerste maanden door de belangrijkste gesprekken. Echt Spaans leren kost meer tijd."),
    vragen=[
        ("Is dit een cursus Spaans?",
         "Nee. Het zijn kant-en-klare zinnen voor de situaties waar je als ouder na een emigratie mee te maken krijgt. Voor een echte cursus kun je les nemen bij een taalcoach."),
        ("Moet ik Spaans kunnen lezen?",
         "Nee. Bij elke zin staat de uitspraak zoals je het in het Nederlands leest, en je kunt de zin laten voorlezen, ook langzaam."),
        ("Leren mijn kinderen ook Spaans?",
         "Ja. Kinderen oefenen in Nestmundo met Spaanse woordjes, spelletjes en plaatjes, op hun eigen niveau."),
    ],
    verder=[("kind-naar-spaanse-school/", "Je kind naar een Spaanse school: zo went het sneller"), ("emigreren-naar-spanje-met-kinderen/", "Emigreren naar Spanje met kinderen: stap voor stap")],
)


PAGINAS["klusjes-en-zakgeld/"] = dict(
    lang="nl",
    titel="Zakgeld per leeftijd: hoeveel geef je, en hoe koppel je het aan klusjes? · Nestmundo",
    omschrijving="Hoeveel zakgeld geef je per leeftijd? De bedragen van het Nibud voor 6 tot 18 jaar, tips voor goede afspraken, en hoe je zakgeld koppelt aan klusjes met een spaarpot die meegroeit.",
    label="Klusjes en zakgeld",
    kaart="Wie heeft de tafel gedekt, en hoeveel zit er nog in de pot? Klusjes met plaatjes en een spaarpot die meegroeit.",
    h1="Zakgeld per leeftijd en klusjes: zo leert je kind wat geld waard is",
    lead="Heeft iemand de tafel gedekt? Was het zakgeld al gegeven? En hoeveel zit er nog in de pot? Met briefjes op de koelkast raak je snel het overzicht kwijt. In Nestmundo zet jij de klusjes klaar, vinkt je kind ze af, en groeit de spaarpot mee met de leeftijd.",
    film=dict(bestand="klusjes-en-zakgeld-nl", duur="PT29S", datum="2026-12-11",
              naam="Klusjes en zakgeld: zo leert je kind wat geld waard is",
              uitleg="Kort filmpje met Mila, Teo en Nesto over klusjes, de spaarpot en budgetteren."),
    blokken=[
        dict(h="Waarom zakgeld en klusjes vaak misgaan", p=[
            "Klusjes afspreken is makkelijk, ze volhouden niet. Wie deed wat, en is het al beloond? Al snel wordt het een discussie.",
            "En geld is voor kinderen abstract. Een bedrag op een bankapp zegt een kleuter niks. Ze leren pas wat sparen is als ze zien dat de pot voller wordt, en wat kiezen is als ze het zelf mogen verdelen.",
        ]),
        dict(h="Hoeveel zakgeld geef je per leeftijd?", p=[
            "Het Nibud heeft onderzocht hoeveel zakgeld kinderen in Nederland ongeveer krijgen. Basisschoolkinderen krijgen het meestal per week, middelbare scholieren per maand. Het zijn geen normen: wat past, hangt af van wat jullie te besteden hebben en wat je kind er zelf van moet betalen.",
        ], tabel=[
            ("6 jaar", "€ 1,20 tot € 2,30 per week"),
            ("7 jaar", "€ 1,40 tot € 2,30 per week"),
            ("8 jaar", "€ 1,90 tot € 2,80 per week"),
            ("9 jaar", "€ 2,30 tot € 2,90 per week"),
            ("10 jaar", "€ 2,30 tot € 2,80 per week"),
            ("11 jaar", "€ 2,30 tot € 3,50 per week"),
            ("12 jaar", "€ 2,60 tot € 4,70 per week, of € 20 tot € 22 per maand op de middelbare school"),
            ("13 jaar", "€ 20 tot € 25 per maand"),
            ("14 jaar", "€ 25 tot € 32 per maand"),
            ("15 jaar", "€ 25 tot € 35 per maand"),
            ("16 jaar", "€ 25 tot € 43 per maand"),
            ("17 jaar", "€ 25 tot € 40 per maand"),
            ("18 jaar", "€ 40 tot € 50 per maand"),
        ], na=[
            "Het Nibud noemt 6 jaar een goede leeftijd om te beginnen: dan herkennen de meeste kinderen de munten. Is je kind er eerder aan toe, of juist later? Sluit daar dan bij aan.",
        ], bron=("https://www.nibud.nl/onderwerpen/kinderen-en-geld/zakgeld/", "Nibud, Zakgeld en kleedgeld (Kinderonderzoek 2023 en Scholierenonderzoek 2025)")),
        dict(h="Goede afspraken over zakgeld", lijst=[
            "Geef steeds hetzelfde bedrag, op een vaste dag.",
            "Spreek af wat je kind er zelf van betaalt, bijvoorbeeld snoep, kleine speeltjes of cadeautjes voor vriendjes.",
            "Op is op. Geef geen extra geld als het zakgeld halverwege de week al weg is: daar leert je kind juist van.",
            "Kijk rond de verjaardag of het bedrag omhoog kan.",
            "Gebruik zakgeld niet om te straffen. Wil je belonen voor extra hulp in huis? Koppel dat dan los van het vaste zakgeld aan klusjes.",
        ]),
        dict(h="Zo werken klusjes in Nestmundo", lijst=[
            "Jij maakt een klusje op je telefoon, met een eigen getekend plaatje, zoals tafel dekken, opruimen of de planten water geven.",
            "Je kiest voor welk kind, op welke dagen, of één keer.",
            "De beloning kies je zelf: zakgeld (tot 20 euro), extra speeltijd of stickers voor het stickerboek.",
            "Je kind tikt op het plaatje om te horen wat het moet doen, en op het groene vinkje als het klaar is.",
            "Jij keurt goed op je telefoon. Of je vraagt “nog een keer”, met een berichtje erbij.",
        ]),
        dict(h="Een spaarpot die meegroeit met de leeftijd", p=[
            "Standaard past de spaarpot bij de leeftijd van je kind. Wil je het anders? Dan kies je per kind zelf: muntjes, euro's met centen, of alleen speeltijd.",
        ]),
        dict(h="Zo ziet de spaarpot eruit per leeftijd", tabel=[
            ("3 tot 5 jaar", "Muntjes sparen, zonder bedragen. Alles wordt voorgelezen."),
            ("6 tot 7 jaar", "Hele euro's tellen, en een spaardoel tot 20 euro, getoond als rondjes."),
            ("8 tot 9 jaar", "Euro's met centen, en zelf een spaardoel kiezen: “nog 2 weken sparen”."),
            ("10 tot 12 jaar", "Budgetteren met drie potjes: uitgeven, sparen en geven. Met een eigen verdeling, en zelf geld verplaatsen."),
        ], na=[
            "Je kunt ook een vast zakgeld per week instellen, per kind. Hoeveel, dat bepaal jij. De bedragen van het Nibud hierboven helpen bij het kiezen.",
        ]),
        dict(h="Geldwijs: rente op rente, het 8e wereldwonder", lijst=[
            "De ouderbank: jij geeft rente op het spaargeld, tussen 0 en 10% per maand, met een maximum dat jij kiest. Op de 1e van de maand komt het erbij, en de maand erna krijgt je kind ook rente over die rente.",
            "Het 8e wereldwonder (8 tot 12 jaar): met schuifjes ziet je kind wat er gebeurt als je elke week inlegt. Wat je zelf inlegt, en wat er vanzelf bij groeit. Vanaf 10 jaar ook de regel van 72.",
            "Sparen of beleggen? (10 tot 12 jaar): een oefenspel met oefengeld. Een spaarrekening die vast groeit, tegen beleggen dat op en neer gaat. Met uitleg over risico, lange adem en spreiden.",
            "Er wordt nooit echt belegd. Echt geld is alleen de rente die jij zelf geeft.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Het echte geld blijft bij jou. In de app houd je bij wat je kind heeft verdiend en gespaard.",
        "Geen reclame, en geen winkel of aankopen in de app.",
        "Niets gaat naar buiten: alleen jullie gezin ziet de klusjes en de spaarpot.",
    ], eerlijk="Klusjes en de spaarpot werken alleen met internet, omdat jij en je kind elk op een ander toestel kijken."),
    vragen=[
        ("Hoeveel zakgeld krijgt een kind van 8 jaar?",
         "Volgens het Nibud krijgen kinderen van 8 jaar meestal tussen de € 1,90 en € 2,80 per week. Op 10 jaar is dat € 2,30 tot € 2,80, op 12 jaar € 2,60 tot € 4,70 per week."),
        ("Vanaf welke leeftijd kan mijn kind meedoen?",
         "Vanaf 3 jaar. Kleuters sparen muntjes en horen alles voorgelezen. Hoe ouder je kind, hoe meer het met echte bedragen doet."),
        ("Is het echt geld?",
         "Nee. Het echte geld houd jij zelf. In Nestmundo zie je samen wat je kind heeft verdiend en gespaard."),
        ("Kan ik ook speeltijd geven in plaats van geld?",
         "Ja. Per klusje kies je zakgeld, extra speeltijd of stickers. Je kunt ook per kind instellen dat klusjes alleen speeltijd opleveren."),
    ],
    verder=[("schermtijd/", "Schermtijd voor kinderen: hoeveel is genoeg?"), ("spelletjes-zonder-reclame/", "Spelletjes zonder reclame")],
)

PAGINAS["nederlandse-schoolstof-bijhouden/"] = dict(
    lang="nl",
    titel="Nederlandse schoolstof bijhouden in het buitenland · Nestmundo",
    omschrijving="Woon je in Spanje en wil je dat je kind de Nederlandse schoolstof bijhoudt? Rekenen, aardrijkskunde, topografie, geschiedenis en natuur, met een leerlijn per groep.",
    label="Nederlandse schoolstof",
    kaart="Gaan jullie ooit terug? Zo houdt je kind de Nederlandse schoolstof bij, met een leerlijn per groep.",
    h1="Nederlandse schoolstof bijhouden, ook als je in Spanje woont",
    lead="Je kind gaat naar een Spaanse school en leert daar veel. Maar de Nederlandse schoolstof raakt uit beeld. Gaan jullie ooit terug, dan wil je niet dat je kind achterloopt. In Nestmundo oefent je kind de Nederlandse schoolstof, op het eigen niveau.",
    film=dict(bestand="nederlandse-schoolstof-bijhouden-nl", duur="PT27S", datum="2026-12-11",
              naam="Nederlandse schoolstof bijhouden, waar jullie ook wonen",
              uitleg="Kort filmpje met Mila, Teo en Nesto over de Nederlandse schoolstof en het leerpad."),
    blokken=[
        dict(h="Waarom het lastig is", p=[
            "Op een Spaanse school leert je kind Spaanse aardrijkskunde, Spaanse geschiedenis en rekenen op de Spaanse manier. Dat is goed, maar het is niet wat een Nederlandse klasgenoot leert.",
            "Weet je nog niet of jullie blijven, of gaan jullie over een paar jaar terug? Dan wil je dat je kind in Nederland gewoon kan instromen.",
        ]),
        dict(h="Zo werkt het in Nestmundo", lijst=[
            "Rekenen: sommen op het niveau van je kind. Ook klokkijken en een kassaspel met geld.",
            "Aardrijkskunde, topografie, geschiedenis en natuur en techniek.",
            "Topografie met echte kaarten: de Nederlandse provincies, de regio's van Spanje en Europa. Dat werkt ook zonder internet.",
            "Jij zet per vak aan of uit, en ziet onder “Leerstof” wat je kind leert.",
        ]),
        dict(h="Een leerlijn per groep, zoals op de basisschool", tabel=[
            ("3 tot 5 jaar", "Groep 1 en 2. Alles met plaatjes en voorgelezen."),
            ("6 tot 7 jaar", "Groep 3 en 4."),
            ("8 tot 9 jaar", "Groep 5 en 6."),
            ("10 tot 12 jaar", "Groep 7 en 8."),
        ], na=[
            "Elke groep heeft vijf niveaus. Gaat het goed, dan gaat je kind vanzelf een stap verder. Gaat er veel fout, dan wordt het makkelijker.",
            "Loopt je kind voor of juist achter? Dan kan het een andere groep kiezen.",
        ]),
        dict(h="Stap voor stap, van het nest naar de bergtop", p=[
            "Op het leerpad ziet je kind waar het is: zes lessen, een snelle ronde, een herhaalronde en een kroonronde. Er is geen klassement, je kind vergelijkt zich alleen met zichzelf.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "De Nederlandse schoolstof, per groep, naast de Spaanse school.",
        "Het niveau past zich vanzelf aan op wat je kind goed of fout doet.",
        "Geen reclame, en oefenen werkt ook zonder internet.",
    ], eerlijk="Nestmundo is oefenen naast school, geen vervanging van een school of een officiële toets."),
    vragen=[
        ("Is dit hetzelfde als op een Nederlandse basisschool?",
         "Het volgt dezelfde groepen en onderwerpen, zodat je kind bij blijft. Maar het is oefenen naast school, geen hele school."),
        ("Mijn kind loopt achter. Kan het een lagere groep doen?",
         "Ja. Je kind kan een andere groep kiezen, en binnen elke groep past het niveau zich vanzelf aan."),
        ("Werkt het zonder internet?",
         "Ja, het leerpad en topografie werken ook offline."),
    ],
    verder=[("nederlands-blijven-spreken/", "Nederlands blijven spreken in het buitenland"), ("kind-naar-spaanse-school/", "Je kind naar een Spaanse school")],
)

PAGINAS["leren-en-spelen/"] = dict(
    lang="nl",
    titel="Mijn kind wil alleen spelen: zo wordt leren leuk · Nestmundo",
    omschrijving="Wil je kind alleen maar spelen en geen leren? In Nestmundo levert leren speeltijd en stickers op. Eerst leren, dan spelen, op het eigen niveau.",
    label="Leren en spelen",
    kaart="Wil je kind alleen spelen? In Nestmundo levert leren speeltijd en stickers op.",
    h1="“Mijn kind wil alleen maar spelen”",
    lead="Spelletjes, ja graag. Sommen of woordjes, geen zin. Herkenbaar? In Nestmundo levert leren iets op: elk goed antwoord is een ster, sterren worden stickers, en een vol stickerboek geeft extra speeltijd. Zo hoef jij niet steeds te zeuren.",
    film=dict(bestand="leren-en-spelen-nl", duur="PT25S", datum="2026-12-11",
              naam="Eerst leren, dan spelen",
              uitleg="Kort filmpje met Mila, Teo en Nesto over leren dat speeltijd oplevert."),
    blokken=[
        dict(h="Waarom kinderen liever spelen", p=[
            "Een spelletje geeft meteen iets terug: punten, een nieuw level, plezier. Leren voelt voor een kind als werk, en de beloning komt pas veel later.",
            "Dus wordt het een discussie: eerst je huiswerk, dan de tablet. Elke dag opnieuw.",
        ]),
        dict(h="Zo levert leren iets op", lijst=[
            "Je kind oefent sommen of woordjes, in rondjes van acht vragen.",
            "Elk goed antwoord is een ster. Elke 10 sterren worden een sticker voor in het stickerboek.",
            "Is het stickerboek vol, standaard bij 8 stickers? Dan krijgt je kind extra speeltijd, standaard 30 minuten.",
            "Dat rekent de server uit, dus je kind kan het niet omzeilen.",
            "Ook klokkijken en een kassaspel met geld tellen mee.",
        ]),
        dict(h="Het leerpad laat zien wat er komt", p=[
            "Op het leerpad ziet je kind waar het is, en wat de volgende stap is: “nog 2 lessen tot de snelle ronde”. Alles goed? Dan mag je kind een les overslaan. Veel fout? Dan wordt het makkelijker.",
            "Er is geen klassement. Je kind speelt alleen tegen zichzelf.",
        ]),
        dict(h="Jij houdt de regie over speeltijd", lijst=[
            "Jij stelt per kind in hoeveel speeltijd er per dag is.",
            "Dat kan per onderdeel, zoals spelletjes en filmpjes.",
            "En je kunt zelf extra minuten geven, als beloning.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Leren levert speeltijd op, dus je kind wil zelf oefenen.",
        "Het niveau past zich aan, zodat het niet te moeilijk en niet te makkelijk is.",
        "Geen reclame en geen aankopen in de app.",
    ]),
    vragen=[
        ("Hoeveel extra speeltijd krijgt mijn kind?",
         "Standaard 30 minuten voor een vol stickerboek. Dat stel jij per kind in, net als hoeveel goede antwoorden een sticker is en hoeveel stickers een vol boek is, tot 16."),
        ("Wat als mijn kind het te moeilijk vindt?",
         "Gaat er veel fout, dan wordt het vanzelf makkelijker. Zo blijft het haalbaar."),
        ("Kan mijn kind valsspelen om speeltijd te krijgen?",
         "Nee. Of er genoeg goed is, rekent de server uit, niet de tablet."),
    ],
    verder=[("schermtijd/", "Schermtijd voor kinderen: hoeveel is genoeg?"), ("spelletjes-zonder-reclame/", "Spelletjes zonder reclame")],
)

PAGINAS["minder-scherm-meer-papier/"] = dict(
    lang="nl",
    titel="Minder schermtijd: leren met potlood en papier · Nestmundo",
    omschrijving="Zit je kind te veel achter een scherm? In Nestmundo tekent je kind na op papier, en elke dag is er een luisterverhaal. Dat telt niet mee als speeltijd.",
    label="Minder scherm",
    kaart="Niet alles hoeft op een scherm. Tekenen op papier en elke dag een luisterverhaal.",
    h1="Minder scherm, meer potlood en papier",
    lead="Kinderen zitten al zo veel achter een scherm. Ook een leerapp is een scherm. Daarom hoeft in Nestmundo niet alles op de tablet: je kind tekent op papier, en luistert naar een verhaal zonder te kijken.",
    film=dict(bestand="minder-scherm-meer-papier-nl", duur="PT24S", datum="2026-12-11",
              naam="Ook leren met potlood en papier",
              uitleg="Kort filmpje met Mila, Teo en Nesto over tekenen op papier en het luisterverhaal."),
    blokken=[
        dict(h="Tekenen op papier, stap voor stap", lijst=[
            "De app doet een tekening stap voor stap voor, zoals een vis, een beer of een huis. Vanaf 8 jaar ook moeilijker, zoals een dinosaurus of een landschap.",
            "Alles wordt voorgelezen, dus ook kleuters kunnen meedoen.",
            "Je kind tekent na op papier, met een echt potlood.",
            "Klaar? Dan maakt je kind een foto, en komt de tekening tot leven: de vis zwemt, de beer wandelt door het bos.",
        ]),
        dict(h="Jij ziet de tekening op je telefoon", p=[
            "De foto komt bij jou binnen onder Tekeningen. Je kunt extra speeltijd of sterren geven, met een berichtje erbij. Daarna staat de tekening in het tekenboek van jullie gezin.",
            "De foto wordt op het toestel verkleind, zonder locatie. Alleen jullie gezin ziet hem.",
        ]),
        dict(h="Elke dag een luisterverhaal", p=[
            "Elke dag is er een nieuw verhaal van drie tot vijf minuten, met de vaste figuren uit Nestmundo, voorgelezen door Daantje. Je kind luistert, en hoeft niet naar het scherm te kijken.",
            "Het verhaal werkt ook zonder internet.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Tekenen en het luisterverhaal tellen niet mee als speeltijd.",
        "Kleuters kunnen alles volgen, want het wordt voorgelezen.",
        "Geen reclame, en de tekeningen blijven binnen je gezin.",
    ]),
    vragen=[
        ("Telt tekenen mee voor de speeltijd?",
         "Nee. Tekenen en het verhaal van vandaag gaan niet van de speeltijd af."),
        ("Wie ziet de foto van de tekening?",
         "Alleen jullie gezin. De foto wordt zonder locatie opgeslagen."),
        ("Vanaf welke leeftijd kan mijn kind tekenen?",
         "Vanaf 3 jaar. Voor oudere kinderen zijn er moeilijkere tekeningen."),
    ],
    verder=[("schermtijd/", "Schermtijd voor kinderen: hoeveel is genoeg?"), ("privacy/", "Wat we precies bewaren, en hoe lang")],
)

PAGINAS["een-prijs-per-gezin/"] = dict(
    lang="nl",
    titel="Eén abonnement voor het hele gezin · Nestmundo",
    omschrijving="Geen abonnement per kind. Nestmundo is één prijs voor het hele gezin: leren, spelletjes, voorlezen en de verhuisgids, voor 79 euro per jaar. Familie en vrienden gratis.",
    label="Eén prijs per gezin",
    kaart="Geen abonnement per kind: één prijs voor het hele gezin, en familie en vrienden doen gratis mee.",
    h1="Eén prijs, voor het hele gezin",
    lead="Een leerapp voor de oudste, een taalapp voor de jongste, nog iets voor jezelf. Bij drie kinderen loopt dat snel op. Nestmundo is één abonnement voor het hele gezin.",
    film=dict(bestand="een-prijs-per-gezin-nl", duur="PT30S", datum="2026-12-12",
              naam="Eén prijs, voor het hele gezin",
              uitleg="Kort filmpje met Mila, Teo, Nesto, opa, oma en vriendjes over één abonnement voor het hele gezin."),
    blokken=[
        dict(h="Wat je nu vaak betaalt", p=[
            "Veel apps rekenen per kind. Bij twee of drie kinderen betaal je dus twee of drie keer. En voor leren, spelletjes en voorlezen heb je vaak elk een andere app nodig.",
        ]),
        dict(h="Wat je bij Nestmundo betaalt", tabel=[
            ("Gezin", "79 euro per jaar, of 8 euro per maand. Voor 2 ouders en 3 kinderen."),
            ("Extra kind", "10 euro per jaar, of 2 euro per maand."),
            ("Familie en vrienden", "Gratis."),
            ("Vriendjes", "Gratis samen spelen, ook vriendjes in Nederland. Met een uitnodiging van jou."),
            ("Proberen", "De eerste 14 dagen gratis."),
        ], na=[
            "Wie vroeg instapt, kan een founder-plek nemen: 3 jaar lang 49 euro per jaar.",
        ]),
        dict(h="Alles zit erin", lijst=[
            "Leren: rekenen, schoolvakken en het leerpad.",
            "Spelletjes, zonder reclame en ook offline.",
            "Voorlezen en elke dag een luisterverhaal.",
            "De verhuisgids voor jullie emigratie.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Eén prijs voor het hele gezin, geen abonnement per kind.",
        "Geen reclame en geen aankopen in de app.",
        "Familie en vrienden doen gratis mee, en vriendjes spelen gratis samen met je kind.",
    ], eerlijk="Prijzen onder voorbehoud: Nestmundo is nog in ontwikkeling. Taallessen met een coach betaal je apart."),
    vragen=[
        ("Wat als we meer dan drie kinderen hebben?",
         "Elk extra kind kost 10 euro per jaar, of 2 euro per maand."),
        ("Betalen familie en vrienden mee?",
         "Nee, familie en vrienden doen gratis mee."),
        ("Kunnen vriendjes in Nederland meespelen?",
         "Ja. Je maakt een uitnodiging voor een vriendje zonder Nestmundo. Die ouders maken een gratis account, en de kinderen kunnen samen spelen. Alleen vriendjes die jullie allebei goedkeuren."),
        ("Kan ik het eerst proberen?",
         "Ja, de eerste 14 dagen zijn gratis."),
    ],
    verder=[("spelletjes-zonder-reclame/", "Spelletjes zonder reclame"), ("opa-en-oma-op-afstand/", "Opa en oma op afstand")],
)

PAGINAS["kinderen-van-verschillende-leeftijden/"] = dict(
    lang="nl",
    titel="Eén app voor kinderen van verschillende leeftijden · Nestmundo",
    omschrijving="Een kleuter en een kind van tien in één gezin? In Nestmundo heeft elk kind een eigen plek op het eigen niveau, van plaatjes en voorlezen tot budgetteren.",
    label="Verschillende leeftijden",
    kaart="Een kleuter en een kind van tien? In Nestmundo heeft elk kind een eigen plek, op het eigen niveau.",
    h1="Eén app, voor elk kind in het gezin",
    lead="Een kleuter van vier en een broer van tien. De een kan nog niet lezen, de ander verveelt zich snel. De meeste apps passen maar bij één leeftijd. In Nestmundo heeft elk kind een eigen plek, op het eigen niveau.",
    film=dict(bestand="kinderen-van-verschillende-leeftijden-nl", duur="PT26S", datum="2026-12-11",
              naam="Eén app, voor elk kind",
              uitleg="Kort filmpje met Mila, Teo en Nesto over kinderen van verschillende leeftijden."),
    blokken=[
        dict(h="Elke leeftijd vraagt iets anders", tabel=[
            ("3 tot 5 jaar", "Kleuters kunnen nog niet lezen. Alles met plaatjes en voorgelezen."),
            ("6 tot 7 jaar", "Beginnende lezers. Tellen tot 20 en de eerste woordjes."),
            ("8 tot 9 jaar", "Lezen gaat vlot. Tafels, en geld met centen."),
            ("10 tot 12 jaar", "Budgetteren, wereldkennis en meer uitdaging."),
        ]),
        dict(h="Het niveau past zich vanzelf aan", p=[
            "Binnen elke leeftijd zijn er vijf niveaus. Gaat het goed, dan wordt het moeilijker. Gaat er veel fout, dan wordt het makkelijker. Zo zit elk kind op een niveau dat past.",
        ]),
        dict(h="Elk kind een eigen plek", lijst=[
            "Elk kind heeft een eigen profiel, met eigen stickers en een eigen leerpad.",
            "Jij stelt per kind de speeltijd in.",
            "Broertjes en zusjes kunnen ook samen spelen, ieder op het eigen toestel.",
        ]),
    ],
    wij=dict(h="Zo doet Nestmundo het", lijst=[
        "Eén app voor kinderen van 3 tot 12 jaar.",
        "Elk kind op het eigen niveau, dat zich vanzelf aanpast.",
        "Eén prijs voor het hele gezin.",
    ]),
    vragen=[
        ("Mijn kind kan nog niet lezen. Kan het toch meedoen?",
         "Ja. Voor kleuters is alles met plaatjes, en alles wordt voorgelezen."),
        ("Wat als mijn kind voor of achter loopt?",
         "Het niveau past zich vanzelf aan. Bij de schoolvakken kan je kind ook een andere groep kiezen."),
        ("Kost elk kind apart?",
         "Nee. Het gezinsabonnement is voor 3 kinderen, elk extra kind kost 10 euro per jaar."),
    ],
    verder=[("een-prijs-per-gezin/", "Eén prijs, voor het hele gezin"), ("samen-spelen-met-vriendjes/", "Samen spelen met broertjes, zusjes en vriendjes")],
)


PAGINAS["nie-nummer-aanvragen/"] = dict(
    lang="nl",
    titel="NIE-nummer aanvragen voor het hele gezin: zo werkt het · Nestmundo",
    omschrijving="NIE-nummer aanvragen als je met kinderen naar Spanje verhuist. Wanneer bij het consulaat, wanneer in Spanje, welke papieren je meeneemt en wat er voor kinderen anders is. Stap voor stap uitgelegd.",
    label="NIE-nummer",
    kaart="Wanneer vraag je het aan bij het consulaat, en wanneer in Spanje? Welke papieren neem je mee, en hoe zit het met de kinderen?",
    h1="NIE-nummer aanvragen voor het hele gezin",
    lead="Zonder NIE-nummer kom je in Spanje niet ver: geen huurcontract, geen bankrekening, geen inschrijving op school. Maar waar vraag je het aan, en hoe zit het met de kinderen? Zo werkt het als je met je gezin naar Spanje verhuist.",
    film=None,
    blokken=[
        dict(h="Wat is een NIE-nummer?", p=[
            "NIE staat voor Número de Identidad de Extranjero: je persoonlijke nummer als buitenlander in Spanje. Het lijkt op ons BSN. Je hebt het nodig voor bijna alles wat met geld, wonen of de overheid te maken heeft: een huis huren of kopen, een bankrekening openen, werken, belasting betalen, een auto kopen, en vaak ook om je kind op school in te schrijven.",
            "Elk gezinslid krijgt een eigen NIE-nummer, ook baby's en kinderen. Het nummer blijft je hele leven hetzelfde.",
        ]),
        dict(h="Consulaat of in Spanje: wat geldt voor jullie?", p=[
            "Dit is het belangrijkste om te weten, en hier gaat het vaak mis:",
        ], tabel=[
            ("Je gaat in Spanje wonen", "Dan schrijf je je na aankomst in als EU-burger bij de vreemdelingendienst (Oficina de Extranjería) of de politie in jullie nieuwe woonplaats. Daarbij krijg je automatisch een NIE-nummer, op het Certificado de Registro de Ciudadano de la Unión. Dat moet binnen drie maanden na aankomst."),
            ("Je hebt het nummer nodig vóór de verhuizing", "Bijvoorbeeld omdat je al een huis koopt of een bankrekening wilt openen. Dan kun je een los NIE-nummer aanvragen bij het Spaanse consulaat. Het consulaat in Amsterdam doet dit alleen voor mensen die korter dan drie maanden in Spanje zijn en een duidelijke reden hebben, zoals de koop van een huis."),
            ("Je bent al in Spanje, maar woont er (nog) niet", "Dan vraag je het NIE-nummer aan bij de vreemdelingendienst of het politiebureau, met een afspraak (cita previa)."),
        ], na=[
            "Regels en werkwijzen verschillen per kantoor en veranderen soms. Kijk daarom altijd even op de officiële website, en bel of mail bij twijfel.",
        ], bron=("https://www.exteriores.gob.es/Consulados/amsterdam/nl/ServiciosConsulares/Paginas/Consular/NIE.aspx", "Spaans consulaat-generaal in Amsterdam, NIE")),
        dict(h="Stap voor stap: inschrijven als EU-burger in Spanje", lijst=[
            "Schrijf jullie eerst in bij de gemeente (empadronamiento). Het bewijs daarvan, het certificado de empadronamiento, heb je vaak nodig bij de volgende stappen.",
            "Maak een afspraak (cita previa) bij de vreemdelingendienst of het politiebureau voor het \"Certificado de registro de ciudadano de la UE\". Afspraken zijn in drukke regio's schaars: kijk vaak, ook vroeg in de ochtend.",
            "Vul het formulier EX-18 in, voor elk gezinslid apart. Gebruik het formulier van de officiële website.",
            "Betaal de leges met formulier 790, code 012, bij een Spaanse bank of online. Het gaat om een klein bedrag per persoon.",
            "Neem je paspoort of ID-kaart mee, met een kopie, en bewijs van werk of inkomen in Spanje. Werk je niet in Spanje? Dan moet je laten zien dat je genoeg geld hebt om van te leven en een zorgverzekering hebt.",
            "Op de afspraak krijg je het certificaat met je NIE-nummer meestal meteen mee.",
        ]),
        dict(h="Wat is er anders voor kinderen?", lijst=[
            "Elk kind krijgt een eigen NIE-nummer en een eigen certificaat.",
            "Een ouder vraagt het aan voor het kind en tekent het formulier.",
            "Neem het paspoort of de ID-kaart van je kind mee, en je eigen paspoort of ID-kaart.",
            "Neem een internationaal uittreksel van de geboorteakte mee (meertalig, bij je gemeente aan te vragen). Daarmee laat je zien dat je de ouder bent. Vraag het ruim voor vertrek aan.",
            "Gaat één ouder alleen naar de afspraak? Neem dan voor de zekerheid een getekende toestemming en een kopie van het ID van de andere ouder mee.",
        ]),
        dict(h="Tips die veel gezinnen achteraf hadden willen weten", lijst=[
            "Maak van alles een paar kopieën. Veel kantoren hebben geen kopieerapparaat voor bezoekers.",
            "Ga je alles samen doen? Vraag dan bij het maken van de afspraak of er voor elk gezinslid een eigen afspraak nodig is.",
            "Lukt het niet om een afspraak te krijgen? Een gestor (een soort administratiekantoor) kan het voor je regelen, tegen betaling. In de app vind je bij \"Partners van Nestmundo\" een gestor in jullie regio.",
            "Bewaar het certificaat goed. Het is een A4'tje en geen pasje, maar je hebt het nog vaak nodig.",
        ]),
    ],
    wij=dict(h="Zo helpt Nestmundo", lijst=[
        "In de verhuisgids staan alle stappen op een tijdlijn bij jullie vertrekdatum, met de NIE-aanvraag en de inschrijving bij de gemeente op het goede moment.",
        "Bij elke stap staat uitleg in gewone taal en een link naar de officiële website.",
        "Kom je er niet uit? Stel je vraag aan andere gezinnen die al in Spanje wonen. Zij zien nooit je naam.",
        "Met \"Spaans voor ouders\" heb je de zinnen voor het loket en de afspraak op zak.",
        "Liever hulp bij het papierwerk? Bij \"Partners van Nestmundo\" in de app vind je een gestor, advocaat of accountant in jullie regio, door ons gekozen. Dit zijn betaalde partners, en dat staat er ook bij.",
    ], eerlijk="Dit is uitleg, geen juridisch advies. Voor jullie eigen situatie blijft het slim om het na te vragen bij het kantoor of een gestor."),
    vragen=[
        ("Heeft mijn kind een NIE-nummer nodig?",
         "Ja. Als jullie in Spanje gaan wonen, krijgt elk gezinslid een eigen NIE-nummer, ook kinderen en baby's. Je hebt het onder andere nodig voor de school en de zorg."),
        ("Kan ik het NIE-nummer in Nederland aanvragen?",
         "Alleen als je korter dan drie maanden in Spanje bent en een duidelijke reden hebt, zoals de koop van een huis. Ga je er wonen, dan krijg je het NIE-nummer in Spanje bij je inschrijving als EU-burger."),
        ("Wat kost een NIE-nummer?",
         "Je betaalt leges met formulier 790, code 012. Het gaat om een klein bedrag per persoon, rond de tien euro. Het precieze bedrag staat op het formulier."),
        ("Hoe lang duurt het?",
         "Bij de inschrijving als EU-burger krijg je het certificaat met je NIE-nummer meestal direct mee. Het lastigste is vaak een afspraak krijgen, dus begin daar op tijd mee."),
    ],
    verder=[("emigreren-naar-spanje-met-kinderen/", "Emigreren naar Spanje met kinderen: stap voor stap"), ("wonen-in-spanje-met-kinderen/", "Wonen in Spanje met kinderen"), ("spaans-voor-ouders/", "Spaanse zinnen voor ouders")],
)

PAGINAS["wonen-in-spanje-met-kinderen/"] = dict(
    lang="nl",
    titel="Wonen in Spanje met kinderen: school, taal, ritme en zorg · Nestmundo",
    omschrijving="Wonen in Spanje met kinderen: hoe het Spaanse schoolsysteem werkt, welke taal je kind op school krijgt per regio, de lange zomervakantie, het dagritme en de kinderarts. Praktisch uitgelegd voor Nederlandse gezinnen.",
    label="Wonen in Spanje",
    kaart="Hoe werkt de Spaanse school, welke taal krijgt je kind in welke regio, en hoe ziet een dag eruit?",
    h1="Wonen in Spanje met kinderen: wat is er anders?",
    lead="Zon, ruimte en buiten spelen tot laat in de avond. Maar ook een ander schoolsysteem, soms een tweede taal op school, en een zomervakantie van bijna drie maanden. Dit moet je weten als je met kinderen in Spanje gaat wonen.",
    film=None,
    blokken=[
        dict(h="Het Spaanse schoolsysteem", p=[
            "Kinderen gaan in Spanje naar school in de klas van hun geboortejaar. Alle kinderen die in hetzelfde kalenderjaar zijn geboren, zitten bij elkaar. Een kind dat in december jarig is, is dus altijd een van de jongsten.",
        ], tabel=[
            ("Educación Infantil (3 tot 6 jaar)", "De kleuterschool. Niet verplicht, maar gratis op openbare scholen en bijna alle kinderen gaan. Kinderen beginnen in het jaar dat ze 3 worden."),
            ("Educación Primaria (6 tot 12 jaar)", "De basisschool, zes leerjaren. Verplicht."),
            ("ESO (12 tot 16 jaar)", "Het eerste deel van de middelbare school, vier leerjaren. Ook verplicht."),
            ("Bachillerato of FP (16 tot 18 jaar)", "Voorbereiding op de universiteit, of een beroepsopleiding."),
        ], na=[
            "Je kunt kiezen uit openbare scholen (gratis), concertada-scholen (deels betaald door de overheid, met een kleine eigen bijdrage) en privé- of internationale scholen. Aanmelden voor openbare scholen gaat per regio, met vaste periodes in het voorjaar.",
        ]),
        dict(h="Welke taal krijgt je kind op school?", p=[
            "Dit verschilt sterk per regio, en is voor veel gezinnen een verrassing:",
        ], tabel=[
            ("Andalusië, Madrid, Murcia, de Canarische Eilanden", "Les in het Spaans."),
            ("Catalonië", "Het Catalaans is de belangrijkste voertaal op openbare scholen. Spaans krijgt je kind er ook."),
            ("Valencia en Alicante", "Les in het Spaans en het Valenciaans (een vorm van Catalaans), de verdeling hangt af van de school."),
            ("Balearen (Mallorca, Ibiza)", "Een groot deel van de lessen is in het Catalaans."),
            ("Baskenland, Galicië, Navarra", "Afhankelijk van de school en het gekozen model ook les in het Baskisch of Galicisch."),
        ], na=[
            "Kies je voor een internationale school, dan is de voertaal meestal Engels. Wil je dat je kind snel meedoet in de buurt, dan helpt een lokale school juist enorm.",
        ]),
        dict(h="Het jaar en de dag zien er anders uit", lijst=[
            "De zomervakantie is lang: van ongeveer eind juni tot begin of half september. Veel gemeentes en sportclubs organiseren zomerkampen (campamentos de verano).",
            "Schooltijden verschillen per regio en school. Sommige scholen draaien een doorlopende ochtend tot ongeveer twee uur, andere hebben een lange middagpauze en gaan tot vijf uur.",
            "Er wordt later gegeten. Lunch is de grote maaltijd, rond twee uur. Avondeten is vaak pas na half negen, en kinderen spelen 's avonds nog buiten.",
            "Naast de nationale feestdagen heeft elke regio en elke gemeente eigen feestdagen. Kijk aan het begin van het schooljaar welke vrije dagen jullie school heeft.",
        ]),
        dict(h="Zorg voor je kinderen", lijst=[
            "Kinderen gaan in Spanje niet naar de huisarts, maar naar een kinderarts (pediatra) in het gezondheidscentrum (centro de salud).",
            "Om je in te schrijven bij het centro de salud heb je meestal je inschrijving bij de gemeente (empadronamiento) en een zorgkaart (tarjeta sanitaria) nodig.",
            "Neem het vaccinatieboekje en de medische papieren van je kinderen mee. Het Spaanse vaccinatieschema is iets anders dan het Nederlandse.",
        ]),
        dict(h="De volgorde van de eerste weken", lijst=[
            "Inschrijven bij de gemeente (empadronamiento): de basis voor bijna alles.",
            "Inschrijven als EU-burger, waarbij elk gezinslid een NIE-nummer krijgt.",
            "De school afronden: inschrijving, uniform en boeken.",
            "Zorgkaart en kinderarts regelen.",
            "Een Spaanse bankrekening openen.",
        ]),
    ],
    wij=dict(h="Zo helpt Nestmundo", lijst=[
        "De verhuisgids zet al deze stappen op een tijdlijn bij jullie vertrekdatum, met de officiële links erbij.",
        "Je kind oefent elke dag een beetje Spaans (en zo nodig Engels), en houdt ondertussen zijn Nederlands en de Nederlandse schoolstof bij.",
        "Op het prikbord per land stel je vragen aan andere gezinnen in Spanje, en vind je uitjes in de buurt.",
        "Hulp nodig van een gestor, advocaat of accountant? Bij \"Partners van Nestmundo\" in de app vind je er een in jullie regio, door ons gekozen. Dit zijn betaalde partners, en dat staat er ook bij.",
        "Opa, oma en vrienden in Nederland blijven dichtbij: ze lezen voor in hun eigen stem en spelen samen een spelletje.",
    ], eerlijk="Elke regio, gemeente en school doet dingen net anders. Gebruik deze pagina als overzicht, en check de details altijd bij de school of de gemeente."),
    vragen=[
        ("Op welke leeftijd gaan kinderen in Spanje naar school?",
         "De kleuterschool (Educación Infantil) begint in het jaar dat een kind 3 wordt. Die is niet verplicht, maar bijna alle kinderen gaan. Vanaf 6 jaar is school verplicht."),
        ("Moet mijn kind Catalaans leren?",
         "Alleen als jullie in Catalonië, Valencia of op de Balearen gaan wonen en je kind naar een lokale school gaat. Daar is het Catalaans (of Valenciaans) een belangrijke voertaal. Kinderen pikken het meestal sneller op dan ouders verwachten."),
        ("Hoe lang is de zomervakantie in Spanje?",
         "Ongeveer elf weken: van eind juni tot begin of half september. De precieze data verschillen per regio."),
        ("Mijn kind spreekt nog geen Spaans. Is dat een probleem?",
         "Jonge kinderen leren een nieuwe taal vaak in een paar maanden. Het helpt als ze voor vertrek al wat woorden kennen, en als je thuis ook Nederlands blijft spreken. Veel scholen bieden extra taalsteun voor nieuwkomers."),
    ],
    verder=[("nie-nummer-aanvragen/", "NIE-nummer aanvragen voor het hele gezin"), ("kind-naar-spaanse-school/", "Je kind naar een Spaanse school"), ("nederlands-blijven-spreken/", "Nederlands blijven spreken in het buitenland")],
)


def bouw(g):
    e, T, SITE = g["e"], g["T"], g["SITE"]
    LOGO, LOGO_LICHT, PRIVACY = g["LOGO"], g["LOGO_LICHT"], g["PRIVACY"]
    uit = {}
    pag = dict(PAGINAS)
    for lang, o in OVERZICHT.items():
        kaarten = [(u, x) for u, x in PAGINAS.items() if x["lang"] == lang and x.get("kaart")]
        pag[o["pad"]] = dict(lang=lang, titel=o["titel"], omschrijving=o["lead"], label=o["label"], h1=o["h1"], lead=o["lead"],
                             film=None, blokken=[], wij=None, vragen=[], verder=[], kaarten=kaarten)
    for pad, d in pag.items():
        lang = d["lang"]
        t = T[lang]
        p = "../" * pad.count("/")
        home = p or "./"
        m = t["menu"]

        film_html, ld = "", []
        if d["film"]:
            f = d["film"]
            film_html = (
                f'<section class="sectie kort film-sectie"><div class="wrap smal"><figure class="film reveal">'
                f'<video controls preload="none" playsinline aria-label="{e(f["uitleg"])}" poster="{p}assets/film/{f["bestand"]}.webp" width="1280" height="720">'
                f'<source src="{p}assets/film/{f["bestand"]}.mp4" type="video/mp4">'
                f'<track kind="captions" src="{p}assets/film/{f["bestand"]}.vtt" srclang="{lang}" label="Nederlands" default>'
                f'</video></figure></div></section>')
            ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": f["naam"],
                       "description": f["uitleg"], "thumbnailUrl": f'{SITE}assets/film/{f["bestand"]}.webp',
                       "uploadDate": f["datum"], "duration": f["duur"], "contentUrl": f'{SITE}assets/film/{f["bestand"]}.mp4',
                       "inLanguage": lang})
        ld += d.get("ld", [])
        if d["vragen"]:
          ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": v, "acceptedAnswer": {"@type": "Answer", "text": a}} for v, a in d["vragen"]]})

        blokken = ""
        for b in d["blokken"]:
            inhoud = "".join(f'<p class="zacht">{e(x)}</p>' for x in b.get("p", []))
            inhoud += b.get("html", "")
            if b.get("tabel"):
                inhoud += ('<div class="ptabel leeftijd">' + "".join(
                    f'<div class="prow"><h3>{e(a)}</h3><div>{e(c)}</div></div>' for a, c in b["tabel"]) + "</div>")
            if b.get("lijst"):
                inhoud += '<ul class="vinkjes">' + "".join(f"<li>{e(x)}</li>" for x in b["lijst"]) + "</ul>"
            inhoud += "".join(f'<p class="zacht">{e(x)}</p>' for x in b.get("na", []))
            if b.get("bron"):
                inhoud += f'<p class="zacht klein">Bron: <a href="{b["bron"][0]}" rel="noopener">{e(b["bron"][1])}</a></p>'
            blokken += f'<div class="pblok reveal"><h2>{e(b["h"])}</h2>{inhoud}</div>'

        w = d["wij"]
        wij = (f'<div class="pblok groen reveal"><h2>{e(w["h"])}</h2><ul class="vinkjes">'
               + "".join(f"<li>{e(x)}</li>" for x in w["lijst"]) + "</ul>"
               + (f'<p class="eerlijk">{e(w["eerlijk"])}</p>' if w.get("eerlijk") else "") + "</div>") if w else ""
        if d.get("kaarten"):
            blokken = '<div class="vskaarten zorgkaarten">' + "".join(
                f'<a class="vskaart reveal" href="{p}{u}">'
                + (f'<img src="{p}assets/film/{x["film"]["bestand"]}.webp" alt="" width="1280" height="720" loading="lazy">' if x["film"] else "")
                + f'<span class="pill">{e(x["label"])}{" · met filmpje" if x["film"] else ""}</span><b>{e(x["h1"])}</b>'
                f'<span class="zacht">{e(x["kaart"])}</span><span class="pijl-link">Lees verder →</span></a>'
                for u, x in d["kaarten"]) + "</div>"
        vragen = "".join(f'<details class="vraag reveal"><summary>{e(v)}</summary><p class="zacht">{e(a)}</p></details>'
                         for v, a in d["vragen"])
        verder = "".join(f'<a class="vskaart reveal" href="{p}{u}"><b>{e(n)}</b><span class="pijl-link">Lees verder →</span></a>'
                         for u, n in d["verder"])
        vragen_sectie = (f'<section class="sectie kort"><div class="wrap smal"><div class="kop mid reveal"><h2>Veelgestelde vragen</h2></div>{vragen}</div></section>'
                         if d["vragen"] else "")
        verder_sectie = (f'<section class="sectie kort"><div class="wrap smal"><div class="kop mid reveal"><h2>Meer voor ouders</h2></div>'
                         f'<div class="vskaarten">{verder}<a class="vskaart reveal" href="{p}vergelijken/"><b>Nestmundo eerlijk vergeleken</b>'
                         f'<span class="zacht">Met Duolingo, Squla, ANTON en meer</span><span class="pijl-link">Vergelijken →</span></a></div></div></section>'
                         if d["verder"] else "")
        talen = "".join(f'<a href="{p}{u}" hreflang="{l}" lang="{l}"{" aria-current=page" if l == lang else ""}>{l.upper()}</a>'
                        for l, u in (("nl", pad), ("en", "en/"), ("es", "es/"), ("de", "de/")))
        ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)

        uit[pad + "index.html"] = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(d["titel"])}</title>
<meta name="description" content="{e(d["omschrijving"])}">
<link rel="canonical" href="{SITE}{pad}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{pad}">
<meta property="og:title" content="{e(d["titel"])}">
<meta property="og:description" content="{e(d["omschrijving"])}">
<meta property="og:image" content="{SITE}{"assets/film/" + d["film"]["bestand"] + ".webp" if d["film"] else "assets/foto/cover.webp"}">
<meta property="og:url" content="{SITE}{pad}">
<meta name="theme-color" content="#fffaf5">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.bunny.net/css?family=inter:400,500,600,700,800&display=swap">
<link rel="stylesheet" href="{p}assets/site.css">{f'{chr(10)}<link rel="stylesheet" href="{p}assets/oefenen.css">' if d.get("spel") else ""}
<script>document.documentElement.classList.add('js')</script>
{ld_html}
</head>
<body class="vergelijk zorgpagina">
<header class="top"><div class="balk">
<a class="logo" href="{home}">{LOGO_LICHT}</a>
<nav class="menu"><a href="{home}#functies">{e(m[0])}</a>{menu_link(lang, p, True)}<a href="{home}#prijzen">{e(m[1])}</a><a href="{p}vergelijken/">Vergelijken</a></nav>
<div class="talen">{talen}</div>
<a class="btn klein-btn" href="{home}#aanmelden">{e(t["cta"])}</a>
</div></header>
<main id="inhoud">
<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(d["label"])}</span>
<h1>{e(d["h1"])}</h1>
<p class="lead">{e(d["lead"])}</p>
</div></div></section>{(chr(10) + d["spel"]) if d.get("spel") else ""}
{film_html}
<section class="sectie kort"><div class="wrap smal">
{blokken}
{wij}
</div></section>
{vragen_sectie}
{verder_sectie}
<section class="sectie kort"><div class="wrap smal"><div class="pblok groen reveal mid-tekst">
<h2>Benieuwd hoe Nestmundo voor jullie werkt?</h2><p class="zacht">Probeer het straks 14 dagen gratis, of word een van de eerste 250 founder-gezinnen.</p>
<a class="btn groot" href="{home}#aanmelden">{e(t["cta"])}</a>
</div></div></section>
</main>
<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · <a href="{p}" hreflang="nl">Nederlands</a> · <a href="{p}en/" hreflang="en">English</a> · <a href="{p}es/" hreflang="es">Español</a> · <a href="{p}de/" hreflang="de">Deutsch</a> · <a href="{p}privacy/">{e(PRIVACY[lang]["menu"])}</a></span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>
<script src="{p}assets/effecten.js"></script>{f'{chr(10)}<script src="{p}assets/oefenen.js" defer></script>' if d.get("spel") else ""}
</body>
</html>
"""
    return uit


# Gratis oefenpagina's (tafels, topografie, vlaggen, hoofdsteden): zie oefenen.py
import oefenen as _oefenen
PAGINAS.update(_oefenen.PAGINAS)
