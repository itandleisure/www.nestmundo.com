"""Maakt index.html (NL), en/index.html, es/index.html en de/index.html uit de teksten hieronder.
Duits: bouw.py vertaalt de Engelse teksten met tools/duits.py.

Gebruik: python3 tools/bouw.py   (vanuit de hoofdmap van de repository)
De website zelf heeft geen bouwstap nodig: de gemaakte HTML-bestanden staan gewoon in de repository.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

T = {}

T["nl"] = dict(
    pad="", titel="Nestmundo · de gezinsapp voor emigreren met kinderen",
    omschrijving="Je kind leert spelenderwijs de nieuwe taal en verdient er speeltijd mee. Zonder reclame, ook zonder internet, en jij houdt de regie. Met hulp bij de verhuizing en familie dichtbij. Word een van de eerste 250 founder-gezinnen.",
    menu=["Wat het doet", "Prijzen", "Aanmelden"],
    hero_label="Van Nederland naar Spanje",
    hero_h1="Je kind leert de nieuwe taal. En verdient er speeltijd mee.",
    hero_lead="Nestmundo is de gezinsapp voor emigreren met kinderen. Je kind leert spelenderwijs de taal van jullie nieuwe land, en een vol stickerboek levert extra speeltijd op. Zonder reclame, ook zonder internet, en jij houdt de regie. Hulp bij de verhuizing en bellen met opa en oma zitten er gewoon bij.",
    chips=["Leren levert speeltijd op", "Zonder reclame, ook offline", "14 dagen gratis"],
    cta="Word founder-gezin", cta2="Bekijk wat het doet",
    hero_alt="Gezin met kinderen bij een tablet",
    zorgen_label="Herken je dit?",
    zorgen_h2="Emigreren met kinderen is een avontuur. En een stapel zorgen tegelijk.",
    zorgen=[
        ("Mijn kind verstaat de juf niet.", "Al voor vertrek leren, met beloning, in twee talen."),
        ("Ik weet niet wat hij allemaal ziet op die tablet.", "Alleen kanalen en spelletjes die jij goedkeurt."),
        ("Elke dertig seconden een reclame, en dan: koop 500 diamanten.", "Ruim 60 spelletjes zonder reclame en zonder aankopen."),
        ("Opa en oma missen alles.", "Videobellen, samen spelen en voorlezen, zonder wachtwoord."),
        ("We kennen hier nog niemand.", "Prikbord, uitjes en een gids van aanbevolen bedrijven."),
        ("Wat moet ik nu weer regelen?", "Een stappenplan op een tijdlijn, van uitschrijven tot inschrijven in je nieuwe land."),
        ("Ik versta zelf de huisarts niet.", "Vertaalzinnen voor de huisarts, de school en de gemeente, ook voorgelezen."),
        ("Ik wil de taal ook zelf leren.", "Lessen voor ouders in dezelfde app, en een taalcoach als je wilt."),
        ("Straks spreekt mijn kind geen Nederlands meer.", "De eigen taal blijven oefenen op schoolniveau, ook in het buitenland."),
    ],
    feats=[
        dict(label="Grip op wat je kind ziet", h="Jij bepaalt wat je kind ziet, en hoe lang",
             p="Op YouTube en in gewone apps bepaalt een algoritme wat je kind daarna ziet. In Nestmundo niet.",
             li=["Jij kiest per kind de YouTube-kanalen en de spelletjes.",
                 "Geen zoekbalk en geen eindeloze aanbevelingen.",
                 "Een speeltijdklok per kind, per onderdeel. Jij stelt zelf in hoeveel speeltijd er per dag is, bijvoorbeeld voor filmpjes of spelletjes. Is de tijd op, dan stopt het spel.",
                 "Extra minuten geven kan altijd: op je eigen telefoon, of op de tablet met je ouderpincode. Dat werkt ook zonder internet, bijvoorbeeld in het vliegtuig.",
                 "Zet de tablet vast als je wilt: alleen Nestmundo, of Nestmundo met een paar andere apps die jij kiest. Dat regel je in de instellingen van de tablet zelf, en wij leggen uit hoe. Hoeft niet: zonder vastzetten werkt alles ook."],
             foto="schermtijd", scherm="kind-home", staand=False, alt="Kind met tablet op de bank", salt="Kinderscherm met speeltijdklok",
             meer=("schermtijd/", "Hoeveel schermtijd is genoeg?")),
        dict(label="Spelletjes zonder reclame", h="Spelletjes zonder reclame. Echt waar.",
             p="Geen reclames, geen knoppen om iets te kopen en geen spelletjes die stoppen tot je betaalt. Je kind speelt gewoon.",
             li=["Ruim 60 spelletjes: memory, tekenen, sorteren, rekenen en het 3D-racespel Turbosprint.",
                 "Samen spelen: online tegen vriendjes, ook als die in Nederland wonen. Alleen met vriendjes die beide ouders goedkeuren, zonder chat.",
                 "Elke maand komen er nieuwe bij.",
                 "Alles werkt offline: in de auto, in het vliegtuig en zonder wifi.",
                 "Je betaalt één abonnement per gezin. Daar verdienen we ons geld mee, niet aan je kind."],
             eerlijk="Eerlijk is eerlijk: filmpjes spelen af in de speler van YouTube. Nestmundo toont zelf nooit reclame, maar YouTube kan dat in zijn speler wel doen.",
             foto=None, scherm="games", staand=False, alt="", salt="Overzicht van spelletjes in Nestmundo",
             meer=("spelletjes-zonder-reclame/", "Bekijk het filmpje over reclame in spelletjes")),
        dict(label="Leren levert speeltijd op", h="Je kind leert de nieuwe taal, en verdient er speeltijd mee",
             p="De eerste maanden op een Spaanse school zijn zwaar. Tegelijk wil je dat het Nederlands op peil blijft, voor opa en oma en voor als jullie ooit teruggaan.",
             li=["Spaans, Nederlands, rekenen, aardrijkskunde, topografie, geschiedenis en natuur en techniek, op het niveau van de Nederlandse groepen én de Spaanse cursos.",
                 "Uitleg in beide talen, ook voorgelezen.",
                 "Elk goed antwoord is een ster, tien sterren zijn een sticker en een vol stickerboek geeft extra speeltijd. Jij kiest hoeveel. Leren loont dus echt.",
                 "Werkt zonder internet: in de auto, in het vliegtuig en op de camping. Het niveau past zich vanzelf aan je kind aan.",
                 "Begin al voor vertrek. Ook voor ouders: de zinnen voor de huisarts, het schoolplein en de gemeente."],
             foto="taal", scherm="leren-sommen", staand=False, alt="Kind leert met tablet aan tafel", salt="Topografie per groep, met mascotte Nesto",
             meer=("nederlands-blijven-spreken/", "Hoe houd je het Nederlands op peil?")),
        dict(label="Bellen met familie en vrienden", h="Familie en vrienden blijven erbij, ook op 2.000 kilometer",
             p="Denk aan opa Piet en oma Ans, oom Kees of tante Karin. Een app met e-mailadres en wachtwoord is voor velen van hen een drempel. En videobellen met een vijfjarige duurt meestal precies twee minuten.",
             li=["Uitnodigen via WhatsApp, e-mail, sms of QR-code. Geen wachtwoord nodig.",
                 "Videobellen en tegelijk samen spelen, gewoon in je abonnement.",
                 "Alleen met jullie gezin, nooit opgenomen, via Europese servers.",
                 "Opa, oma en wie je verder uitnodigt zien wat de kinderen leren en sturen een duim: knap!"],
             foto="opaoma", scherm="bellen-spelen", staand=False, alt="Grootouders aan het videobellen", salt="Videobellen en samen spelen"),
        dict(label='Voorlezen door familie', h='Opa, oma of tante Karin lezen voor, ook van 2.000 kilometer ver',
             p='Een verhaaltje voor het slapen gaan, in de stem van opa of oma. Juist dat mis je als je ver weg woont.',
             li=['Prentenboeken met eigen, nieuwe verhalen, gewoon in de app. Ook avonturen met Mila, Teo en Kiko, voor elke leeftijd.', 'Opa en oma, een oom of tante, of papa en mama, spreken een boek in, of een eigen verhaal, via een link in WhatsApp. Geen account of wachtwoord nodig.', 'Je kind luistert naar de stem van opa of oma en bladert mee door het boek.', 'De opnames blijven privé, alleen binnen jullie gezin. Je verwijdert ze met één tik.', "Bewaar een boek in oma's stem als geluidsbestand, om voor altijd te houden."],
             foto=None, scherm=None, staand=False, alt='', salt="", mock={'titel': 'Het grote verhuisavontuur', 'door': 'Voorgelezen door oma Ans', 'link': 'Link via WhatsApp', 'prive': 'Alleen voor jullie gezin', 'bewaar': 'Bewaren als geluidsbestand'}),
        dict(label="Prikbord, uitjes en gids", h="Je weg vinden en nieuwe gezinnen leren kennen",
             p="In een nieuw land begin je sociaal bij nul. Facebookgroepen zijn druk en rommelig, en Google toont vooral toeristische plekken.",
             li=["Een prikbord per land, voor Spanje, Nederland, Duitsland en Engeland: een hulpvraag, een tip, samen iets doen, of spullen te geef, te koop of te leen.",
                 "De uitjeskaart: speeltuinen, zwembaden, stranden en restaurants met speelhoek, getipt door andere ouders.",
                 "Een gids met gestorías, artsen en makelaars, aanbevolen door gezinnen. Aanbevelingen zijn nooit te koop.",
                 "Jij bepaalt wie je nummer ziet. Kinderen chatten nooit."],
             foto="uitjes", scherm="prikbord", staand=True, alt="Gezin op het strand", salt="Het prikbord"),
        dict(label="Structuur", h="Een vast ritme in een nieuw huis",
             p="Na een verhuizing is alles anders. Kinderen hebben juist dan houvast nodig.",
             li=["Klusjes met grote plaatjes, ook voor kinderen die nog niet lezen.",
                 "Je kind vinkt af, jij keurt goed, en dan volgt een feestje op het scherm.",
                 "Beloning in zakgeld of speeltijd, met een spaarpotje.",
                 "Inloggen met een plaatjescode, dus ook de jongste kan zelf aan de slag."],
             foto="klusjes", scherm="klusjes", staand=False, alt="Kind helpt met de tafel dekken", salt="Klusjes met plaatjes"),
    ],
    cijfers=[("60+", "spelletjes"), ("0", "reclames"), ("0", "aankopen in de app"), ("100%", "offline speelbaar")],
    reis_label="De hele reis", reis_h2="Eén app voor het hele gezin, van het eerste plan tot twee jaar na aankomst",
    fases=[("Voor vertrek", "Verhuisgids met tijdlijn: land en regio kiezen, verblijfspapieren (zoals het NIE-nummer in Spanje), school aanmelden, uitschrijven bij de gemeente. De kinderen beginnen alvast met de nieuwe taal."),
           ("De eerste maanden", "Empadronamiento, huisarts en bank. De uitjeskaart en de eerste koffieafspraak met andere gezinnen."),
           ("Jaar 1 en 2", "De taal blijft groeien, nieuwe vrienden, opa en oma op bezoek. Belastingaangifte in twee landen op een rij.")],
    ook="Ook als je niet verhuist werkt Nestmundo voor elk gezin: spelletjes zonder reclame, zelf bepalen wat je kind ziet, leren voor speeltijd en bellen met familie en vrienden. De verhuishulp zet je alleen aan als je emigreert.",
    prijs_label="Wat het kost", prijs_h2="Eén abonnement per gezin, alles erin",
    prijs_sub="Eén gezin is 2 ouders en 3 kinderen. Elk abonnement hieronder geldt voor het hele gezin, niet per persoon. Familie en vrienden tellen niet mee.",
    plannen=[
        dict(naam="Per jaar", prijs="€79", per="/jaar", tekst="Voor het hele gezin. Komt neer op €6,58 per maand.", uit=False),
        dict(naam="Founder-gezin", prijs="€49", per="/jaar", tekst="Voor het hele gezin, alleen voor de eerste 250 gezinnen: €49 per jaar, 3 jaar lang vast. Plus een jaar cadeau voor een bevriend gezin, en meestemmen over nieuwe functies.", uit=True, tag="Eerste 250 gezinnen"),
        dict(naam="Per maand", prijs="€8", per="/maand", tekst="Voor het hele gezin. Maandelijks opzegbaar.", uit=False),
    ],
    plan_knop="Aanmelden", plan_knop_founder="Word founder-gezin",
    prijs_noot="<strong>Eerst 14 dagen alles gratis, je betaalt niets vooraf.</strong> Extra kind: €10 per jaar of €2 per maand. Videobellen zit erbij, tot 5 uur video per maand; daarboven gaat het gesprek door met alleen geluid. Alle prijzen zijn inclusief btw en onder voorbehoud.",
    beloftes_h2="Onze beloftes",
    beloftes=[("Zo weinig mogelijk gegevens", "Je e-mailadres, en je mobiele nummer alleen als je dat zelf invult. Geen adres."),
              ("Geen reclame van ons", "Nestmundo toont nooit reclame en heeft geen aankopen in de app."),
              ("Kinderen chatten nooit", "Alleen vaste berichtjes met vriendjes die beide ouders hebben goedgekeurd."),
              ("Jij houdt de regie", "Per kind instellen wat mag, hoe lang en met wie.")],
    form_label="Aanmelden",
    form_h2="Word een van de eerste 250 founder-gezinnen",
    form_p="Nestmundo begint met gezinnen die van Nederland naar Spanje verhuizen. Meld je aan, dan hoor je als eerste wanneer je kunt beginnen. Aanmelden is gratis en zit je nergens aan vast.",
    form_punten=["Founder-gezinnen betalen 3 jaar lang €49 per jaar", "Een jaar cadeau voor een bevriend gezin", "Meestemmen over nieuwe functies"],
    f_soort="Waarvoor meld je je aan?",
    f_founder="Founder-gezin", f_founder_uitleg="Ik wil een van de eerste 250 zijn",
    f_wacht="Wachtlijst", f_wacht_uitleg="Laat me weten wanneer het kan",
    f_voornaam="Voornaam (mag leeg)", f_email="E-mailadres",
    f_plan="Wat past bij jullie?",
    f_plan_opties=[("", "Kies…"), ("binnen-6-maanden", "We verhuizen binnen 6 maanden"), ("6-12-maanden", "We verhuizen over 6 tot 12 maanden"), ("later", "We verhuizen later"), ("al-verhuisd", "We wonen al in het buitenland"), ("niet-verhuizen", "We verhuizen niet, maar willen de app wel")],
    f_regio="Welk land? (mag leeg)",
    f_regio_opties=[("", "Weet ik nog niet"), ("Spanje", "Spanje"), ("Portugal", "Portugal"), ("Frankrijk", "Frankrijk"), ("Duitsland", "Duitsland"), ("Italië", "Italië"), ("Nederland", "Nederland"), ("België", "België"), ("Anders", "Ander land")],
    f_kinderen="Aantal kinderen", f_kinderen_opties=[("", "Kies…"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4 of meer"), ("0", "Geen")],
    f_ok="Ja, Nestmundo mag me mailen over de start. Afmelden kan altijd.",
    f_knop="Aanmelden",
    f_privacy="We gebruiken je gegevens alleen om je te laten weten wanneer Nestmundo start. We delen ze met niemand. Opgeslagen in de EU.",
    t_ok="Gelukt! Je staat op de lijst. We laten het je weten zodra je kunt beginnen.",
    t_dubbel="Dit e-mailadres staat al op de lijst. Tot snel!",
    t_fout="Dat lukte niet. Probeer het straks nog eens.",
    t_niet="Aanmelden is binnenkort mogelijk. Kom over een paar dagen terug.",
    voet="Nestmundo is in ontwikkeling. De schermen zijn voorbeelden. Prijzen onder voorbehoud. Nestmundo geeft geen juridisch of fiscaal advies. Apple, iPad, Android, WhatsApp en YouTube zijn merken van hun eigenaren.",
)

T["en"] = dict(
    pad="../", titel="Nestmundo · the family app for moving abroad with children",
    omschrijving="Your child learns the new language through play and earns play time with it. No ads, works offline, and you stay in charge. With help for the move and family close by. Become one of the first 250 founder families.",
    menu=["What it does", "Pricing", "Sign up"],
    hero_label="From the UK to Spain",
    hero_h1="Your child learns the new language. And earns play time with it.",
    hero_lead="Nestmundo is the family app for moving abroad with children. Your child learns the language of your new country through play, and a full sticker book earns extra play time. No ads, works without internet, and you stay in charge. Help with the move and calls with the grandparents are included too.",
    chips=["Learning earns play time", "No ads, works offline", "14 days free"],
    cta="Become a founder family", cta2="See what it does",
    hero_alt="Family with children around a tablet",
    zorgen_label="Sound familiar?",
    zorgen_h2="Moving abroad with children is an adventure. And a pile of worries at once.",
    zorgen=[
        ("My child can't understand the teacher.", "Start learning before you leave, with rewards, in two languages."),
        ("I don't really know what he watches on that tablet.", "Only channels and games you approve."),
        ("An ad every thirty seconds, then: buy 500 diamonds.", "Over 60 games without ads and without purchases."),
        ("Grandma and grandpa miss everything.", "Video calls, playing together and bedtime stories, no password needed."),
        ("We don't know anyone here yet.", "Notice board, outings and a guide to recommended businesses."),
        ("What do I need to sort out next?", "A step-by-step plan on a timeline, from deregistering to registering in your new country."),
        ("I can't even understand the doctor myself.", 'Ready-made phrases for the doctor, the school and the town hall, also read aloud.'),
        ("I want to learn the language too.", "Lessons for parents in the same app, and a language coach if you like."),
        ("Soon my child won't speak our own language anymore.", 'Keep practising your own language at school level, even abroad.'),
    ],
    feats=[
        dict(label="Control over what your child sees", h="You decide what your child sees, and for how long",
             p="On YouTube and regular apps, an algorithm decides what your child sees next. Not in Nestmundo.",
             li=["Choose the YouTube channels and games per child.",
                 "No search bar and no endless recommendations.",
                 "A play-time clock per child, per section. You decide how much play time there is each day, for videos or games for example. When time is up, the game stops.",
                 "You can always give extra minutes: on your own phone, or on the tablet with your parent PIN. That works without internet too, for example on a plane.",
                 "Lock the tablet if you like: only Nestmundo, or Nestmundo plus a few other apps you choose. You set this up in the tablet's own settings, and we show you how. It's optional: everything works without it too."],
             foto="schermtijd", scherm="kind-home", staand=False, alt="Child with tablet on the sofa", salt="Child screen with play-time clock"),
        dict(label="Games without ads", h="Games without ads. Really.",
             p="No ads, no buy buttons, and no games that stop until you pay. Your child just plays.",
             li=["Over 60 games: memory, drawing, sorting, maths and the 3D racing game Turbosprint.",
                 "New games every month.",
                 "Everything works offline: in the car, on the plane, without wifi.",
                 "You pay one subscription per family. That is how we earn our money, not from your child."],
             eerlijk="To be fair: videos play in YouTube's own player. Nestmundo never shows ads itself, but YouTube may in its player.",
             foto=None, scherm="games", staand=False, alt="", salt="Games overview in Nestmundo"),
        dict(label="Learning earns play time", h="Your child learns the new language, and earns play time with it",
             p="The first months at a Spanish school are hard. At the same time you want their own language to stay strong.",
             li=["Spanish and your own language, maths, geography, map skills, history, and nature and technology, for every school year.",
                 "Explanations in both languages, also read aloud.",
                 "Every right answer is a star, ten stars make a sticker and a full sticker book earns extra play time. You choose how much.",
                 "Works without internet: in the car, on the plane or at the campsite. The level adapts to your child by itself.",
                 "Start before you leave. Parents get useful phrases too."],
             foto="taal", scherm="leren-sommen", staand=False, alt="Child learning with a tablet", salt="Topography per school year, with mascot Nesto"),
        dict(label="Calls with family and friends", h="Family and friends stay involved, even 2,000 kilometres away",
             p="Think of grandpa Pete and grandma Ann, uncle Kees or aunt Karin. An app with an email address and password is a hurdle for many of them.",
             li=["Invite them via WhatsApp, email, text or QR code. No password needed.",
                 "Video calls while playing games together, included in your subscription.",
                 "Only with your family, never recorded, via European servers.",
                 "They see what the grandchildren learn and can send a thumbs-up."],
             foto="opaoma", scherm="bellen-spelen", staand=False, alt="Grandparents on a video call", salt="Video call and playing together"),
        dict(label='Read aloud by family', h='Grandma, grandpa or aunt Karin read bedtime stories, even 2,000 kilometres away',
             p="A bedtime story in grandma's or grandpa's voice. That is exactly what you miss when you live far away.",
             li=['Picture books with their own new stories, right in the app. Also adventures with Mila, Teo and Kiko, for every age.', 'Grandparents, or mum and dad, record a book, or a story of their own, through a link in WhatsApp. No account or password needed.', "Your child listens to grandma's or grandpa's voice and turns the pages along.", 'Recordings stay private, only within your family. Delete them with one tap.', "Save a book in grandma's voice as an audio file, to keep forever."],
             foto=None, scherm=None, staand=False, alt='', salt="", mock={'titel': 'The big moving adventure', 'door': 'Read by grandma Ans', 'link': 'Link via WhatsApp', 'prive': 'Only for your family', 'bewaar': 'Save as audio file'}),
        dict(label="Notice board, outings and guide", h="Find your way and meet other families",
             p="In a new country you start from zero socially.",
             li=["A notice board per country, for Spain, the Netherlands, Germany and England: ask for help, share a tip, do something together, or give away, sell or lend things.",
                 "The outings map: playgrounds, pools, beaches and restaurants with a play area, tipped by other parents.",
                 "A guide to gestorías, doctors and estate agents recommended by families. Recommendations are never for sale.",
                 "You decide who sees your number. Children never chat."],
             foto="uitjes", scherm="prikbord", staand=True, alt="Family at the beach", salt="The notice board"),
        dict(label="Routine", h="A steady rhythm in a new home",
             p="After a move everything is different. That is exactly when children need something to hold on to.",
             li=["Chores with big pictures, also for children who can't read yet.",
                 "Your child ticks it off, you approve, and a little party follows on screen.",
                 "Rewards in pocket money or play time.",
                 "Log in with a picture code, so even the youngest can start on their own."],
             foto="klusjes", scherm="klusjes", staand=False, alt="Child helping set the table", salt="Chores with pictures"),
    ],
    cijfers=[("60+", "games"), ("0", "ads"), ("0", "in-app purchases"), ("100%", "playable offline")],
    reis_label="The whole journey", reis_h2="One app for the whole family, from the first plan to two years after arrival",
    fases=[("Before you leave", "A moving guide on a timeline: choose a country and region, residence papers (such as the NIE number in Spain), school registration. The children start with the new language."),
           ("The first months", "Town hall registration, GP and bank. The outings map and the first coffee with other families."),
           ("Years 1 and 2", "The language keeps growing, new friends, grandparents visiting. Taxes in two countries explained.")],
    ook="Not moving? Nestmundo works for every family: games without ads, control over what your child sees, learning for play time and calls with family and friends. You only switch on the moving guide if you emigrate.",
    prijs_label="Pricing", prijs_h2="One subscription per family, everything included",
    prijs_sub="A family is 2 parents and 3 children. Each plan below covers the whole family, not one person. Family and friends are free.",
    plannen=[
        dict(naam="Yearly", prijs="€79", per="/year", tekst="For the whole family. That is €6.58 a month.", uit=False),
        dict(naam="Founder family", prijs="€49", per="/year", tekst="For the whole family, only for the first 250 families: €49 a year, fixed for 3 years. Plus a free year for a friend's family, and a vote on new features.", uit=True, tag="First 250 families"),
        dict(naam="Monthly", prijs="€8", per="/month", tekst="For the whole family. Cancel any month.", uit=False),
    ],
    plan_knop="Sign up", plan_knop_founder="Become a founder family",
    prijs_noot="<strong>Try everything free for 14 days, nothing to pay up front.</strong> Extra child: €10 a year or €2 a month. Video calls included, up to 5 hours of video a month; beyond that the call continues with audio only. All prices include VAT and are subject to change.",
    beloftes_h2="Our promises",
    beloftes=[("As little data as possible", "Your email address, and your phone number only if you add it. No address."),
              ("No ads from us", "Nestmundo never shows ads and has no in-app purchases."),
              ("Children never chat", "Only fixed messages with friends approved by both sets of parents."),
              ("You stay in control", "Set per child what is allowed, for how long and with whom.")],
    form_label="Sign up",
    form_h2="Become one of the first 250 founder families",
    form_p="Nestmundo starts with families moving to Spain from the UK, the Netherlands and Germany. Sign up and you will be the first to know when you can start. Signing up is free and without obligation.",
    form_punten=["Founder families pay €49 a year for 3 years", "A free year for a friend's family", "A vote on new features"],
    f_soort="What are you signing up for?",
    f_founder="Founder family", f_founder_uitleg="I want to be one of the first 250",
    f_wacht="Waiting list", f_wacht_uitleg="Let me know when it's ready",
    f_voornaam="First name (optional)", f_email="Email address",
    f_plan="What fits your family?",
    f_plan_opties=[("", "Choose…"), ("binnen-6-maanden", "Moving within 6 months"), ("6-12-maanden", "Moving in 6 to 12 months"), ("later", "Moving later"), ("al-verhuisd", "We already live abroad"), ("niet-verhuizen", "We're not moving, but want the app")],
    f_regio="Which country? (optional)",
    f_regio_opties=[("", "Not sure yet"), ("Spanje", "Spain"), ("Portugal", "Portugal"), ("Frankrijk", "France"), ("Duitsland", "Germany"), ("Italië", "Italy"), ("Nederland", "Netherlands"), ("België", "Belgium"), ("Anders", "Another country")],
    f_kinderen="Number of children", f_kinderen_opties=[("", "Choose…"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4 or more"), ("0", "None")],
    f_ok="Yes, Nestmundo may email me about the launch. I can unsubscribe at any time.",
    f_knop="Sign up",
    f_privacy="We only use your details to tell you when Nestmundo launches. We share them with no one. Stored in the EU.",
    t_ok="Done! You're on the list. We'll let you know as soon as you can start.",
    t_dubbel="This email address is already on the list. See you soon!",
    t_fout="That didn't work. Please try again later.",
    t_niet="Sign-up opens soon. Please come back in a few days.",
    voet="Nestmundo is in development. The screens are examples. Prices subject to change. Nestmundo does not give legal or tax advice. Apple, iPad, Android, WhatsApp and YouTube are trademarks of their owners.",
)

T["es"] = dict(
    pad="../", titel="Nestmundo · la app familiar para mudarse al extranjero con niños",
    omschrijving="Tu hijo aprende el nuevo idioma jugando y gana tiempo de juego con ello. Sin anuncios, también sin internet, y tú tienes el control. Con ayuda para la mudanza y la familia cerca. Sé una de las primeras 250 familias fundadoras.",
    menu=["Qué hace", "Precios", "Apúntate"],
    hero_label="De los Países Bajos a España",
    hero_h1="Tu hijo aprende el nuevo idioma. Y gana tiempo de juego con ello.",
    hero_lead="Nestmundo es la app familiar para emigrar con niños. Tu hijo aprende jugando el idioma de vuestro nuevo país, y un álbum de pegatinas completo da tiempo de juego extra. Sin anuncios, también sin internet, y tú tienes el control. La ayuda con la mudanza y las llamadas con los abuelos también están incluidas.",
    chips=["Aprender da tiempo de juego", "Sin anuncios, también sin conexión", "14 días gratis"],
    cta="Sé familia fundadora", cta2="Ver qué hace",
    hero_alt="Familia con niños alrededor de una tableta",
    zorgen_label="¿Te suena?",
    zorgen_h2="Emigrar con niños es una aventura. Y a la vez un montón de preocupaciones.",
    zorgen=[
        ("Mi hijo no entiende a la profe.", "Aprender antes de la mudanza, con recompensas, en dos idiomas."),
        ("No sé qué ve en la tableta.", "Solo los canales y juegos que tú apruebas."),
        ("Un anuncio cada treinta segundos y luego: compra 500 diamantes.", "Más de 60 juegos sin anuncios ni compras."),
        ("Los abuelos se lo pierden todo.", "Videollamadas, juegos y cuentos leídos, sin contraseña."),
        ("Aquí todavía no conocemos a nadie.", "Tablón de anuncios, salidas y una guía de empresas recomendadas."),
        ("¿Qué tengo que hacer ahora?", "Un plan paso a paso en una línea de tiempo, desde darte de baja hasta empadronarte en tu nuevo país."),
        ("Ni yo entiendo al médico.", "Frases listas para el médico, el colegio y el ayuntamiento, también leídas en voz alta."),
        ("Yo también quiero aprender el idioma.", "Lecciones para padres en la misma app, y un profesor de idiomas si quieres."),
        ("Mi hijo va a dejar de hablar nuestro idioma.", "Seguir practicando el idioma propio a nivel escolar, también en el extranjero."),
    ],
    feats=[
        dict(label="Control sobre lo que ve tu hijo", h="Tú decides qué ve tu hijo, y durante cuánto tiempo",
             p="En YouTube y en las apps normales, un algoritmo decide lo que tu hijo ve después. En Nestmundo no.",
             li=["Eliges los canales de YouTube y los juegos para cada hijo.",
                 "Sin barra de búsqueda y sin recomendaciones infinitas.",
                 "Un reloj de tiempo de juego por hijo y por sección. Tú decides cuánto tiempo de juego hay cada día, por ejemplo para vídeos o juegos. Cuando se acaba el tiempo, el juego se para.",
                 "Siempre puedes dar minutos extra: en tu propio móvil, o en la tableta con tu PIN de padres. También funciona sin internet, por ejemplo en el avión.",
                 "Bloquea la tableta si quieres: solo Nestmundo, o Nestmundo y unas pocas apps que tú eliges. Se configura en los ajustes de la propia tableta, y te explicamos cómo. Es opcional: sin bloquear también funciona todo."],
             foto="schermtijd", scherm="kind-home", staand=False, alt="Niño con tableta en el sofá", salt="Pantalla infantil con reloj de juego"),
        dict(label="Juegos sin anuncios", h="Juegos sin anuncios. De verdad.",
             p="Sin anuncios, sin botones de compra y sin juegos que se paran hasta que pagas. Tu hijo simplemente juega.",
             li=["Más de 60 juegos: memoria, dibujo, clasificar, matemáticas y el juego de carreras 3D Turbosprint.",
                 "Juegos nuevos cada mes.",
                 "Todo funciona sin conexión: en el coche, en el avión, sin wifi.",
                 "Pagas una suscripción por familia. Así ganamos dinero, no con tu hijo."],
             eerlijk="Para ser justos: los vídeos se reproducen en el reproductor de YouTube. Nestmundo nunca muestra anuncios, pero YouTube puede hacerlo en su reproductor.",
             foto=None, scherm="games", staand=False, alt="", salt="Juegos en Nestmundo"),
        dict(label="Aprender da tiempo de juego", h="Tu hijo aprende el nuevo idioma, y gana tiempo de juego con ello",
             p="Los primeros meses en un colegio español son duros. A la vez quieres que su neerlandés siga fuerte.",
             li=["Español, neerlandés, matemáticas, geografía, topografía, historia y ciencias naturales, al nivel de ambos sistemas escolares.",
                 "Explicaciones en los dos idiomas, también leídas en voz alta.",
                 "Cada respuesta correcta es una estrella, diez estrellas son una pegatina y un álbum completo da tiempo de juego extra. Tú eliges cuánto.",
                 "Funciona sin internet: en el coche, en el avión o en el camping. El nivel se adapta solo a tu hijo.",
                 "Empieza antes de la mudanza. También frases útiles para los padres."],
             foto="taal", scherm="leren-sommen", staand=False, alt="Niño aprendiendo con tableta", salt="Topografía por curso, con la mascota Nesto"),
        dict(label="Llamadas con familia y amigos", h="La familia y los amigos siguen presentes, aunque estén a 2.000 kilómetros",
             p="Piensa en el abuelo Pedro y la abuela Ana, el tío Kees o la tía Karin. Una app con correo y contraseña es una barrera para muchos de ellos.",
             li=["Invítalos por WhatsApp, correo, SMS o código QR. Sin contraseña.",
                 "Videollamadas mientras juegan juntos, incluidas en tu suscripción.",
                 "Solo con tu familia, nunca grabadas, en servidores europeos.",
                 "Ven lo que aprenden los nietos y pueden mandar un pulgar arriba."],
             foto="opaoma", scherm="bellen-spelen", staand=False, alt="Abuelos en videollamada", salt="Videollamada y juego"),
        dict(label='Lectura en voz alta en familia', h='Los abuelos o la tía Karin leen cuentos, aunque estén a 2.000 kilómetros',
             p='Un cuento antes de dormir con la voz del abuelo o la abuela. Justo lo que más se echa de menos cuando vives lejos.',
             li=['Libros ilustrados con historias propias y nuevas, dentro de la app. También aventuras con Mila, Teo y Kiko, para cada edad.', 'Los abuelos, o papá y mamá, graban un libro, o un cuento suyo, con un enlace de WhatsApp. Sin cuenta ni contraseña.', 'Tu hijo escucha la voz de los abuelos y pasa las páginas a la vez.', 'Las grabaciones son privadas, solo para tu familia. Se borran con un toque.', 'Guarda un libro con la voz de la abuela como archivo de audio, para siempre.'],
             foto=None, scherm=None, staand=False, alt='', salt="", mock={'titel': 'La gran aventura de la mudanza', 'door': 'Leído por la abuela Ans', 'link': 'Enlace por WhatsApp', 'prive': 'Solo para tu familia', 'bewaar': 'Guardar como audio'}),
        dict(label="Tablón, salidas y guía", h="Orientarte y conocer a otras familias",
             p="En un país nuevo empiezas socialmente desde cero.",
             li=["Un tablón por país, para España, Países Bajos, Alemania e Inglaterra: pedir ayuda, compartir un consejo, hacer algo juntos, o regalar, vender o prestar cosas.",
                 "El mapa de salidas: parques, piscinas, playas y restaurantes con zona infantil, recomendados por otros padres.",
                 "Una guía de gestorías, médicos e inmobiliarias recomendadas por familias. Las recomendaciones nunca se venden.",
                 "Tú decides quién ve tu número. Los niños nunca chatean."],
             foto="uitjes", scherm="prikbord", staand=True, alt="Familia en la playa", salt="El tablón de anuncios"),
        dict(label="Rutina", h="Un ritmo fijo en una casa nueva",
             p="Tras una mudanza todo cambia. Justo entonces los niños necesitan algo a lo que agarrarse.",
             li=["Tareas con imágenes grandes, también para niños que aún no leen.",
                 "Tu hijo la marca, tú la apruebas, y llega una pequeña fiesta en pantalla.",
                 "Recompensa en paga o en tiempo de juego.",
                 "Entrar con un código de imágenes, así hasta el más pequeño puede empezar solo."],
             foto="klusjes", scherm="klusjes", staand=False, alt="Niño ayudando a poner la mesa", salt="Tareas con imágenes"),
    ],
    cijfers=[("60+", "juegos"), ("0", "anuncios"), ("0", "compras en la app"), ("100%", "juego sin conexión")],
    reis_label="Todo el viaje", reis_h2="Una app para toda la familia, desde el primer plan hasta dos años después de llegar",
    fases=[("Antes de irse", "Guía de mudanza con línea de tiempo: elegir país y región, papeles de residencia (como el NIE en España), inscripción escolar. Los niños empiezan con el nuevo idioma."),
           ("Los primeros meses", "Empadronamiento, médico de cabecera y banco. El mapa de salidas y el primer café con otras familias."),
           ("Años 1 y 2", "El idioma sigue creciendo, nuevos amigos, los abuelos de visita. Impuestos en dos países, explicados.")],
    ook="¿No os mudáis? Nestmundo sirve para cualquier familia: juegos sin anuncios, control sobre lo que ve tu hijo, aprender para ganar tiempo de juego y llamadas con familia y amigos. La guía de mudanza solo se activa si emigras.",
    prijs_label="Precios", prijs_h2="Una suscripción por familia, todo incluido",
    prijs_sub="Una familia son 2 padres y 3 hijos. Cada plan cubre a toda la familia, no a una persona. La familia y los amigos no cuentan.",
    plannen=[
        dict(naam="Anual", prijs="€79", per="/año", tekst="Para toda la familia. Son €6,58 al mes.", uit=False),
        dict(naam="Familia fundadora", prijs="€49", per="/año", tekst="Para toda la familia, solo para las primeras 250 familias: €49 al año, fijo durante 3 años. Además, un año gratis para una familia amiga y voto sobre nuevas funciones.", uit=True, tag="Primeras 250 familias"),
        dict(naam="Mensual", prijs="€8", per="/mes", tekst="Para toda la familia. Cancela cuando quieras.", uit=False),
    ],
    plan_knop="Apúntate", plan_knop_founder="Sé familia fundadora",
    prijs_noot="<strong>Prueba todo gratis durante 14 días, sin pagar nada por adelantado.</strong> Hijo adicional: €10 al año o €2 al mes. Videollamadas incluidas, hasta 5 horas de vídeo al mes; después la llamada sigue solo con audio. Todos los precios incluyen IVA y están sujetos a cambios.",
    beloftes_h2="Nuestras promesas",
    beloftes=[("Los mínimos datos posibles", "Tu correo, y tu móvil solo si lo añades tú. Sin dirección."),
              ("Sin anuncios nuestros", "Nestmundo nunca muestra anuncios ni tiene compras en la app."),
              ("Los niños nunca chatean", "Solo mensajes fijos con amigos aprobados por ambos padres."),
              ("Tú tienes el control", "Configura por hijo qué se permite, cuánto tiempo y con quién.")],
    form_label="Apúntate",
    form_h2="Sé una de las primeras 250 familias fundadoras",
    form_p="Nestmundo empieza con familias que se mudan de los Países Bajos a España. Apúntate y serás el primero en saber cuándo puedes empezar. Es gratis y sin compromiso.",
    form_punten=["Las familias fundadoras pagan €49 al año durante 3 años", "Un año gratis para una familia amiga", "Voto sobre nuevas funciones"],
    f_soort="¿Para qué te apuntas?",
    f_founder="Familia fundadora", f_founder_uitleg="Quiero ser una de las primeras 250",
    f_wacht="Lista de espera", f_wacht_uitleg="Avísame cuando esté lista",
    f_voornaam="Nombre (opcional)", f_email="Correo electrónico",
    f_plan="¿Cuál es vuestra situación?",
    f_plan_opties=[("", "Elige…"), ("binnen-6-maanden", "Nos mudamos en menos de 6 meses"), ("6-12-maanden", "Nos mudamos en 6 a 12 meses"), ("later", "Nos mudamos más adelante"), ("al-verhuisd", "Ya vivimos en el extranjero"), ("niet-verhuizen", "No nos mudamos, pero queremos la app")],
    f_regio="¿Qué país? (opcional)",
    f_regio_opties=[("", "Aún no lo sé"), ("Spanje", "España"), ("Portugal", "Portugal"), ("Frankrijk", "Francia"), ("Duitsland", "Alemania"), ("Italië", "Italia"), ("Nederland", "Países Bajos"), ("België", "Bélgica"), ("Anders", "Otro país")],
    f_kinderen="Número de hijos", f_kinderen_opties=[("", "Elige…"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4 o más"), ("0", "Ninguno")],
    f_ok="Sí, Nestmundo puede escribirme sobre el lanzamiento. Puedo darme de baja cuando quiera.",
    f_knop="Apuntarme",
    f_privacy="Solo usamos tus datos para avisarte cuando Nestmundo arranque. No los compartimos con nadie. Guardados en la UE.",
    t_ok="¡Hecho! Estás en la lista. Te avisaremos en cuanto puedas empezar.",
    t_dubbel="Este correo ya está en la lista. ¡Hasta pronto!",
    t_fout="No ha funcionado. Inténtalo de nuevo más tarde.",
    t_niet="Pronto podrás apuntarte. Vuelve en unos días.",
    voet="Nestmundo está en desarrollo. Las pantallas son ejemplos. Precios sujetos a cambios. Nestmundo no ofrece asesoramiento legal ni fiscal. Apple, iPad, Android, WhatsApp y YouTube son marcas de sus propietarios.",
)

# ---------------------------------------------------------------------------
# Aanvullingen voor het ontwerp: citaten, schermen en kleine labels per taal.
# Volgorde van de onderwerpen is gelijk aan T[lang]["feats"].
# ---------------------------------------------------------------------------
EXTRA = {
    "nl": dict(
        herk="Herkenbaar", helpt="Zo helpt Nestmundo", nr="Zorg",
        q=["Hij begon bij een filmpje over treinen. Twintig minuten later keek hij iets wat ik echt niet wilde.",
           "Na dertig seconden spelen kwam er een reclame van dertig seconden. En daarna: koop 500 diamanten.",
           "De eerste week kwam ze huilend thuis. Ze had de hele dag niks verstaan.",
           "Het afscheid op Schiphol was het zwaarst. Voor ons, maar vooral voor opa en oma.",
           'Elke avond las oma voor. Nu woont zij in Utrecht en wij in Málaga.',
           "Ik wil best afspreken met andere ouders. Maar niet meteen in vijf WhatsApp-groepen met mensen die ik niet ken.",
           "Thuis had alles zijn plek. Hier weet niemand meer wie de tafel afruimt."],
        cap={"kind-home": "Je kind ziet zelf hoeveel speeltijd er nog is", "vastzetten": "Per apparaat: vastzetten of niet",
             "games": "Spelletjes voor kleine en grote spelers", "leren-sommen": "Elk vak per groep, met Nesto",
             "topo": "Topografie: tik op de kaart", "taal-ouders": "Spaans voor ouders",
             "bellen-spelen": "Videobellen en samen spelen", "opa-home": "Wat familie en vrienden zien", "uitnodiging": "Uitnodigen zonder wachtwoord",
             "kaart-lijst": "De uitjeskaart", "prikbord": "Het prikbord", "chat-vertaald": "Chat, automatisch vertaald",
             "klusjes": "Klusjes met plaatjes", "klusjes-feest": "Feestje na goedkeuring"},
        anders=("Waarom Nestmundo anders is", [("Kinderen centraal", "Andere apps helpen ouders met papierwerk. Wij het hele gezin."),
                                              ("In het Nederlands", "Van uitschrijven bij de gemeente tot de school in je nieuwe land."),
                                              ("Twee jaar lang", "Ook het eerste en tweede jaar, als het echte wennen begint.")]),
        hero_tel="Het ouderscherm van Nestmundo", hero_tab="Kiezen wat je leert, met Nesto",
    ),
    "en": dict(
        herk="Sound familiar", helpt="How Nestmundo helps", nr="Worry",
        q=["He started with a video about trains. Twenty minutes later he was watching something I really didn't want him to see.",
           "After thirty seconds of play came a thirty-second ad. Then: buy 500 diamonds.",
           "The first week she came home in tears. She hadn't understood a thing all day.",
           "Saying goodbye at the airport was the hardest part. For us, but mostly for the grandparents.",
           'Grandma read to them every night. Now she lives in Leeds and we live in Málaga.',
           "I'd love to meet other parents. Just not in five WhatsApp groups with strangers straight away.",
           "At home everything had its place. Here nobody knows who clears the table anymore."],
        cap={"kind-home": "Your child sees how much play time is left", "vastzetten": "Per device: lock it or not",
             "games": "Games for little and big players", "leren-sommen": "Every subject per school year, with Nesto",
             "topo": "Topography: tap the map", "taal-ouders": "Spanish for parents",
             "bellen-spelen": "Video call and play together", "opa-home": "What family and friends see", "uitnodiging": "Invite without a password",
             "kaart-lijst": "The outings map", "prikbord": "The notice board", "chat-vertaald": "Chat, translated automatically",
             "klusjes": "Chores with pictures", "klusjes-feest": "A party after approval"},
        anders=("Why Nestmundo is different", [("Children first", "Other apps help parents with paperwork. We help the whole family."),
                                               ("In your own language", "From leaving your old country to the school in your new one."),
                                               ("For two years", "Including the first and second year, when settling in really starts.")]),
        hero_tel="The Nestmundo parent screen", hero_tab="Choosing what to learn, with Nesto",
    ),
    "es": dict(
        herk="¿Te suena?", helpt="Así ayuda Nestmundo", nr="Preocupación",
        q=["Empezó con un vídeo de trenes. Veinte minutos después estaba viendo algo que yo no quería.",
           "Tras treinta segundos de juego, un anuncio de treinta segundos. Y luego: compra 500 diamantes.",
           "La primera semana volvía a casa llorando. No había entendido nada en todo el día.",
           "La despedida en el aeropuerto fue lo más duro. Para nosotros, pero sobre todo para los abuelos.",
           'La abuela les leía cada noche. Ahora ella vive en Utrecht y nosotros en Málaga.',
           "Me encantaría quedar con otros padres. Pero no en cinco grupos de WhatsApp con desconocidos.",
           "En casa todo tenía su sitio. Aquí ya nadie sabe quién recoge la mesa."],
        cap={"kind-home": "Tu hijo ve cuánto tiempo de juego le queda", "vastzetten": "Por dispositivo: bloquear o no",
             "games": "Juegos para pequeños y mayores", "leren-sommen": "Cada asignatura por curso, con Nesto",
             "topo": "Topografía: toca el mapa", "taal-ouders": "Español para padres",
             "bellen-spelen": "Videollamada y juego", "opa-home": "Lo que ven la familia y los amigos", "uitnodiging": "Invitar sin contraseña",
             "kaart-lijst": "El mapa de salidas", "prikbord": "El tablón", "chat-vertaald": "Chat traducido automáticamente",
             "klusjes": "Tareas con imágenes", "klusjes-feest": "Fiesta tras la aprobación"},
        anders=("Por qué Nestmundo es diferente", [("Los niños primero", "Otras apps ayudan a los padres con el papeleo. Nosotros, a toda la familia."),
                                                   ("En neerlandés", "Desde darse de baja en el ayuntamiento hasta el colegio en tu nuevo país."),
                                                   ("Durante dos años", "También el primer y segundo año, cuando empieza la adaptación de verdad.")]),
        hero_tel="La pantalla para padres de Nestmundo", hero_tab="Elegir qué aprender, con Nesto",
    ),
}

# Per onderwerp: sfeerfoto, uitsnede en schermen (bestand, "tab" of "tel")
BEELD = [
    dict(foto="schermtijd", pos="center 62%", schermen=[("kind-home", "tab"), ("vastzetten", "tel")]),
    dict(foto=None, pos="", schermen=[("games", "tab")]),
    dict(foto="taal", pos="center 35%", schermen=[("leren-sommen", "tab"), ("topo", "tab"), ("taal-ouders", "tel")]),
    dict(foto="opaoma", pos="center 30%", schermen=[("bellen-spelen", "tab"), ("opa-home", "tel"), ("uitnodiging", "tel")]),
    dict(foto=None, pos="", schermen=[], voorlezen=True),
    dict(foto="contacten", pos="center 75%", schermen=[("kaart-lijst", "tab"), ("prikbord", "tel"), ("chat-vertaald", "tel")]),
    dict(foto="klusjes", pos="center 65%", schermen=[("klusjes", "tab"), ("klusjes-feest", "tab")]),
]

ZORG_ANKERS = ["onderwerp-2", "onderwerp-0", "onderwerp-1", "onderwerp-3", "onderwerp-5", "reis", "ouders", "ouders", "onderwerp-2"]

# Logo: N met nestje, groen vogeltje en wereldbol, plus woordmerk (versie voor donkere achtergrond).
# Alle logobestanden staan in logo/.
LOGO = '<svg class="merk" viewBox="0 0 554.6 120" role="img" aria-label="Nestmundo"><title>Nestmundo</title><g transform="scale(1.2)"><path d="M27 74 V30 L71 70 V40" stroke="#ffffff" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>\n<circle cx="71" cy="24" r="12.5" fill="#4f9fdc"/>\n<path d="M58.5 24 H83.5M71 11.5 V36.5M60.5 17.5 Q71 21 81.5 17.5M60.5 30.5 Q71 27 81.5 30.5" stroke="#fff" stroke-width="1.6" fill="none" opacity=".85"/>\n<ellipse cx="71" cy="24" rx="5.5" ry="12.5" stroke="#fff" stroke-width="1.6" fill="none" opacity=".85"/>\n<circle cx="10.5" cy="67" r="8" fill="#3aa66a"/>\n<path d="M8.9 59.5 q1-4 4-4.5" stroke="#3aa66a" stroke-width="2.4" fill="none" stroke-linecap="round"/>\n<circle cx="13.3" cy="65.0" r="2.4" fill="#fff"/><circle cx="13.9" cy="65.0" r="1.2" fill="#163a5b"/>\n<path d="M17.3 66.6 l5 2 l-5 2Z" fill="#efc56b"/>\n<path d="M2 72 Q25 66 48 72 Q45 93 25 93 Q5 93 2 72Z" fill="#c8643b"/>\n<path d="M7 81 Q25 85 43 81" stroke="#eba07a" stroke-width="3" fill="none" stroke-linecap="round"/></g><g transform="translate(142.0,88.0)"><path fill="#ffffff" d="M3.6 0.0V-56.0H16.998457031250002L39.84 -14.507285156250001H40.160000000000004V-56.0H50.95982421875V0.0H37.561367187500004L14.71982421875 -41.445820312500004H14.39982421875V0.0Z M75.0992578125 0.96Q68.99720703125 0.96 64.31583984375 -1.616552734375Q59.63447265625 -4.19310546875 56.997236328125 -8.802763671874999Q54.36 -13.412421875 54.36 -19.46484375Q54.36 -25.6910546875 56.957236328125 -30.448291015625Q59.55447265625 -35.20552734375 64.2289453125 -37.922763671875Q68.90341796875 -40.64 75.11857421875 -40.64Q81.05236328125 -40.64 85.564072265625 -38.063447265625Q90.07578125 -35.48689453125 92.620595703125 -31.075869140625002Q95.16541015625 -26.66484375 95.16541015625 -21.0483203125Q95.16541015625 -20.2483203125 95.141962890625 -19.257978515625Q95.118515625 -18.26763671875 94.99162109375 -17.19453125H62.07298828125V-23.801367187500002H84.21111328125Q83.97111328125 -27.6055859375 81.438662109375 -29.858037109374997Q78.90621093749999 -32.11048828125 75.14615234375 -32.11048828125Q72.36267578125 -32.11048828125 70.035751953125 -30.87185546875Q67.708828125 -29.633222656250002 66.354326171875 -27.1090625Q64.99982421875 -24.584902343750002 64.99982421875 -20.69521484375V-18.361425781250002Q64.99982421875 -15.136523437500001 66.27708984375 -12.770966796875001Q67.55435546875 -10.40541015625 69.8509375 -9.117119140625Q72.14751953125 -7.828828125 75.00546875 -7.828828125Q77.9462109375 -7.828828125 79.94900390625 -9.13919921875Q81.951796875 -10.4495703125 82.99732421875 -12.5903125H93.99851562500001Q92.86472656250001 -8.76962890625 90.206806640625 -5.7020507812500005Q87.54888671875 -2.6344726562500003 83.70751953125 -0.8372363281250002Q79.86615234375 0.96 75.0992578125 0.96Z M114.433046875 0.96Q109.1503125 0.96 105.085498046875 -0.7972363281250001Q101.02068359375001 -2.55447265625 98.6 -5.624814453125Q96.17931640625 -8.69515625 95.76 -12.63447265625H106.53224609375Q106.91845703125 -11.19720703125 107.867431640625 -9.9268359375Q108.81640625 -8.65646484375 110.430224609375 -7.878515625Q112.04404296875 -7.1005664062500005 114.27857421875001 -7.1005664062500005Q116.45515625 -7.1005664062500005 117.82621093750001 -7.706093750000001Q119.197265625 -8.31162109375 119.859345703125 -9.2895703125Q120.52142578125 -10.26751953125 120.52142578125 -11.337890625Q120.52142578125 -12.85515625 119.53245117187501 -13.713105468750001Q118.5434765625 -14.5710546875 116.662080078125 -15.209687500000001Q114.78068359375 -15.8483203125 112.22341796875 -16.5407421875Q109.63583984375 -17.2607421875 106.944814453125 -18.077294921875Q104.2537890625 -18.89384765625 102.0262109375 -20.117294921875Q99.7986328125 -21.340742187500002 98.441396484375 -23.30763671875Q97.08416015625001 -25.27453125 97.08416015625001 -28.2483203125Q97.08416015625001 -31.68279296875 99.008291015625 -34.500712890624996Q100.932421875 -37.3186328125 104.57102539062501 -38.97931640625Q108.20962890625 -40.64 113.313046875 -40.64Q120.4771484375 -40.64 124.75162109375 -37.355869140625Q129.02609375 -34.07173828125 129.7598828125 -28.292421875000002H119.60279296875001Q119.18900390625001 -30.339375 117.55173828125001 -31.43595703125Q115.91447265625 -32.5325390625 113.27994140625 -32.5325390625Q110.4909375 -32.5325390625 108.9998828125 -31.471826171875Q107.50882812500001 -30.41111328125 107.50882812500001 -28.902109375000002Q107.50882812500001 -27.7710546875 108.492275390625 -26.988974609375Q109.47572265625 -26.20689453125 111.337802734375 -25.63447265625Q113.19988281250001 -25.06205078125 115.823359375 -24.30341796875Q120.11298828125001 -23.18341796875 123.59711914062501 -21.91720703125Q127.08125000000001 -20.65099609375 129.177802734375 -18.45099609375Q131.27435546875 -16.25099609375 131.27435546875 -12.20962890625Q131.35435546875 -8.43583984375 129.28677734375 -5.45515625Q127.21919921875 -2.47447265625 123.44404296875001 -0.7572363281250001Q119.66888671875 0.96 114.433046875 0.96Z M151.93783203125 0.0Q147.728203125 0.0 144.548916015625 -1.331025390625Q141.36962890625 -2.66205078125 139.617919921875 -5.740654296875Q137.8662109375 -8.8192578125 137.8662109375 -14.1295703125V-31.0346484375H131.08V-39.68H137.8662109375L139.04136718750001 -50.466152343750004H148.68208913992117V-39.68H159.22056640625001V-31.0346484375H148.66603515625002V-14.03578125Q148.66603515625002 -11.14193359375 149.85777343750001 -10.046748046874999Q151.04951171875 -8.9515625 153.95162109375002 -8.9515625H159.0026171875V0.0Z M160.64 0.0V-39.68H170.07708984375L170.99845703124998 -33.026210937500004H171.31845703125Q173.13087890625 -36.83310546875 176.403984375 -38.736552734374996Q179.67708984375 -40.64 184.019140625 -40.64Q186.99845703124998 -40.64 189.49500976562499 -39.837236328125Q191.9915625 -39.03447265625 193.9253515625 -37.3213671875Q195.859140625 -35.60826171875 197.11982421875 -32.79447265625H197.43982421875Q199.64671875 -36.51310546875 202.983271484375 -38.576552734375Q206.31982421875 -40.64 211.434296875 -40.64Q216.021875 -40.64 219.358427734375 -38.52552734375Q222.69498046875 -36.4110546875 224.52119140625 -32.320029296875Q226.34740234375 -28.22900390625 226.34740234375 -22.262109375V0.0H215.627578125V-21.2607421875Q215.627578125 -26.201484375 213.71031250000001 -28.875986328125002Q211.79304687500002 -31.55048828125 207.64404296875 -31.55048828125Q204.99298828125 -31.55048828125 203.038486328125 -30.387724609375Q201.083984375 -29.2249609375 199.988798828125 -26.93390625Q198.89361328125 -24.6428515625 198.89361328125 -21.2607421875V0.0H188.14068359375V-21.2607421875Q188.14068359375 -26.201484375 186.22341796875 -28.875986328125002Q184.30615234375 -31.55048828125 180.1819921875 -31.55048828125Q177.7571484375 -31.55048828125 175.776435546875 -30.222197265625Q173.79572265625 -28.89390625 172.6177734375 -26.43732421875Q171.43982421875 -23.9807421875 171.43982421875 -20.4662109375V0.0Z M245.15447265625002 0.96Q240.2662109375 0.96 236.81931640625 -1.131025390625Q233.37242187500001 -3.22205078125 231.5462109375 -7.3365234375Q229.72000000000003 -11.45099609375 229.72000000000003 -17.417890625000002V-39.68H240.47292968750003V-18.4192578125Q240.47292968750003 -13.478515625 242.47985351562502 -10.804013671875001Q244.48677734375002 -8.12951171875 248.83714843750002 -8.12951171875Q251.62062500000002 -8.12951171875 253.73789062500003 -9.457802734375Q255.85515625000002 -10.786093750000001 257.06344726562503 -13.259228515625Q258.27173828125 -15.73236328125 258.27173828125 -19.213789062500002V-39.68H269.0715625V0.0H259.86894531250005L258.947578125 -6.3337890625H258.627578125Q256.76826171875 -2.9462109375 253.46205078125 -0.99310546875Q250.15583984375002 0.96 245.15447265625002 0.96Z M273.28000000000003 0.0V-39.68H282.48261718750007L283.40398437500005 -33.20552734375H283.72398437500004Q285.66330078125003 -36.72 288.9529589843751 -38.68Q292.24261718750006 -40.64 297.19708984375006 -40.64Q302.13224609375004 -40.64 305.57224609375004 -38.52552734375Q309.01224609375004 -36.4110546875 310.821904296875 -32.320029296875Q312.63156250000003 -28.22900390625 312.63156250000003 -22.262109375V0.0H301.87863281250003V-21.2607421875Q301.87863281250003 -26.201484375 299.871708984375 -28.875986328125002Q297.86478515625004 -31.55048828125 293.51441406250007 -31.55048828125Q290.77783203125006 -31.55048828125 288.63711914062503 -30.222197265625Q286.49640625000006 -28.89390625 285.288115234375 -26.43732421875Q284.07982421875005 -23.9807421875 284.07982421875005 -20.4662109375V0.0Z M333.8134545898438 0.96Q328.2117236328125 0.96 324.02930908203126 -1.729658203125Q319.84689453125003 -4.41931640625 317.543447265625 -9.115869140625Q315.24 -13.812421875 315.24 -19.84Q315.24 -25.846325431034483 317.543447265625 -30.553504512392244Q319.84689453125003 -35.26068359375 324.11590422049585 -37.950341796875Q328.3849139097416 -40.64 334.1834765625 -40.64Q338.81248046875 -40.64 342.231796875 -38.859287109375Q345.65111328125 -37.07857421875 347.6180078125 -34.5268359375V-56.0H358.41783203125V0.0H349.34763671875L348.75453125 -6.99037109375H348.43453125Q346.94210937500003 -4.48552734375 344.7834765625 -2.722763671875Q342.62484375 -0.96 339.90897460937504 0.0Q337.19310546875 0.96 333.8134545898438 0.96ZM336.96683593750004 -7.92814453125Q340.24794165826614 -7.92814453125 342.68881457913307 -9.456435546875Q345.1296875 -10.9847265625 346.48142578125 -13.658103379360465Q347.83316406250003 -16.33148019622093 347.83316406250003 -19.903689316860465Q347.83316406250003 -23.42900390625 346.48142578125 -26.109033203125Q345.1296875 -28.7890625 342.68194096080043 -30.317353515625Q340.2341944216009 -31.845644531250002 336.9438000274123 -31.845644531250002Q333.74472656250003 -31.845644531250002 331.288078360722 -30.31140288381866Q328.831430158944 -28.77716123638731 327.499074454472 -26.092779984907672Q326.16671875000003 -23.40839873342803 326.16671875000003 -19.900039210464016Q326.16671875000003 -16.34478515625 327.4978765457247 -13.66827294921875Q328.8290343414494 -10.9917607421875 331.2835719421013 -9.45995263671875Q333.7381095427531 -7.92814453125 336.96683593750004 -7.92814453125Z M382.2143364653717 0.96Q376.4689453125 0.96 371.84826171875 -1.6937890625Q367.22757812500004 -4.347578125 364.53378906250003 -9.036979685612923Q361.84000000000003 -13.726381246225847 361.84000000000003 -19.841123222305388Q361.84000000000003 -25.972421875000002 364.55034179687505 -30.675869140625Q367.26068359375006 -35.37931640625 371.8927795597957 -38.009658203125Q376.52487552584137 -40.64 382.2697074819712 -40.64Q388.01652343750004 -40.64 392.63720703125 -38.009658203125Q397.257890625 -35.37931640625 399.9516796875 -30.675869140625Q402.64546875 -25.972421875000002 402.64546875 -19.841123222305388Q402.64546875 -13.707578125 399.93512695312506 -9.027578125Q397.22478515625005 -4.347578125 392.59325221706086 -1.6937890625Q387.9617192778717 0.96 382.2143364653717 0.96ZM382.19519981971155 -8.13224609375Q384.80552734375004 -8.13224609375 386.92142578125004 -9.4301953125Q389.03732421875003 -10.72814453125 390.338037109375 -13.332757881637168Q391.63875 -15.937371232024336 391.63875 -19.834190058075222Q391.63875 -23.759464992088606 390.35458984375003 -26.372212964794304Q389.07042968750005 -28.984960937500002 386.9519577696266 -30.266357421875Q384.8334858517531 -31.54775390625 382.3057600880922 -31.54775390625Q379.75994140625005 -31.54775390625 377.60404296875004 -30.266357421875Q375.44814453125 -28.984960937500002 374.14743164062503 -26.372212964794304Q372.84671875000004 -23.759464992088606 372.84671875000004 -19.834190058075222Q372.84671875000004 -15.937371232024336 374.14743164062503 -13.332757881637168Q375.44814453125 -10.72814453125 377.5709375 -9.4301953125Q379.69373046875 -8.13224609375 382.19519981971155 -8.13224609375Z"/></g></svg>'

ICOONTJES = [
    '<svg viewBox="0 0 24 24" fill="none" stroke="#0a7a55" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="#0a7a55" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M6 6l12 12"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="#0a7a55" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="#0a7a55" stroke-width="2" stroke-linecap="round"><path d="M4 7h10M4 17h6M18 7h2M14 17h6"/><circle cx="16" cy="7" r="2"/><circle cx="12" cy="17" r="2"/></svg>',
]

TAALPAD = {"nl": "", "en": "en/", "es": "es/", "de": "de/"}
SITE = "https://www.nestmundo.com/"


def e(s):
    return html.escape(s, quote=True)


def opties(lijst):
    return "".join(f'<option value="{e(v)}">{e(t)}</option>' for v, t in lijst)


# Logo op lichte achtergrond: N en woordmerk in navy in plaats van wit.
LOGO_LICHT = LOGO.replace('#ffffff', '#1f4e79')

# Kleine teksten voor het moderne ontwerp
EXTRA2 = {
    "nl": dict(badge="Nu founder-gezinnen gezocht", zwevend=[("0 reclames", "in alle spelletjes"), ("+10 min", "speeltijd verdiend met leren")],
               stap="Fase", meer="Lees meer", formkop="Gratis aanmelden, nergens aan vast"),
    "en": dict(badge="Now looking for founder families", zwevend=[("0 ads", "in every game"), ("+10 min", "play time earned by learning")],
               stap="Stage", meer="Read more", formkop="Free to join, no strings attached"),
    "es": dict(badge="Buscamos familias fundadoras", zwevend=[("0 anuncios", "en todos los juegos"), ("+10 min", "de juego ganados aprendiendo")],
               stap="Fase", meer="Leer más", formkop="Gratis y sin compromiso"),
}

TINTEN = ["perzik", "lucht", "zon", "mint", "perzik", "lucht", "perzik"]


def apparaat(p, bestand, soort, alt, extra=""):
    w, h = (600, 1298) if soort == "tel" else (1200, 833)
    return (f'<figure class="{soort} {extra}"><div class="scherm"><img src="{p}assets/img/{bestand}.webp" alt="{e(alt)}" '
            f'width="{w}" height="{h}" loading="lazy"></div></figure>')


def visual(p, b, f, x):
    """Afbeeldingskaart: sfeerfoto met hooguit twee schermen eroverheen."""
    sch = b["schermen"]
    tabs = [s for s, k in sch if k == "tab"]
    tels = [s for s, k in sch if k == "tel"]
    lagen = ""
    if tabs:
        lagen += apparaat(p, tabs[0], "tab", x["cap"][tabs[0]], "links")
    if tels:
        lagen += apparaat(p, tels[0], "tel", x["cap"][tels[0]], "rechts")
    elif len(tabs) > 1:
        lagen += apparaat(p, tabs[1], "tab", x["cap"][tabs[1]], "rechts")
    foto = (f'<img class="foto" src="{p}assets/foto/{b["foto"]}.webp" alt="{e(f["alt"])}" width="1280" height="720" '
            f'loading="lazy" style="object-position:{b["pos"]}">') if b["foto"] else ""
    return f'<div class="visual">{foto}{lagen}</div>'


def voorlees_visual(m):
    """Nagebouwd scherm van een ingesproken prentenboek (geen echte schermafbeelding)."""
    golf = "".join(f'<i style="--h:{h}"></i>' for h in (30, 55, 40, 75, 60, 90, 45, 70, 35, 80, 50, 65, 25, 55, 85, 40, 60, 30, 70, 45, 55, 35, 65, 40))
    ico_link = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>'
    ico_slot = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'
    ico_down = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
    omslag = ('<svg viewBox="0 0 200 150" aria-hidden="true"><defs><linearGradient id="nacht" x1="0" y1="0" x2="0" y2="1">'
              '<stop offset="0" stop-color="#1f4e79"/><stop offset="1" stop-color="#6b5ca5"/></linearGradient></defs>'
              '<rect width="200" height="150" fill="url(#nacht)"/><circle cx="160" cy="32" r="14" fill="#ffe2a8"/><circle cx="166" cy="27" r="12" fill="#3c4f8a"/>'
              '<g fill="#fff" opacity=".8"><circle cx="30" cy="25" r="1.6"/><circle cx="62" cy="14" r="1.2"/><circle cx="110" cy="30" r="1.4"/><circle cx="88" cy="52" r="1"/></g>'
              '<path d="M0 118 Q50 96 100 112 T200 104 V150 H0Z" fill="#2c6a5a"/><rect x="64" y="84" width="44" height="34" fill="#f6c9ad"/>'
              '<path d="M58 88 L86 64 L114 88Z" fill="#c8643b"/><rect x="80" y="100" width="12" height="18" fill="#7a3518"/><rect x="70" y="92" width="8" height="8" fill="#ffe2a8"/>'
              '<rect x="96" y="92" width="8" height="8" fill="#ffe2a8"/><path d="M130 118 l14-30 l14 30z" fill="#1f5848"/></svg>')
    return (f'<div class="visual voorlees"><div class="boekkaart">'
            f'<div class="omslag">{omslag}</div>'
            f'<div class="speler"><div class="sp-kop"><div><b>{e(m["titel"])}</b><span>{e(m["door"])}</span></div>'
            f'<span class="afspelen" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="currentColor"/></svg></span></div>'
            f'<div class="golf" aria-hidden="true">{golf}</div><div class="tijd"><span>1:24</span><span>4:12</span></div></div></div>'
            f'<div class="labels"><span>{ico_link}{e(m["link"])}</span><span>{ico_slot}{e(m["prive"])}</span><span>{ico_down}{e(m["bewaar"])}</span></div></div>')


# Betaalmethodes: op de website of in de app
BETAAL = {
    "nl": dict(h="Betalen zoals jij gewend bent",
               p="Je betaalt straks op de website of gewoon in de app, met de betaalmethode die je kent. Wij zien je bank- of kaartgegevens nooit; dat regelt een erkende betaalpartij.",
               opties=["iDEAL | Wero", "Bizum", "Tikkie", "Creditcard", "App Store", "Google Play"]),
    "en": dict(h="Pay the way you are used to",
               p="Soon you can pay on the website or right in the app, with the method you already use. We never see your bank or card details; a licensed payment provider handles that.",
               opties=["iDEAL | Wero", "Bizum", "Tikkie", "Credit card", "App Store", "Google Play"]),
    "es": dict(h="Paga como estás acostumbrado",
               p="Pronto podrás pagar en la web o dentro de la app, con el método que ya usas. Nunca vemos tus datos bancarios ni de tarjeta; de eso se encarga un proveedor de pagos autorizado.",
               opties=["iDEAL | Wero", "Bizum", "Tikkie", "Tarjeta", "App Store", "Google Play"]),
}


def betaal_blok(lang):
    b = BETAAL[lang]
    chips = "".join(f"<li>{e(o)}</li>" for o in b["opties"])
    return (f'<div class="betaal reveal"><div><h3>{e(b["h"])}</h3><p class="zacht">{e(b["p"])}</p></div>'
            f'<ul class="betaal-chips">{chips}</ul></div>')


# Ook voor ouders: vertaalhulp, zelf leren en (extra) taalcoaches
OUDERS = {
    "nl": dict(label="Ook voor ouders", h2="En jij? Jij moet ook wennen.",
               p="Nestmundo is er niet alleen voor de kinderen. Ook jij staat ineens bij de huisarts, op het schoolplein of aan het loket in een taal die je nog niet goed spreekt.",
               kaarten=[("Vertaalhulp op zak", "Kant-en-klare zinnen voor de huisarts, de school, de gemeente en de buren. In twee talen en ook voorgelezen, zodat je weet hoe je het uitspreekt.", ""),
                        ("Zelf de taal leren", "Lessen voor ouders in dezelfde app, op je eigen tempo. We bouwen dit uit tot een compleet lespakket, naast dat van de kinderen.", ""),
                        ("Een taalcoach erbij", "Wil je sneller? Boek een echte taalcoach voor online lessen, voor je kind of voor jezelf. Een losse les of een pakket, gewoon te betalen in de app.", "Extra, apart te boeken")],
               samen="Alles hangt samen: wat je kind leert zie je terug in de app, en als jij dat goed vindt kijkt de taalcoach mee waar je kind staat."),
    "en": dict(label="For parents too", h2="And you? You need to settle in too.",
               p="Nestmundo is not just for the children. You too suddenly find yourself at the doctor's, at the school gate or at the counter in a language you don't speak well yet.",
               kaarten=[("Translation help in your pocket", "Ready-made phrases for the doctor, the school, the town hall and the neighbours. In two languages and read aloud, so you know how to say them.", ""),
                        ("Learn the language yourself", "Lessons for parents in the same app, at your own pace. We are growing this into a full course, next to the children's.", ""),
                        ("Add a language coach", "Want to go faster? Book a real language coach for online lessons, for your child or for yourself. A single lesson or a package, paid right in the app.", "Extra, booked separately")],
               samen="It all fits together: you see what your child learns in the app and, if you agree, the language coach can see where your child is."),
    "es": dict(label="También para los padres", h2="¿Y tú? Tú también tienes que adaptarte.",
               p="Nestmundo no es solo para los niños. Tú también te ves de repente en el médico, en la puerta del colegio o en una ventanilla, en un idioma que aún no dominas.",
               kaarten=[("Ayuda para traducir en el bolsillo", "Frases listas para el médico, el colegio, el ayuntamiento y los vecinos. En dos idiomas y leídas en voz alta, para que sepas cómo se dicen.", ""),
                        ("Aprende tú también el idioma", "Lecciones para padres en la misma app, a tu ritmo. Lo estamos ampliando hasta un curso completo, junto al de los niños.", ""),
                        ("Un profesor de idiomas", "¿Quieres ir más rápido? Reserva un profesor de idiomas real para clases online, para tu hijo o para ti. Una clase suelta o un paquete, que pagas en la app.", "Extra, se reserva aparte")],
               samen="Todo encaja: ves en la app lo que aprende tu hijo y, si te parece bien, el profesor puede ver en qué punto está."),
}


def ouders_blok(lang):
    o = OUDERS[lang]
    kaarten = "".join(
        f'<div class="okaart reveal{" extra" if tag else ""}" style="--d:{i * 80}ms">'
        + (f'<span class="tag">{e(tag)}</span>' if tag else "")
        + f'<h3>{e(h)}</h3><p class="zacht">{e(p)}</p></div>'
        for i, (h, p, tag) in enumerate(o["kaarten"]))
    return (f'<section class="sectie" id="ouders"><div class="wrap">'
            f'<div class="kop mid reveal"><span class="pill">{e(o["label"])}</span><h2>{e(o["h2"])}</h2>'
            f'<p class="zacht" style="font-size:1.1rem;margin:0">{e(o["p"])}</p></div>'
            f'<div class="okaarten">{kaarten}</div><p class="ook reveal">{e(o["samen"])}</p></div></section>')


import duits
# Duits: de Engelse teksten, vertaald via tools/duits.py
for _d in (T, EXTRA, EXTRA2, BETAAL, OUDERS):
    _d["de"] = duits.vertaal(_d["en"])
# Volgorde op de homepage: leren met beloning voorop, dan regie en spelletjes, familie en voorlezen, klusjes,
# en daarna pas het prikbord, de uitjes en de gids (de verhuishulp staat op de tweede plek).
# In de lijsten hierboven staan de onderwerpen in de oude volgorde; VOLGORDE zet ze om (oude nummers).
VOLGORDE = [2, 0, 1, 3, 4, 6, 5]
for _t in T.values():
    _t["feats"] = [_t["feats"][i] for i in VOLGORDE]
for _x in EXTRA.values():
    _x["q"] = [_x["q"][i] for i in VOLGORDE]
BEELD = [BEELD[i] for i in VOLGORDE]
ZORG_ANKERS = [f"onderwerp-{VOLGORDE.index(int(a.split('-')[1]))}" if a.startswith("onderwerp-") else a for a in ZORG_ANKERS]
import vergelijk
import pijnpunten
import testgezin
import overons
import werkgevers
import partners
import uitgenodigd
import route
VERGELIJK_PAGINAS, VTABEL = None, None


def pagina(lang):
    t, x, y = T[lang], EXTRA[lang], EXTRA2[lang]
    p = t["pad"]
    talen = "".join(
        f'<a href="{p}{TAALPAD[l] or "./"}" hreflang="{l}" lang="{l}"{" aria-current=page" if l == lang else ""}>{l.upper()}</a>'
        for l in ("nl", "en", "es", "de"))
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{TAALPAD[l]}">' for l in ("nl", "en", "es", "de"))
    m = t["menu"]
    voettalen = " · ".join(f'<a href="{p}{TAALPAD[l] or "./"}" hreflang="{l}">{n}</a>'
                           for l, n in (("nl", "Nederlands"), ("en", "English"), ("es", "Español"), ("de", "Deutsch")))

    # kop: laatste zin van de titel krijgt het kleurverloop
    h1 = t["hero_h1"]
    deel1, punt, deel2 = h1.partition(". ")
    h1_html = f'{e(deel1)}.<br><span class="verloop">{e(deel2)}</span>' if punt else e(h1)

    zorgen = "".join(
        f'<a class="zorg reveal" href="#{ZORG_ANKERS[i]}" style="--d:{i * 60}ms"><span class="nr">{i + 1:02d}</span>'
        f'<q>{e(q)}</q><span class="antw">{e(a)}</span></a>'
        for i, (q, a) in enumerate(t["zorgen"]))
    at, ap = x["anders"]
    anders = (f'<div class="anders reveal"><h3>{e(at)}</h3><div class="anders-rij">'
              + "".join(f"<div><b>{e(a)}</b><p>{e(b)}</p></div>" for a, b in ap) + "</div></div>")

    blokken = []
    teller = 0
    for i, f in enumerate(t["feats"]):
        b = BEELD[i]
        li = "".join(f"<li>{e(v)}</li>" for v in f["li"])
        eerlijk = f'<p class="eerlijk">{e(f["eerlijk"])}</p>' if f.get("eerlijk") else ""
        if f.get("meer"):
            eerlijk += f'<p class="meer-link links"><a href="{p}{f["meer"][0]}">{e(f["meer"][1])} →</a></p>'
        tekst = (f'<div class="tekst reveal"><span class="pill">{e(f["label"])}</span><h2>{e(f["h"])}</h2>'
                 f'<blockquote class="citaat"><q>{e(x["q"][i])}</q></blockquote><p class="zacht">{e(f["p"])}</p>'
                 f'<ul class="vinkjes">{li}</ul>{eerlijk}</div>')
        if b.get("voorlezen"):
            om = " om" if teller % 2 else ""
            teller += 1
            blokken.append(
                f'<section class="onderwerp" id="onderwerp-{i}"><div class="wrap grid2{om}">{tekst}'
                f'<div class="reveal tint {TINTEN[i]}">{voorlees_visual(f["mock"])}</div></div></section>')
        elif b["foto"] is None:
            cijfers = "".join(f"<div><b>{e(a)}</b><span>{e(c)}</span></div>" for a, c in t["cijfers"])
            games = apparaat(p, "games", "tab", x["cap"]["games"])
            blokken.append(
                f'<section class="onderwerp" id="onderwerp-{i}"><div class="wrap"><div class="donker reveal">'
                f'<div class="grid2">{tekst}<div class="reveal">{games}<div class="cijfers">{cijfers}</div></div></div>'
                f'</div></div></section>')
        else:
            om = " om" if teller % 2 else ""
            teller += 1
            blokken.append(
                f'<section class="onderwerp" id="onderwerp-{i}"><div class="wrap grid2{om}">{tekst}'
                f'<div class="reveal tint {TINTEN[i]}">{visual(p, b, f, x)}</div></div></section>')

    fases = "".join(f'<div class="fase reveal" style="--d:{i * 80}ms"><span class="stap">{e(y["stap"])} {i + 1}</span>'
                    f'<h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(t["fases"]))
    plannen = ""
    for pl in t["plannen"]:
        tag = f'<span class="tag">{e(pl["tag"])}</span>' if pl.get("tag") else ""
        soort = "founder" if pl["uit"] else "wachtlijst"
        knop = t["plan_knop_founder"] if pl["uit"] else t["plan_knop"]
        cls = "btn" if pl["uit"] else "btn zacht"
        plannen += (f'<div class="plan reveal{" uit" if pl["uit"] else ""}"><div class="plan-in">{tag}<h3>{e(pl["naam"])}</h3>'
                    f'<div class="prijs">{e(pl["prijs"])}<small>{e(pl["per"])}</small></div><p>{e(pl["tekst"])}</p>'
                    f'<a class="{cls}" href="#aanmelden" data-soort="{soort}">{e(knop)}</a></div></div>')
    veilig_link = f' &nbsp;·&nbsp; <a href="{p}veilig-en-prive/">Bekijk het filmpje over veiligheid en privacy →</a>' if lang == "nl" else ""
    beloftes = "".join(f'<div class="belofte reveal" style="--d:{i * 60}ms"><span class="i">{ICOONTJES[i]}</span><b>{e(a)}</b><span>{e(b)}</span></div>'
                       for i, (a, b) in enumerate(t["beloftes"]))
    punten = "".join(f"<li>{e(v)}</li>" for v in t["form_punten"])
    teksten = json.dumps({"ok": t["t_ok"], "dubbel": t["t_dubbel"], "fout": t["t_fout"], "nietActief": t["t_niet"]}, ensure_ascii=False)
    ook_kop, _, ook_rest = t["ook"].partition(":")
    zw = y["zwevend"]

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["titel"])}</title>
<meta name="description" content="{e(t["omschrijving"])}">
<link rel="canonical" href="{SITE}{TAALPAD[lang]}">
{alternates}
<meta property="og:title" content="{e(t["titel"])}">
<meta property="og:description" content="{e(t["omschrijving"])}">
<meta property="og:image" content="{SITE}assets/foto/cover.webp">
<meta property="og:url" content="{SITE}{TAALPAD[lang]}">
<meta name="theme-color" content="#fffaf5">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.bunny.net">
<link rel="stylesheet" href="https://fonts.bunny.net/css?family=inter:400,500,600,700,800&display=swap">
<link rel="stylesheet" href="{p}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#inhoud">{e(m[0])}</a>
<header class="top"><div class="balk">
<a class="logo" href="{p}{TAALPAD[lang] or './'}">{LOGO_LICHT}</a>
<nav class="menu"><a href="#functies">{e(m[0])}</a>{pijnpunten.menu_link(lang, p)}<a href="#prijzen">{e(m[1])}</a><a href="{p}{vergelijk.MAP[lang]}">{e(vergelijk.TEKST[lang]["menu"])}</a><a href="#aanmelden">{e(m[2])}</a></nav>
<div class="talen">{talen}</div>
<a class="btn klein-btn" href="#aanmelden" data-soort="founder">{e(t["cta"])}</a>
</div></header>

<main id="inhoud">
<section class="hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span><span class="b3"></span></div>
<div class="wrap">
<div class="hero-tekst">
<a class="badge" href="#aanmelden" data-soort="founder"><span class="punt"></span>{e(y["badge"])} <span class="pijl">→</span></a>
<h1>{h1_html}</h1>
<p class="lead">{e(t["hero_lead"])}</p>
<div class="knoppen"><a class="btn groot" href="#aanmelden" data-soort="founder">{e(t["cta"])}</a><a class="btn zacht groot" href="#functies">{e(t["cta2"])}</a></div>
<ul class="chips">{"".join(f"<li>{e(c)}</li>" for c in t["chips"])}</ul>
</div>
<div class="podium">
<div class="podium-kader"><img class="foto" src="{p}assets/foto/cover.webp" alt="{e(t["hero_alt"])}" width="1280" height="720" fetchpriority="high"></div>
<figure class="tab zweef1"><div class="scherm"><img src="{p}assets/img/leren-es.webp" alt="{e(x["hero_tab"])}" width="1200" height="833"></div></figure>
<figure class="tel zweef2"><div class="scherm"><img src="{p}assets/img/ouder-home.webp" alt="{e(x["hero_tel"])}" width="600" height="1298"></div></figure>
<div class="glas g1 zweef2"><b>{e(zw[0][0])}</b><span>{e(zw[0][1])}</span></div>
<div class="glas g2 zweef1"><b>{e(zw[1][0])}</b><span>{e(zw[1][1])}</span></div>
</div>
</div></section>

<section class="sectie" id="functies"><div class="wrap">
<div class="kop mid reveal"><span class="pill">{e(t["zorgen_label"])}</span><h2>{e(t["zorgen_h2"])}</h2></div>
<div class="zorgen">{zorgen}</div>
{anders}
</div></section>

{"".join(blokken)}

{ouders_blok(lang)}

<section class="sectie reis" id="reis"><div class="wrap">
<div class="kop mid reveal"><span class="pill">{e(t["reis_label"])}</span><h2>{e(t["reis_h2"])}</h2></div>
<div class="fasen">{fases}</div>
<p class="ook reveal"><b>{e(ook_kop)}:</b>{e(ook_rest)}</p>
</div></section>

{vergelijk.thuis_blok(globals(), lang, p, VTABEL)}

<section class="sectie" id="prijzen"><div class="wrap">
<div class="kop mid reveal"><span class="pill">{e(t["prijs_label"])}</span><h2>{e(t["prijs_h2"])}</h2><p class="zacht" style="font-size:1.1rem;margin:0">{e(t["prijs_sub"])}</p></div>
<div class="plannen">{plannen}</div>
{betaal_blok(lang)}
<p class="gratis reveal">{t["prijs_noot"]}</p>
</div></section>

<section class="sectie kort"><div class="wrap">
<div class="kop mid reveal"><h2>{e(t["beloftes_h2"])}</h2></div>
<div class="beloftes">{beloftes}</div>
<p class="meer-link reveal"><a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["link"])} →</a>{veilig_link}</p>
</div></section>

<section class="sectie" id="aanmelden"><div class="wrap">
<div class="cta-paneel reveal">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="intro">
<span class="pill licht">{e(t["form_label"])}</span>
<h2>{e(t["form_h2"])}</h2>
<p>{e(t["form_p"])}</p>
<ul class="vinkjes">{punten}</ul>
</div>
<form class="wl" id="wachtlijst-form" novalidate>
<p class="formkop">{e(y["formkop"])}</p>
<fieldset class="veld"><legend>{e(t["f_soort"])}</legend><div class="keuze">
<label><input type="radio" name="soort" value="founder" checked><span><b>{e(t["f_founder"])}</b><br><span class="klein">{e(t["f_founder_uitleg"])}</span></span></label>
<label><input type="radio" name="soort" value="wachtlijst"><span><b>{e(t["f_wacht"])}</b><br><span class="klein">{e(t["f_wacht_uitleg"])}</span></span></label>
</div></fieldset>
<div class="rij2">
<div class="veld"><label for="f-voornaam">{e(t["f_voornaam"])}</label><input type="text" id="f-voornaam" name="voornaam" maxlength="80" autocomplete="given-name"></div>
<div class="veld"><label for="f-email">{e(t["f_email"])}</label><input type="email" id="f-email" name="email" required maxlength="254" autocomplete="email"></div>
</div>
<div class="veld"><label for="f-plan">{e(t["f_plan"])}</label><select id="f-plan" name="verhuisplan">{opties(t["f_plan_opties"])}</select></div>
<div class="rij2">
<div class="veld"><label for="f-regio">{e(t["f_regio"])}</label><select id="f-regio" name="regio">{opties(t["f_regio_opties"])}</select></div>
<div class="veld"><label for="f-kinderen">{e(t["f_kinderen"])}</label><select id="f-kinderen" name="kinderen">{opties(t["f_kinderen_opties"])}</select></div>
</div>
<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="veld vink"><input type="checkbox" id="f-ok" name="toestemming" value="ja" required><label for="f-ok">{e(t["f_ok"])}</label></div>
<button class="btn groot" type="submit">{e(t["f_knop"])}</button>
<div class="melding" id="wachtlijst-melding" role="status" aria-live="polite"></div>
<p class="klein" style="margin:14px 0 0">{e(t["f_privacy"])} <a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["menu"])}</a></p>
</form>
</div>
</div></section>
</main>

<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · {voettalen} · <a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["menu"])}</a>{(' · <a href="' + p + 'over-ons/">Over ons</a>') if lang == "nl" else ""}{werkgevers.voet_link(lang, p)}{partners.voet_link(lang, p)}</span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>

<script type="application/json" id="wachtlijst-teksten">{teksten}</script>
<script src="{p}assets/config.js"></script>
<script src="{p}assets/wachtlijst.js"></script>
<script src="{p}assets/effecten.js"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Privacypagina: wat we bewaren, waarom en hoe lang
# ---------------------------------------------------------------------------
PRIVACY = {
    "nl": dict(
        titel="Privacy · wat Nestmundo bewaart en hoe lang", menu="Privacy", terug="Terug naar de homepage",
        link="Wat we bewaren en hoe lang", label="Privacy",
        h1="Wat we bewaren, waarom en hoe lang",
        intro="Nestmundo is een app voor gezinnen met kinderen. Daarom gaan we zuinig om met gegevens: we bewaren alleen wat nodig is om de app te laten werken, en jij kunt het altijd zelf weer weghalen.",
        kol=("Wat", "Waarom", "Hoe lang"),
        rijen=[('Wachtlijst', 'Je e-mailadres, en als je die invult je voornaam, verhuisplan, regio en aantal kinderen.', 'Om je te laten weten wanneer je kunt beginnen.', 'Tot de start, of tot je je afmeldt.'),
            ('Account van ouders', 'Je e-mailadres. Je mobiele nummer alleen als je dat zelf invult. Geen adres.', 'Om in te loggen en je gezin te beheren.', 'Zolang je account bestaat.'),
            ('Kinderen', 'Een voornaam of bijnaam, de groep of het niveau, en voortgang zoals stickers en speeltijd. Kinderen hebben geen e-mailadres of telefoonnummer.', 'Zodat de app weet wat je kind al kan en hoeveel speeltijd er nog is.', 'Zolang je account bestaat.'),
            ('Wat kinderen doen op de tablet', 'Hoeveel minuten er is gespeeld en gekeken, welk spel of welk kanaal, de titel van het filmpje, de leerrondes met de score, en met wie er hoe lang is gevideobeld.', 'Zodat jij als ouder ziet wat je kind doet en waar het staat met leren. Alleen de ouders van jullie gezin zien dit, je kind niet.', 'Welk spel, kanaal of filmpje: 35 dagen. De minuten en leerrondes zolang je account bestaat.'),
            ('Tekeningen', 'Een foto van de tekening op papier. De app verkleint hem op het toestel en haalt de locatie en andere fotogegevens eruit.', 'Zodat jij hem ziet en hij in het tekenboek komt. Alleen jullie gezin ziet hem.', 'Zolang je account bestaat.'),
            ('Voorleesopnames', 'De opnames waarin opa, oma of jij een boek of verhaal voorleest.', 'Zodat je kind ze kan terugluisteren. Alleen jullie gezin hoort ze.', 'Tot jij ze verwijdert. Dat kan per opname, met één tik.'),
            ("Foto's bij uitjes", 'Een foto die jij bij een uitje deelt. Gezichten dek je af met een smiley, en de locatie en fotogegevens gaan eruit. Dat gebeurt op je eigen toestel: de originele foto gaat nooit naar ons.', 'Zodat andere gezinnen zien hoe het uitje is.', 'Zolang het uitje op de kaart staat. Zolang je lid bent, kun je hem zelf weghalen. Stop je met Nestmundo, dan blijft hij staan zonder naam: hij hoort dan bij het uitje. Staat er iemand herkenbaar op, dan zetten we op verzoek een smiley over die persoon. Lukt dat niet, dan halen we de foto weg.'),
            ('Vragen in de verhuisgids', 'Je vraag of antwoord. Telefoonnummers, e-mailadressen, links en de namen van je gezin halen we er automatisch uit.', 'Om andere gezinnen iets te vragen over de verhuizing.', 'Zolang je lid bent, kun je het zelf weghalen. Stop je met Nestmundo, dan blijft het staan zonder naam, zodat andere gezinnen er nog iets aan hebben.'),
            ('Taallessen', 'Wanneer de les is en met welke coach. Lessen worden nooit opgenomen.', 'Om lessen te plannen en af te rekenen.', 'Zolang je account bestaat.'),
            ('Betalingen', 'Wie betaald heeft en welk abonnement. Kaart- en bankgegevens regelt de betaalprovider; die zien wij niet.', 'Voor je abonnement en de facturen.', 'Facturen 7 jaar, omdat de wet dat vraagt.'),
            ('Uitnodigen en partners', 'Met welke code een gezin is aangebracht, en de betalingen in het eerste jaar (zonder naam). Van partners: naam, e-mail, bedrijf, KvK- of btw-nummer en IBAN.', 'Voor de korting, de gratis maand en de commissie.', 'Zolang de code loopt; boekhouding 7 jaar.'),
            ('Prikbord', 'Je bericht met een plaatsnaam. Je voornaam alleen als je dat aanvinkt, anders staat er “Een gezin”. Nummers, e-mailadressen, links en namen uit je gezin halen we uit openbare berichten. Je nummer delen kan alleen in een privéreactie die alleen jullie twee zien.', 'Om iets te vragen of aan te bieden aan andere ouders. Kinderen kunnen niet op het prikbord.', 'Een bericht verdwijnt na 60 dagen.'),
            ('Videobellen met familie en vrienden', 'Niets van het gesprek: er wordt nooit iets opgenomen. Wel hoeveel minuten er gebeld is, voor de 5 uur video per maand.', 'Zodat we het tegoed kunnen bijhouden. Jij zet per familielid of vriend en per kind aan of ze mogen bellen.', 'Het tegoed per maand.')],
        diensten_h='Welke diensten we gebruiken, en wat zij krijgen', diensten_i='Je gegevens staan in onze eigen database. Voor een paar onderdelen werken we met een andere dienst. Die krijgt alleen wat nodig is, nooit meer.', diensten_k=('Dienst', 'Waar'),
        diensten=[('Supabase', "Onze database, het inloggen en de opslag van foto's en opnames. Hier staan je gegevens.", 'Frankfurt, Duitsland (EU)'),
            ('Vercel', 'Laat de app zien in je browser. Ziet je IP-adres, zoals elke website, maar bewaart geen gegevens van je gezin.', 'Wereldwijd netwerk, bedrijf in de VS'),
            ('Stripe', 'Regelt de betalingen. Alleen Stripe ziet je kaart- of bankgegevens.', 'Ierland'),
            ('Google Play', 'Regelt het abonnement als je in de Android-app betaalt. Google ziet de aankoop via je Google-account; wij zien alleen welk abonnement je hebt.', 'Ierland, bedrijf in de VS'),
            ('RevenueCat', 'Houdt bij welk abonnement je gezin heeft, of je nu op de website of in de app betaalt. Krijgt alleen een gezinsnummer, geen naam of e-mailadres.', 'VS'),
            ('Whereby', 'De videoverbinding bij taallessen en bij videobellen met familie en vrienden. Er wordt niets opgenomen.', 'Noorwegen'),
            ('DeepL', 'Vertaalt tips, vragen en prikbordberichten naar jouw taal. Alleen de tekst gaat erheen, zonder naam of gezin.', 'Duitsland'),
            ('ElevenLabs', 'Spreekt vaste zinnen van de app in, zoals uitleg bij een spel. Zinnen met een naam uit je gezin gaan er nooit heen: die leest je eigen toestel voor.', 'VS'),
            ('YouTube', 'Speelt alleen filmpjes van kanalen die jij kiest, in de speler zonder volgcookies. YouTube ziet wel dat er een filmpje wordt bekeken.', 'VS'),
            ('OpenStreetMap', 'De kaart bij uitjes, en een plek opzoeken op naam. Ziet je IP-adres als de kaart laadt.', 'Verenigd Koninkrijk'),
            ('MapTiler', 'De kaart bij uitjes, en een plek opzoeken op naam. Ziet je IP-adres als de kaart laadt.', 'Zwitserland'),
            ('Cloudflare Turnstile', 'Controleert bij het aanmelden in de app dat je geen robot bent, zonder volgcookies.', 'VS')],
        site_h='Deze website',
        site=['Geen cookies. We tellen bezoeken met een eigen teller: welke pagina, hoe ver je scrolt en waar je klikt. Zonder je IP-adres en zonder je te herkennen, en de cijfers blijven in onze eigen database. Staat “niet volgen” aan in je browser, dan tellen we je niet.', 'De filmpjes staan op onze eigen site, niet op YouTube. Er kijkt dus niemand mee.', 'De letters staan op onze eigen server. De site vraagt niets op bij een andere partij.', 'De site staat bij GitHub Pages. Die ziet je IP-adres, zoals elke host.', 'Google Search Console laat ons alleen opgetelde zoekcijfers zien. Er staat geen code van Google op de site.'],
        weg_h="Verwijderen is echt verwijderen",
        weg=["Een voorleesopname, foto of bericht verwijder je zelf, op elk moment.",
             "Verwijder je je account, dan halen we alles van je gezin direct weg: profielen, voortgang, tekeningen, opnames en prikbordberichten.",
             "Wat je met andere gezinnen deelde (foto's en reacties bij uitjes, vragen en antwoorden, aanbevelingen) blijft altijd staan zonder naam: het hoort bij het uitje en de community, zodat anderen er iets aan blijven hebben. Staat er toch iets in dat naar jou of je kind te herleiden is, zoals een herkenbaar gezicht? Meld het of mail ons, dan maken we het onherkenbaar, bijvoorbeeld met een smiley, of halen we het weg.",
             "Alleen wij weten dan nog van welk gezin een gedeelde bijdrage was, voor als iemand iets meldt. Mail ons en we wissen ook dat.",
             "Uit onze back-ups is het binnen 30 dagen ook verdwenen. Alleen facturen bewaren we langer, omdat de wet dat vraagt."],
        nooit_h="Wat we nooit doen",
        nooit=["Gegevens verkopen of delen voor reclame.", "Reclame tonen in de app.", "Je adres vragen of de locatie van je kind bijhouden.",
               "Kinderen laten chatten met mensen die jij niet hebt goedgekeurd.", "Volgcookies op deze website gebruiken."],
        waar="Gezichten zoeken op foto's gebeurt op je eigen toestel. Daarvoor gaat niets naar buiten.",
        wie="Nestmundo is een product van Fransieee B.V. (KvK 82467218). Zij is verantwoordelijk voor je gegevens.",
        noot="Nestmundo is in ontwikkeling. Zo bouwen we de app. Bij de start komt er een volledige privacyverklaring.",
    ),
    "en": dict(
        titel="Privacy · what Nestmundo keeps and for how long", menu="Privacy", terug="Back to the homepage",
        link="What we keep and for how long", label="Privacy",
        h1="What we keep, why, and for how long",
        intro="Nestmundo is an app for families with children. So we are careful with data: we only keep what the app needs to work, and you can always remove it yourself.",
        kol=("What", "Why", "How long"),
        rijen=[('Waiting list', 'Your email address, and if you fill them in, your first name, moving plans, region and number of children.', 'To tell you when you can start.', 'Until launch, or until you unsubscribe.'),
            ('Parent account', 'Your email address. Your phone number only if you add it. No address.', 'To log in and manage your family.', 'As long as your account exists.'),
            ('Children', 'A first name or nickname, school level, and progress such as stickers and play time. Children have no email address or phone number.', 'So the app knows what your child can do and how much play time is left.', 'As long as your account exists.'),
            ('What children do on the tablet', 'How many minutes were spent playing and watching, which game or channel, the title of the video, the learning rounds with their score, and who they video called and for how long.', 'So you as a parent can see what your child does and how their learning is going. Only the parents in your family see this, not your child.', 'Which game, channel or video: 35 days. The minutes and learning rounds as long as your account exists.'),
            ('Drawings', 'A photo of the drawing on paper. The app shrinks it on the device and removes the location and other photo data.', 'So you see it and it goes into the drawing book. Only your family sees it.', 'As long as your account exists.'),
            ('Read-aloud recordings', 'Recordings of grandparents, or you, reading a book or story.', 'So your child can listen again. Only your family hears them.', 'Until you delete them, one tap per recording.'),
            ('Photos of outings', 'A photo you share of an outing. You cover faces with a smiley, and the location and photo data are removed. This happens on your own device: the original photo never reaches us.', 'So other families see what the outing is like.', 'As long as the outing is on the map. While you are a member, you can remove it yourself. If you leave Nestmundo, it stays without your name: it then belongs to the outing. If someone is recognisable, we put a smiley over them on request. If that is not enough, we take the photo down.'),
            ('Questions in the moving guide', "Your question or answer. We automatically remove phone numbers, email addresses, links and your family's names.", 'To ask other families about the move.', 'While you are a member, you can remove it yourself. If you leave Nestmundo, it stays without your name, so other families can still use it.'),
            ('Language lessons', 'When the lesson is and with which coach. Lessons are never recorded.', 'To plan and pay for lessons.', 'As long as your account exists.'),
            ('Payments', 'Who paid and which plan. Card and bank details are handled by the payment provider; we never see them.', 'For your subscription and invoices.', 'Invoices 7 years, because the law requires it.'),
            ('Invitations and partners', 'Which code brought a family in, and the payments in the first year (without names). For partners: name, email, company, company or VAT number and IBAN.', 'For the discount, the free month and the commission.', 'As long as the code runs; accounts 7 years.'),
            ('Notice board', 'Your post with a place name. Your first name only if you tick the box, otherwise it says “A family”. We remove numbers, email addresses, links and the names of your family from public posts. You can only share your number in a private reply that only the two of you see.', 'To ask for or offer something to other parents. Children cannot use the notice board.', 'A post disappears after 60 days.'),
            ('Video calls with family and friends', 'Nothing of the call: nothing is ever recorded. Only how many minutes were used, for the 5 hours of video a month.', 'To keep track of the allowance. You choose per family member or friend and per child whether they may call.', 'The allowance per month.')],
        diensten_h='Which services we use, and what they get', diensten_i='Your data is in our own database. For a few parts we work with another service. It only gets what it needs, never more.', diensten_k=('Service', 'Where'),
        diensten=[('Supabase', 'Our database, logging in, and storage of photos and recordings. This is where your data is.', 'Frankfurt, Germany (EU)'),
            ('Vercel', 'Shows the app in your browser. Sees your IP address, like any website, but keeps no family data.', 'Global network, US company'),
            ('Stripe', 'Handles payments. Only Stripe sees your card or bank details.', 'Ireland'),
            ('Google Play', 'Handles the subscription when you pay in the Android app. Google sees the purchase through your Google account; we only see which plan you have.', 'Ireland, US company'),
            ('RevenueCat', 'Keeps track of which plan your family has, whether you pay on the website or in the app. Only gets a family number, no name or email address.', 'US'),
            ('Whereby', 'The video connection for language lessons and video calls with family and friends. Nothing is recorded.', 'Norway'),
            ('DeepL', 'Translates tips, questions and notice board posts into your language. Only the text goes there, without a name or family.', 'Germany'),
            ('ElevenLabs', "Voices fixed sentences in the app, such as game instructions. Sentences with a family member's name never go there: your own device reads those.", 'US'),
            ('YouTube', 'Plays only videos from channels you choose, in the player without tracking cookies. YouTube does see that a video is watched.', 'US'),
            ('OpenStreetMap', 'The map for outings, and looking up a place by name. Sees your IP address when the map loads.', 'United Kingdom'),
            ('MapTiler', 'The map for outings, and looking up a place by name. Sees your IP address when the map loads.', 'Switzerland'),
            ('Cloudflare Turnstile', 'Checks that you are not a robot when you sign up in the app, without tracking cookies.', 'US')],
        site_h='This website',
        site=['No cookies. We count visits with our own counter: which page, how far you scroll and where you click. Without your IP address and without recognising you, and the numbers stay in our own database. If “do not track” is on in your browser, we do not count you.', 'The videos are on our own site, not on YouTube. So nobody is watching along.', 'The fonts are on our own server. The site loads nothing from anyone else.', 'The site is hosted on GitHub Pages, which sees your IP address like any host.', 'Google Search Console only shows us totals of search figures. There is no Google code on the site.'],
        weg_h="Deleting really means deleting",
        weg=["You can delete a recording, photo or post yourself, at any time.",
             "Close your account and we remove everything of your family straight away: profiles, progress, drawings, recordings and notice board posts.",
             "What you shared with other families (photos and comments on outings, questions and answers, recommendations) always stays without your name: it belongs to the outing and the community, so others can keep using it. Does something still point to you or your child, such as a recognisable face? Report it or email us and we will make it unrecognisable, for example with a smiley, or take it down.",
             "Only we still know which family a shared post came from, in case someone reports something. Email us and we delete that too.",
             "It is also gone from our backups within 30 days. Only invoices are kept longer, because the law requires it."],
        nooit_h="What we never do",
        nooit=["Sell data or share it for advertising.", "Show ads in the app.", "Ask for your address or track your child's location.",
               "Let children chat with people you have not approved.", "Use tracking cookies on this website."],
        waar='Finding faces in photos happens on your own device. Nothing leaves it for that.',
        wie="Nestmundo is a product of Fransieee B.V. (Dutch Chamber of Commerce 82467218), which is responsible for your data.",
        noot="Nestmundo is in development. This is how we are building the app. A full privacy policy will follow at launch.",
    ),
    "es": dict(
        titel="Privacidad · qué guarda Nestmundo y durante cuánto tiempo", menu="Privacidad", terug="Volver a la página principal",
        link="Qué guardamos y durante cuánto tiempo", label="Privacidad",
        h1="Qué guardamos, por qué y durante cuánto tiempo",
        intro="Nestmundo es una app para familias con niños. Por eso cuidamos los datos: solo guardamos lo necesario para que la app funcione, y siempre puedes borrarlo tú.",
        kol=("Qué", "Por qué", "Cuánto tiempo"),
        rijen=[('Lista de espera', 'Tu correo y, si los rellenas, tu nombre, planes de mudanza, región y número de hijos.', 'Para avisarte cuando puedas empezar.', 'Hasta el lanzamiento o hasta que te des de baja.'),
            ('Cuenta de los padres', 'Tu correo. Tu móvil solo si lo añades tú. Sin dirección.', 'Para entrar y gestionar tu familia.', 'Mientras exista tu cuenta.'),
            ('Hijos', 'Un nombre o apodo, el nivel escolar y el progreso, como pegatinas y tiempo de juego. Los niños no tienen correo ni teléfono.', 'Para que la app sepa qué sabe tu hijo y cuánto tiempo de juego le queda.', 'Mientras exista tu cuenta.'),
            ('Lo que hacen los niños en la tablet', 'Cuántos minutos han jugado y visto, qué juego o canal, el título del vídeo, las rondas de aprendizaje con su resultado, y con quién ha hecho videollamadas y cuánto tiempo.', 'Para que tú, como padre o madre, veas lo que hace tu hijo y cómo va aprendiendo. Solo lo ven los padres de vuestra familia, no tu hijo.', 'Qué juego, canal o vídeo: 35 días. Los minutos y las rondas mientras exista tu cuenta.'),
            ('Dibujos', 'Una foto del dibujo en papel. La app la reduce en el dispositivo y quita la ubicación y otros datos de la foto.', 'Para que tú lo veas y entre en el cuaderno de dibujos. Solo tu familia lo ve.', 'Mientras exista tu cuenta.'),
            ('Grabaciones de lectura', 'Las grabaciones de los abuelos, o tuyas, leyendo un libro o un cuento.', 'Para que tu hijo las vuelva a escuchar. Solo tu familia las oye.', 'Hasta que las borres, con un toque por grabación.'),
            ('Fotos de excursiones', 'Una foto que compartes de una excursión. Tapas las caras con un emoticono y se quitan la ubicación y los datos de la foto. Todo pasa en tu dispositivo: la foto original nunca nos llega.', 'Para que otras familias vean cómo es la excursión.', 'Mientras la excursión esté en el mapa. Mientras seas miembro, puedes quitarla tú. Si dejas Nestmundo, se queda sin tu nombre: pasa a formar parte de la excursión. Si se reconoce a alguien, le ponemos un emoticono encima si lo pides. Si eso no basta, quitamos la foto.'),
            ('Preguntas en la guía de mudanza', 'Tu pregunta o respuesta. Quitamos automáticamente teléfonos, correos, enlaces y los nombres de tu familia.', 'Para preguntar a otras familias sobre la mudanza.', 'Mientras seas miembro, puedes quitarla tú. Si dejas Nestmundo, se queda sin tu nombre, para que otras familias la sigan aprovechando.'),
            ('Clases de idioma', 'Cuándo es la clase y con qué profesor. Las clases nunca se graban.', 'Para planificar y pagar las clases.', 'Mientras exista tu cuenta.'),
            ('Pagos', 'Quién pagó y qué plan. Los datos de tarjeta y banco los gestiona el proveedor de pagos; nosotros no los vemos.', 'Para tu suscripción y las facturas.', 'Facturas 7 años, porque lo exige la ley.'),
            ('Invitaciones y socios', 'Con qué código llegó una familia y los pagos del primer año (sin nombres). De los socios: nombre, correo, empresa, NIF o número de IVA e IBAN.', 'Para el descuento, el mes gratis y la comisión.', 'Mientras el código esté activo; contabilidad 7 años.'),
            ('Tablón', 'Tu anuncio con el nombre de un lugar. Tu nombre solo si marcas la casilla; si no, pone “Una familia”. Quitamos teléfonos, correos, enlaces y los nombres de tu familia de los anuncios públicos. Tu número solo se puede compartir en una respuesta privada que solo veis los dos.', 'Para pedir u ofrecer algo a otros padres. Los niños no pueden usar el tablón.', 'Un anuncio desaparece a los 60 días.'),
            ('Videollamadas con familia y amigos', 'Nada de la llamada: nunca se graba nada. Solo cuántos minutos se han usado, para las 5 horas de vídeo al mes.', 'Para llevar la cuenta del saldo. Tú decides por familiar o amigo y por hijo si pueden llamar.', 'El saldo por mes.')],
        diensten_h='Qué servicios usamos y qué reciben', diensten_i='Tus datos están en nuestra propia base de datos. Para algunas partes trabajamos con otro servicio. Solo recibe lo que necesita, nunca más.', diensten_k=('Servicio', 'Dónde'),
        diensten=[('Supabase', 'Nuestra base de datos, el inicio de sesión y el almacenamiento de fotos y grabaciones. Aquí están tus datos.', 'Fráncfort, Alemania (UE)'),
            ('Vercel', 'Muestra la app en tu navegador. Ve tu dirección IP, como cualquier web, pero no guarda datos de tu familia.', 'Red mundial, empresa de EE. UU.'),
            ('Stripe', 'Gestiona los pagos. Solo Stripe ve los datos de tu tarjeta o banco.', 'Irlanda'),
            ('Google Play', 'Gestiona la suscripción cuando pagas en la app de Android. Google ve la compra a través de tu cuenta de Google; nosotros solo vemos qué plan tienes.', 'Irlanda, empresa de EE. UU.'),
            ('RevenueCat', 'Lleva el control del plan de tu familia, pagues en la web o en la app. Solo recibe un número de familia, sin nombre ni correo electrónico.', 'EE. UU.'),
            ('Whereby', 'La conexión de vídeo de las clases de idioma y de las videollamadas con familia y amigos. No se graba nada.', 'Noruega'),
            ('DeepL', 'Traduce consejos, preguntas y anuncios del tablón a tu idioma. Solo va el texto, sin nombre ni familia.', 'Alemania'),
            ('ElevenLabs', 'Pone voz a frases fijas de la app, como las instrucciones de un juego. Las frases con el nombre de alguien de tu familia nunca van allí: las lee tu propio dispositivo.', 'EE. UU.'),
            ('YouTube', 'Solo reproduce vídeos de los canales que eliges, en el reproductor sin cookies de seguimiento. YouTube sí ve que se mira un vídeo.', 'EE. UU.'),
            ('OpenStreetMap', 'El mapa de las excursiones, y buscar un sitio por su nombre. Ve tu dirección IP al cargar el mapa.', 'Reino Unido'),
            ('MapTiler', 'El mapa de las excursiones, y buscar un sitio por su nombre. Ve tu dirección IP al cargar el mapa.', 'Suiza'),
            ('Cloudflare Turnstile', 'Comprueba que no eres un robot al registrarte en la app, sin cookies de seguimiento.', 'EE. UU.')],
        site_h='Esta web',
        site=['Sin cookies. Contamos las visitas con nuestro propio contador: qué página, hasta dónde bajas y dónde haces clic. Sin tu dirección IP y sin reconocerte, y las cifras se quedan en nuestra propia base de datos. Si tienes activado “no rastrear” en tu navegador, no te contamos.', 'Los vídeos están en nuestra propia web, no en YouTube. Así nadie mira contigo.', 'Las letras están en nuestro propio servidor. La web no pide nada a terceros.', 'La web está alojada en GitHub Pages, que ve tu dirección IP como cualquier alojamiento.', 'Google Search Console solo nos muestra totales de búsquedas. No hay código de Google en la web.'],
        weg_h="Borrar es borrar de verdad",
        weg=["Puedes borrar tú una grabación, foto o mensaje en cualquier momento.",
             "Si cierras tu cuenta, borramos todo lo de tu familia al instante: perfiles, progreso, dibujos, grabaciones y anuncios del tablón.",
             "Lo que compartiste con otras familias (fotos y comentarios de excursiones, preguntas y respuestas, recomendaciones) se queda siempre sin tu nombre: forma parte de la excursión y de la comunidad, para que otros lo sigan aprovechando. ¿Aun así algo lleva a ti o a tu hijo, como una cara reconocible? Avísanos o escríbenos y lo hacemos irreconocible, por ejemplo con un emoticono, o lo quitamos.",
             "Solo nosotros sabemos de qué familia era una aportación compartida, por si alguien informa de algo. Escríbenos y también lo borramos.",
             "En 30 días también desaparece de nuestras copias de seguridad. Solo guardamos las facturas más tiempo, porque lo exige la ley."],
        nooit_h="Lo que nunca hacemos",
        nooit=["Vender datos o compartirlos para publicidad.", "Mostrar anuncios en la app.", "Pedir tu dirección o seguir la ubicación de tu hijo.",
               "Dejar que los niños chateen con personas que no has aprobado.", "Usar cookies de seguimiento en esta web."],
        waar='Buscar caras en las fotos se hace en tu propio dispositivo. Para eso no sale nada.',
        wie="Nestmundo es un producto de Fransieee B.V. (Cámara de Comercio de los Países Bajos 82467218), responsable de tus datos.",
        noot="Nestmundo está en desarrollo. Así estamos construyendo la app. Al lanzarla publicaremos una política de privacidad completa.",
    ),
}


PRIVACY["de"] = duits.vertaal(PRIVACY["en"])


def privacy_pagina(lang):
    t, v = T[lang], PRIVACY[lang]
    p = t["pad"] + "../"
    home = f'{p}{TAALPAD[lang] or "./"}'
    talen = "".join(
        f'<a href="{p}{TAALPAD[l]}privacy/" hreflang="{l}" lang="{l}"{" aria-current=page" if l == lang else ""}>{l.upper()}</a>'
        for l in ("nl", "en", "es", "de"))
    voettalen = " · ".join(f'<a href="{p}{TAALPAD[l]}privacy/" hreflang="{l}">{n}</a>'
                           for l, n in (("nl", "Nederlands"), ("en", "English"), ("es", "Español"), ("de", "Deutsch")))
    k = v["kol"]
    rijen = "".join(
        f'<div class="prow reveal"><h3>{e(a)}</h3><div><span class="pk">{e(k[0])}</span>{e(b)}</div>'
        + (f'<div><span class="pk">{e(k[1])}</span>{e(c)}</div>' if c else '<div></div>')
        + f'<div class="duur"><span class="pk">{e(k[2])}</span>{e(d)}</div></div>'
        for a, b, c, d in v["rijen"])
    weg = "".join(f"<li>{e(x)}</li>" for x in v["weg"])
    diensten = "".join(
        f'<div class="prow reveal"><h3>{e(a)}</h3><div>{e(b)}</div><div></div>'
        f'<div class="duur"><span class="pk">{e(v["diensten_k"][1])}</span>{e(c)}</div></div>'
        for a, b, c in v["diensten"])
    site = "".join(f"<li>{e(x)}</li>" for x in v["site"])
    nooit = "".join(f"<li>{e(x)}</li>" for x in v["nooit"])
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(v["titel"])}</title>
<meta name="description" content="{e(v["intro"])}">
<link rel="canonical" href="{SITE}{TAALPAD[lang]}privacy/">
<meta name="theme-color" content="#fffaf5">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.bunny.net/css?family=inter:400,500,600,700,800&display=swap">
<link rel="stylesheet" href="{p}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="privacy">
<header class="top"><div class="balk">
<a class="logo" href="{home}">{LOGO_LICHT}</a>
<nav class="menu"><a href="{home}">{e(v["terug"])}</a></nav>
<div class="talen">{talen}</div>
<a class="btn klein-btn" href="{home}#aanmelden">{e(t["cta"])}</a>
</div></header>
<main>
<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(v["label"])}</span>
<h1>{e(v["h1"])}</h1>
<p class="lead">{e(v["intro"])}</p>
</div></div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="ptabel">{rijen}</div>
<div class="pblok reveal"><h2>{e(v["diensten_h"])}</h2><p style="margin:0">{e(v["diensten_i"])}</p></div>
<div class="ptabel diensten">{diensten}</div>
<div class="pblok reveal"><h2>{e(v["site_h"])}</h2><ul class="vinkjes">{site}</ul></div>
<div class="pblok groen reveal"><h2>{e(v["weg_h"])}</h2><ul class="vinkjes">{weg}</ul></div>
<div class="pblok reveal"><h2>{e(v["nooit_h"])}</h2><ul class="kruisjes">{nooit}</ul><p class="zacht" style="margin:16px 0 0">{e(v["waar"])} {e(v["wie"])}</p></div>
<p class="gratis">{e(v["noot"])}</p>
</div></section>
</main>
<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · {voettalen}</span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>
<script src="{p}assets/effecten.js"></script>
</body>
</html>
"""


VERGELIJK_PAGINAS, VTABEL = vergelijk.bouw(globals())
for pad, inhoud in {**testgezin.bouw(globals()), **overons.bouw(globals()), **werkgevers.bouw(globals()), **partners.bouw(globals()), **uitgenodigd.bouw(globals())}.items():
    uit = ROOT / pad
    uit.parent.mkdir(parents=True, exist_ok=True)
    uit.write_text(route.stijl(inhoud, pad), encoding="utf-8")
    print("geschreven:", pad)
for pad, inhoud in pijnpunten.bouw(globals()).items():
    uit = ROOT / pad
    uit.parent.mkdir(parents=True, exist_ok=True)
    uit.write_text(route.stijl(inhoud, pad), encoding="utf-8")
    print("geschreven:", pad)
for pad, inhoud in VERGELIJK_PAGINAS.items():
    uit = ROOT / pad
    uit.parent.mkdir(parents=True, exist_ok=True)
    uit.write_text(route.stijl(inhoud, pad), encoding="utf-8")
    print("geschreven:", pad)

for lang in ("nl", "en", "es", "de"):
    uit = ROOT / TAALPAD[lang] / "index.html"
    uit.parent.mkdir(parents=True, exist_ok=True)
    uit.write_text(route.stijl(pagina(lang), uit.relative_to(ROOT)), encoding="utf-8")
    print("geschreven:", uit.relative_to(ROOT))
    uit = ROOT / TAALPAD[lang] / "privacy" / "index.html"
    uit.parent.mkdir(parents=True, exist_ok=True)
    uit.write_text(route.stijl(privacy_pagina(lang), uit.relative_to(ROOT)), encoding="utf-8")
    print("geschreven:", uit.relative_to(ROOT))

import sitemap
sitemap.schrijf()
