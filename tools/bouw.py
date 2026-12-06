"""Maakt index.html (NL), en/index.html en es/index.html uit de teksten hieronder.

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
    omschrijving="Kinderen leren spelenderwijs de nieuwe taal, ouders regelen de verhuizing stap voor stap en opa en oma blijven dichtbij. Spelletjes zonder reclame. Word een van de eerste 250 founder-gezinnen.",
    menu=["Wat het doet", "Prijzen", "Aanmelden"],
    hero_label="Van Nederland naar Spanje",
    hero_h1="Jullie verhuizen naar een nieuw land. Het nest gaat mee.",
    hero_lead="Nestmundo is de gezinsapp voor emigreren met kinderen. Eén veilige plek waar kinderen spelenderwijs de nieuwe taal leren, ouders de verhuizing stap voor stap regelen en opa en oma gewoon dichtbij blijven.",
    chips=["Voor kinderen van 4 tot 12", "Spelletjes zonder reclame", "14 dagen gratis"],
    cta="Word founder-gezin", cta2="Bekijk wat het doet",
    hero_alt="Gezin met kinderen bij een tablet",
    zorgen_label="Herken je dit?",
    zorgen_h2="Emigreren met kinderen is een avontuur. En een stapel zorgen tegelijk.",
    zorgen=[
        ("Mijn kind verstaat de juf niet.", "Al voor vertrek leren, met beloning, in twee talen."),
        ("Ik weet niet wat hij allemaal ziet op die tablet.", "Alleen kanalen en spelletjes die jij goedkeurt."),
        ("Elke dertig seconden een reclame, en dan: koop 500 diamanten.", "Ruim 60 spelletjes zonder reclame en zonder aankopen."),
        ("Opa en oma missen alles.", "Videobellen en samen spelen, zonder wachtwoord."),
        ("We kennen hier nog niemand.", "Prikbord, uitjes en een gids van aanbevolen bedrijven."),
        ("Wat moet ik nu weer regelen?", "Een stappenplan op een tijdlijn, van uitschrijven tot NIE-nummer."),
    ],
    feats=[
        dict(label="Grip op wat je kind ziet", h="Jij bepaalt wat je kind ziet, en hoe lang",
             p="Op YouTube en in gewone apps bepaalt een algoritme wat je kind daarna ziet. In Nestmundo niet.",
             li=["Jij kiest per kind de YouTube-kanalen en de spelletjes.",
                 "Geen zoekbalk en geen eindeloze aanbevelingen.",
                 "Een speeltijdklok per kind, per onderdeel. Bijvoorbeeld filmpjes maximaal 30 minuten per dag.",
                 "Zet de tablet vast als je wilt: op Android wordt Nestmundo het startscherm, eruit kan alleen met jouw pincode."],
             foto="schermtijd", scherm="kind-home", staand=False, alt="Kind met tablet op de bank", salt="Kinderscherm met speeltijdklok"),
        dict(label="Spelletjes zonder reclame", h="Spelletjes zonder reclame. Echt waar.",
             p="Geen reclames, geen knoppen om iets te kopen en geen spelletjes die stoppen tot je betaalt. Je kind speelt gewoon.",
             li=["Ruim 60 spelletjes: memory, tekenen, sorteren, rekenen en het 3D-racespel Turbosprint.",
                 "Elke maand komen er nieuwe bij.",
                 "Alles werkt offline: in de auto, in het vliegtuig en zonder wifi.",
                 "Je betaalt één abonnement per gezin. Daar verdienen we ons geld mee, niet aan je kind."],
             eerlijk="Eerlijk is eerlijk: filmpjes spelen af in de speler van YouTube. Nestmundo toont zelf nooit reclame, maar YouTube kan dat in zijn speler wel doen.",
             foto=None, scherm="games", staand=False, alt="", salt="Overzicht van spelletjes in Nestmundo"),
        dict(label="Leren levert speeltijd op", h="Je kind leert de nieuwe taal, zonder de eigen taal te verliezen",
             p="De eerste maanden op een Spaanse school zijn zwaar. Tegelijk wil je dat het Nederlands op peil blijft, voor opa en oma en voor als jullie ooit teruggaan.",
             li=["Spaans, Nederlands, rekenen en aardrijkskunde, op het niveau van de Nederlandse groepen én de Spaanse cursos.",
                 "Uitleg in beide talen, ook voorgelezen.",
                 "Een vol stickerboek geeft extra speeltijd. Leren loont dus echt.",
                 "Begin al voor vertrek. Ook voor ouders: de zinnen voor de huisarts, het schoolplein en de gemeente."],
             foto="taal", scherm="leren-sommen", staand=False, alt="Kind leert met tablet aan tafel", salt="Rekenopdracht met uitleg in twee talen"),
        dict(label="Bellen met opa en oma", h="Opa en oma blijven erbij, ook op 2.000 kilometer",
             p="Een app met e-mailadres en wachtwoord is voor veel grootouders een drempel. En videobellen met een vijfjarige duurt meestal precies twee minuten.",
             li=["Uitnodigen via WhatsApp, e-mail, sms of QR-code. Geen wachtwoord nodig.",
                 "Videobellen en tegelijk samen spelen, gewoon in je abonnement.",
                 "Alleen met jullie gezin, nooit opgenomen, via Europese servers.",
                 "Opa en oma zien wat de kleinkinderen leren en sturen een duim: knap!"],
             foto="opaoma", scherm="bellen-spelen", staand=False, alt="Grootouders aan het videobellen", salt="Videobellen en samen spelen"),
        dict(label="Prikbord, uitjes en gids", h="Je weg vinden en nieuwe gezinnen leren kennen",
             p="In een nieuw land begin je sociaal bij nul. Facebookgroepen zijn druk en rommelig, en Google toont vooral toeristische plekken.",
             li=["Een prikbord per regio: een hulpvraag, een tip, samen iets doen of spullen te geef.",
                 "De uitjeskaart: speeltuinen, zwembaden, stranden en restaurants met speelhoek, getipt door andere ouders.",
                 "Een gids met gestorías, artsen en makelaars, aanbevolen door gezinnen. Aanbevelingen zijn nooit te koop.",
                 "Jij bepaalt wie je nummer ziet. Kinderen chatten nooit."],
             foto="uitjes", scherm="prikbord", staand=True, alt="Gezin op het strand", salt="Prikbord in je regio"),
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
    fases=[("Voor vertrek", "Verhuisgids met tijdlijn: regio kiezen, NIE-nummer, school aanmelden, uitschrijven bij de gemeente. De kinderen beginnen alvast met Spaans."),
           ("De eerste maanden", "Empadronamiento, huisarts en bank. De uitjeskaart en de eerste koffieafspraak met andere gezinnen."),
           ("Jaar 1 en 2", "De taal blijft groeien, nieuwe vrienden, opa en oma op bezoek. Belastingaangifte in twee landen op een rij.")],
    ook="Ook als je niet verhuist werkt Nestmundo voor elk gezin: spelletjes zonder reclame, zelf bepalen wat je kind ziet, leren voor speeltijd en bellen met opa en oma. De verhuishulp zet je alleen aan als je emigreert.",
    prijs_label="Wat het kost", prijs_h2="Eén abonnement per gezin, alles erin",
    plannen=[
        dict(naam="Per jaar", prijs="€40", per="/jaar", tekst="2 ouders en 3 kinderen, alles erin. Komt neer op €3,33 per maand.", uit=False),
        dict(naam="Founder-gezin", prijs="€25", per="/jaar", tekst="Voor de eerste 250 gezinnen: €89 voor de eerste 3 jaar, daarna altijd €25 per jaar. Plus een jaar cadeau voor een bevriend gezin, en meestemmen over nieuwe functies.", uit=True, tag="Eerste 250 gezinnen"),
        dict(naam="Per maand", prijs="€5", per="/maand", tekst="Maandelijks opzegbaar.", uit=False),
    ],
    plan_knop="Aanmelden", plan_knop_founder="Word founder-gezin",
    prijs_noot="<strong>Eerst 14 dagen alles gratis, zonder creditcard.</strong> Extra kind €10 per jaar. Opa en oma tellen niet mee. Videobellen zit erbij. Prijzen onder voorbehoud.",
    beloftes_h2="Onze beloftes",
    beloftes=[("Zo weinig mogelijk gegevens", "Je e-mailadres, en je mobiele nummer alleen als je dat zelf invult. Geen adres."),
              ("Geen reclame van ons", "Nestmundo toont nooit reclame en heeft geen aankopen in de app."),
              ("Kinderen chatten nooit", "Alleen vaste berichtjes met vriendjes die beide ouders hebben goedgekeurd."),
              ("Jij houdt de regie", "Per kind instellen wat mag, hoe lang en met wie.")],
    form_label="Aanmelden",
    form_h2="Word een van de eerste 250 founder-gezinnen",
    form_p="Nestmundo begint met gezinnen die van Nederland naar Spanje verhuizen. Meld je aan, dan hoor je als eerste wanneer je kunt beginnen. Aanmelden is gratis en zit je nergens aan vast.",
    form_punten=["Founder-gezinnen betalen €89 voor 3 jaar, daarna €25 per jaar", "Een jaar cadeau voor een bevriend gezin", "Meestemmen over nieuwe functies"],
    f_soort="Waarvoor meld je je aan?",
    f_founder="Founder-gezin", f_founder_uitleg="Ik wil een van de eerste 250 zijn",
    f_wacht="Wachtlijst", f_wacht_uitleg="Laat me weten wanneer het kan",
    f_voornaam="Voornaam (mag leeg)", f_email="E-mailadres",
    f_plan="Wanneer verhuizen jullie?",
    f_plan_opties=[("", "Kies…"), ("binnen-6-maanden", "Binnen 6 maanden"), ("6-12-maanden", "Over 6 tot 12 maanden"), ("later", "Later"), ("al-verhuisd", "We wonen er al"), ("niet-verhuizen", "We verhuizen niet, maar willen de app wel")],
    f_regio="Welke regio? (mag leeg)",
    f_regio_opties=[("", "Weet ik nog niet"), ("Costa Blanca", "Costa Blanca"), ("Costa del Sol", "Costa del Sol en Axarquía"), ("Murcia", "Murcia en Costa Cálida"), ("Valencia", "Valencia"), ("Canarische Eilanden", "Canarische Eilanden"), ("Catalonië en Balearen", "Catalonië en Balearen"), ("Anders", "Ergens anders")],
    f_kinderen="Aantal kinderen", f_kinderen_opties=[("", "Kies…"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4 of meer"), ("0", "Geen")],
    f_ok="Ja, Nestmundo mag me mailen over de start. Afmelden kan altijd.",
    f_knop="Aanmelden",
    f_privacy="We gebruiken je gegevens alleen om je te laten weten wanneer Nestmundo start. We delen ze met niemand. Opgeslagen in de EU.",
    t_ok="Gelukt! Je staat op de lijst. We laten het je weten zodra je kunt beginnen.",
    t_dubbel="Dit e-mailadres staat al op de lijst. Tot snel!",
    t_fout="Dat lukte niet. Probeer het straks nog eens.",
    t_niet="Aanmelden is binnenkort mogelijk. Kom over een paar dagen terug.",
    voet="Nestmundo is in ontwikkeling. De schermen zijn voorbeelden; een deel van de functies, zoals videobellen en de opa-en-oma-toegang, komt later. Prijzen onder voorbehoud. Nestmundo geeft geen juridisch of fiscaal advies. Apple, iPad, Android, WhatsApp en YouTube zijn merken van hun eigenaren.",
)

T["en"] = dict(
    pad="../", titel="Nestmundo · the family app for moving abroad with children",
    omschrijving="Children learn the new language through play, parents plan the move step by step, and grandparents stay close. Games without ads. Become one of the first 250 founder families.",
    menu=["What it does", "Pricing", "Sign up"],
    hero_label="From the Netherlands to Spain",
    hero_h1="You are moving to a new country. The nest comes along.",
    hero_lead="Nestmundo is the family app for moving abroad with children. One safe place where children learn the new language through play, parents plan the move step by step, and grandparents stay close.",
    chips=["For children aged 4 to 12", "Games without ads", "14 days free"],
    cta="Become a founder family", cta2="See what it does",
    hero_alt="Family with children around a tablet",
    zorgen_label="Sound familiar?",
    zorgen_h2="Moving abroad with children is an adventure. And a pile of worries at once.",
    zorgen=[
        ("My child can't understand the teacher.", "Start learning before you leave, with rewards, in two languages."),
        ("I don't really know what he watches on that tablet.", "Only channels and games you approve."),
        ("An ad every thirty seconds, then: buy 500 diamonds.", "Over 60 games without ads and without purchases."),
        ("Grandma and grandpa miss everything.", "Video calls and playing together, no password needed."),
        ("We don't know anyone here yet.", "Notice board, outings and a guide to recommended businesses."),
        ("What do I need to sort out next?", "A step-by-step plan on a timeline."),
    ],
    feats=[
        dict(label="Control over what your child sees", h="You decide what your child sees, and for how long",
             p="On YouTube and regular apps, an algorithm decides what your child sees next. Not in Nestmundo.",
             li=["Choose the YouTube channels and games per child.",
                 "No search bar and no endless recommendations.",
                 "A play-time clock per child, per section. For example: videos at most 30 minutes a day.",
                 "Lock the tablet if you like: on Android, Nestmundo becomes the home screen and only your PIN gets you out."],
             foto="schermtijd", scherm="kind-home", staand=False, alt="Child with tablet on the sofa", salt="Child screen with play-time clock"),
        dict(label="Games without ads", h="Games without ads. Really.",
             p="No ads, no buy buttons, and no games that stop until you pay. Your child just plays.",
             li=["Over 60 games: memory, drawing, sorting, maths and the 3D racing game Turbosprint.",
                 "New games every month.",
                 "Everything works offline: in the car, on the plane, without wifi.",
                 "You pay one subscription per family. That is how we earn our money, not from your child."],
             eerlijk="To be fair: videos play in YouTube's own player. Nestmundo never shows ads itself, but YouTube may in its player.",
             foto=None, scherm="games", staand=False, alt="", salt="Games overview in Nestmundo"),
        dict(label="Learning earns play time", h="Your child learns the new language without losing their own",
             p="The first months at a Spanish school are hard. At the same time you want their Dutch to stay strong.",
             li=["Spanish, Dutch, maths and geography at the level of both school systems.",
                 "Explanations in both languages, also read aloud.",
                 "A full sticker book earns extra play time.",
                 "Start before you leave. Parents get useful phrases too."],
             foto="taal", scherm="leren-sommen", staand=False, alt="Child learning with a tablet", salt="Maths exercise in two languages"),
        dict(label="Calls with grandparents", h="Grandparents stay involved, even 2,000 kilometres away",
             p="An app with an email address and password is a hurdle for many grandparents.",
             li=["Invite them via WhatsApp, email, text or QR code. No password needed.",
                 "Video calls while playing games together, included in your subscription.",
                 "Only with your family, never recorded, via European servers.",
                 "They see what the grandchildren learn and can send a thumbs-up."],
             foto="opaoma", scherm="bellen-spelen", staand=False, alt="Grandparents on a video call", salt="Video call and playing together"),
        dict(label="Notice board, outings and guide", h="Find your way and meet other families",
             p="In a new country you start from zero socially.",
             li=["A notice board per region: ask for help, share a tip, do something together.",
                 "The outings map: playgrounds, pools, beaches and restaurants with a play area, tipped by other parents.",
                 "A guide to gestorías, doctors and estate agents recommended by families. Recommendations are never for sale.",
                 "You decide who sees your number. Children never chat."],
             foto="uitjes", scherm="prikbord", staand=True, alt="Family at the beach", salt="Regional notice board"),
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
    fases=[("Before you leave", "A moving guide on a timeline: choose a region, NIE number, school registration. The children start with Spanish."),
           ("The first months", "Town hall registration, GP and bank. The outings map and the first coffee with other families."),
           ("Years 1 and 2", "The language keeps growing, new friends, grandparents visiting. Taxes in two countries explained.")],
    ook="Not moving? Nestmundo works for every family: games without ads, control over what your child sees, learning for play time and calls with grandparents. You only switch on the moving guide if you emigrate.",
    prijs_label="Pricing", prijs_h2="One subscription per family, everything included",
    plannen=[
        dict(naam="Yearly", prijs="€40", per="/year", tekst="2 parents and 3 children, everything included. That is €3.33 a month.", uit=False),
        dict(naam="Founder family", prijs="€25", per="/year", tekst="For the first 250 families: €89 for the first 3 years, then €25 a year forever. Plus a free year for a friend's family, and a vote on new features.", uit=True, tag="First 250 families"),
        dict(naam="Monthly", prijs="€5", per="/month", tekst="Cancel any month.", uit=False),
    ],
    plan_knop="Sign up", plan_knop_founder="Become a founder family",
    prijs_noot="<strong>Try everything free for 14 days, no credit card.</strong> Extra child €10 a year. Grandparents are free. Video calls included. Prices subject to change.",
    beloftes_h2="Our promises",
    beloftes=[("As little data as possible", "Your email address, and your phone number only if you add it. No address."),
              ("No ads from us", "Nestmundo never shows ads and has no in-app purchases."),
              ("Children never chat", "Only fixed messages with friends approved by both sets of parents."),
              ("You stay in control", "Set per child what is allowed, for how long and with whom.")],
    form_label="Sign up",
    form_h2="Become one of the first 250 founder families",
    form_p="Nestmundo starts with families moving from the Netherlands to Spain. Sign up and you will be the first to know when you can start. Signing up is free and without obligation.",
    form_punten=["Founder families pay €89 for 3 years, then €25 a year", "A free year for a friend's family", "A vote on new features"],
    f_soort="What are you signing up for?",
    f_founder="Founder family", f_founder_uitleg="I want to be one of the first 250",
    f_wacht="Waiting list", f_wacht_uitleg="Let me know when it's ready",
    f_voornaam="First name (optional)", f_email="Email address",
    f_plan="When are you moving?",
    f_plan_opties=[("", "Choose…"), ("binnen-6-maanden", "Within 6 months"), ("6-12-maanden", "In 6 to 12 months"), ("later", "Later"), ("al-verhuisd", "We already live there"), ("niet-verhuizen", "We're not moving, but want the app")],
    f_regio="Which region? (optional)",
    f_regio_opties=[("", "Not sure yet"), ("Costa Blanca", "Costa Blanca"), ("Costa del Sol", "Costa del Sol and Axarquía"), ("Murcia", "Murcia and Costa Cálida"), ("Valencia", "Valencia"), ("Canarische Eilanden", "Canary Islands"), ("Catalonië en Balearen", "Catalonia and Balearic Islands"), ("Anders", "Somewhere else")],
    f_kinderen="Number of children", f_kinderen_opties=[("", "Choose…"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4 or more"), ("0", "None")],
    f_ok="Yes, Nestmundo may email me about the launch. I can unsubscribe at any time.",
    f_knop="Sign up",
    f_privacy="We only use your details to tell you when Nestmundo launches. We share them with no one. Stored in the EU.",
    t_ok="Done! You're on the list. We'll let you know as soon as you can start.",
    t_dubbel="This email address is already on the list. See you soon!",
    t_fout="That didn't work. Please try again later.",
    t_niet="Sign-up opens soon. Please come back in a few days.",
    voet="Nestmundo is in development. The screens are examples; some features, such as video calls and grandparent access, come later. Prices subject to change. Nestmundo does not give legal or tax advice. Apple, iPad, Android, WhatsApp and YouTube are trademarks of their owners.",
)

T["es"] = dict(
    pad="../", titel="Nestmundo · la app familiar para mudarse al extranjero con niños",
    omschrijving="Los niños aprenden el nuevo idioma jugando, los padres organizan la mudanza paso a paso y los abuelos siguen cerca. Juegos sin anuncios. Sé una de las primeras 250 familias fundadoras.",
    menu=["Qué hace", "Precios", "Apúntate"],
    hero_label="De los Países Bajos a España",
    hero_h1="Os mudáis a un nuevo país. El nido viene con vosotros.",
    hero_lead="Nestmundo es la app familiar para emigrar con niños. Un lugar seguro donde los niños aprenden el nuevo idioma jugando, los padres organizan la mudanza paso a paso y los abuelos siguen cerca.",
    chips=["Para niños de 4 a 12 años", "Juegos sin anuncios", "14 días gratis"],
    cta="Sé familia fundadora", cta2="Ver qué hace",
    hero_alt="Familia con niños alrededor de una tableta",
    zorgen_label="¿Te suena?",
    zorgen_h2="Emigrar con niños es una aventura. Y a la vez un montón de preocupaciones.",
    zorgen=[
        ("Mi hijo no entiende a la profe.", "Aprender antes de la mudanza, con recompensas, en dos idiomas."),
        ("No sé qué ve en la tableta.", "Solo los canales y juegos que tú apruebas."),
        ("Un anuncio cada treinta segundos y luego: compra 500 diamantes.", "Más de 60 juegos sin anuncios ni compras."),
        ("Los abuelos se lo pierden todo.", "Videollamadas y jugar juntos, sin contraseña."),
        ("Aquí todavía no conocemos a nadie.", "Tablón de anuncios, salidas y una guía de empresas recomendadas."),
        ("¿Qué tengo que hacer ahora?", "Un plan paso a paso en una línea de tiempo."),
    ],
    feats=[
        dict(label="Control sobre lo que ve tu hijo", h="Tú decides qué ve tu hijo, y durante cuánto tiempo",
             p="En YouTube y en las apps normales, un algoritmo decide lo que tu hijo ve después. En Nestmundo no.",
             li=["Eliges los canales de YouTube y los juegos para cada hijo.",
                 "Sin barra de búsqueda y sin recomendaciones infinitas.",
                 "Un reloj de tiempo de juego por hijo y por sección. Por ejemplo, vídeos como máximo 30 minutos al día.",
                 "Bloquea la tableta si quieres: en Android, Nestmundo es la pantalla de inicio y solo se sale con tu PIN."],
             foto="schermtijd", scherm="kind-home", staand=False, alt="Niño con tableta en el sofá", salt="Pantalla infantil con reloj de juego"),
        dict(label="Juegos sin anuncios", h="Juegos sin anuncios. De verdad.",
             p="Sin anuncios, sin botones de compra y sin juegos que se paran hasta que pagas. Tu hijo simplemente juega.",
             li=["Más de 60 juegos: memoria, dibujo, clasificar, matemáticas y el juego de carreras 3D Turbosprint.",
                 "Juegos nuevos cada mes.",
                 "Todo funciona sin conexión: en el coche, en el avión, sin wifi.",
                 "Pagas una suscripción por familia. Así ganamos dinero, no con tu hijo."],
             eerlijk="Para ser justos: los vídeos se reproducen en el reproductor de YouTube. Nestmundo nunca muestra anuncios, pero YouTube puede hacerlo en su reproductor.",
             foto=None, scherm="games", staand=False, alt="", salt="Juegos en Nestmundo"),
        dict(label="Aprender da tiempo de juego", h="Tu hijo aprende el nuevo idioma sin perder el suyo",
             p="Los primeros meses en un colegio español son duros. A la vez quieres que su neerlandés siga fuerte.",
             li=["Español, neerlandés, matemáticas y geografía al nivel de ambos sistemas escolares.",
                 "Explicaciones en los dos idiomas, también leídas en voz alta.",
                 "Un álbum de pegatinas completo da minutos de juego extra.",
                 "Empieza antes de la mudanza. También frases útiles para los padres."],
             foto="taal", scherm="leren-sommen", staand=False, alt="Niño aprendiendo con tableta", salt="Ejercicio de matemáticas en dos idiomas"),
        dict(label="Llamadas con los abuelos", h="Los abuelos siguen presentes, aunque estén a 2.000 kilómetros",
             p="Una app con correo y contraseña es una barrera para muchos abuelos.",
             li=["Invítalos por WhatsApp, correo, SMS o código QR. Sin contraseña.",
                 "Videollamadas mientras juegan juntos, incluidas en tu suscripción.",
                 "Solo con tu familia, nunca grabadas, en servidores europeos.",
                 "Ven lo que aprenden los nietos y pueden mandar un pulgar arriba."],
             foto="opaoma", scherm="bellen-spelen", staand=False, alt="Abuelos en videollamada", salt="Videollamada y juego"),
        dict(label="Tablón, salidas y guía", h="Orientarte y conocer a otras familias",
             p="En un país nuevo empiezas socialmente desde cero.",
             li=["Un tablón por región: pedir ayuda, compartir un consejo, hacer algo juntos.",
                 "El mapa de salidas: parques, piscinas, playas y restaurantes con zona infantil, recomendados por otros padres.",
                 "Una guía de gestorías, médicos e inmobiliarias recomendadas por familias. Las recomendaciones nunca se venden.",
                 "Tú decides quién ve tu número. Los niños nunca chatean."],
             foto="uitjes", scherm="prikbord", staand=True, alt="Familia en la playa", salt="Tablón de anuncios regional"),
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
    fases=[("Antes de irse", "Guía de mudanza con línea de tiempo: elegir región, NIE, inscripción escolar. Los niños empiezan con el español."),
           ("Los primeros meses", "Empadronamiento, médico de cabecera y banco. El mapa de salidas y el primer café con otras familias."),
           ("Años 1 y 2", "El idioma sigue creciendo, nuevos amigos, los abuelos de visita. Impuestos en dos países, explicados.")],
    ook="¿No os mudáis? Nestmundo sirve para cualquier familia: juegos sin anuncios, control sobre lo que ve tu hijo, aprender para ganar tiempo de juego y llamadas con los abuelos. La guía de mudanza solo se activa si emigras.",
    prijs_label="Precios", prijs_h2="Una suscripción por familia, todo incluido",
    plannen=[
        dict(naam="Anual", prijs="€40", per="/año", tekst="2 padres y 3 hijos, todo incluido. Son €3,33 al mes.", uit=False),
        dict(naam="Familia fundadora", prijs="€25", per="/año", tekst="Para las primeras 250 familias: €89 los primeros 3 años, después siempre €25 al año. Además, un año gratis para una familia amiga y voto sobre nuevas funciones.", uit=True, tag="Primeras 250 familias"),
        dict(naam="Mensual", prijs="€5", per="/mes", tekst="Cancela cuando quieras.", uit=False),
    ],
    plan_knop="Apúntate", plan_knop_founder="Sé familia fundadora",
    prijs_noot="<strong>Prueba todo gratis durante 14 días, sin tarjeta.</strong> Hijo adicional €10 al año. Los abuelos no cuentan. Videollamadas incluidas. Precios sujetos a cambios.",
    beloftes_h2="Nuestras promesas",
    beloftes=[("Los mínimos datos posibles", "Tu correo, y tu móvil solo si lo añades tú. Sin dirección."),
              ("Sin anuncios nuestros", "Nestmundo nunca muestra anuncios ni tiene compras en la app."),
              ("Los niños nunca chatean", "Solo mensajes fijos con amigos aprobados por ambos padres."),
              ("Tú tienes el control", "Configura por hijo qué se permite, cuánto tiempo y con quién.")],
    form_label="Apúntate",
    form_h2="Sé una de las primeras 250 familias fundadoras",
    form_p="Nestmundo empieza con familias que se mudan de los Países Bajos a España. Apúntate y serás el primero en saber cuándo puedes empezar. Es gratis y sin compromiso.",
    form_punten=["Las familias fundadoras pagan €89 por 3 años, después €25 al año", "Un año gratis para una familia amiga", "Voto sobre nuevas funciones"],
    f_soort="¿Para qué te apuntas?",
    f_founder="Familia fundadora", f_founder_uitleg="Quiero ser una de las primeras 250",
    f_wacht="Lista de espera", f_wacht_uitleg="Avísame cuando esté lista",
    f_voornaam="Nombre (opcional)", f_email="Correo electrónico",
    f_plan="¿Cuándo os mudáis?",
    f_plan_opties=[("", "Elige…"), ("binnen-6-maanden", "En menos de 6 meses"), ("6-12-maanden", "En 6 a 12 meses"), ("later", "Más adelante"), ("al-verhuisd", "Ya vivimos allí"), ("niet-verhuizen", "No nos mudamos, pero queremos la app")],
    f_regio="¿Qué región? (opcional)",
    f_regio_opties=[("", "Aún no lo sé"), ("Costa Blanca", "Costa Blanca"), ("Costa del Sol", "Costa del Sol y Axarquía"), ("Murcia", "Murcia y Costa Cálida"), ("Valencia", "Valencia"), ("Canarische Eilanden", "Islas Canarias"), ("Catalonië en Balearen", "Cataluña y Baleares"), ("Anders", "En otro sitio")],
    f_kinderen="Número de hijos", f_kinderen_opties=[("", "Elige…"), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4 o más"), ("0", "Ninguno")],
    f_ok="Sí, Nestmundo puede escribirme sobre el lanzamiento. Puedo darme de baja cuando quiera.",
    f_knop="Apuntarme",
    f_privacy="Solo usamos tus datos para avisarte cuando Nestmundo arranque. No los compartimos con nadie. Guardados en la UE.",
    t_ok="¡Hecho! Estás en la lista. Te avisaremos en cuanto puedas empezar.",
    t_dubbel="Este correo ya está en la lista. ¡Hasta pronto!",
    t_fout="No ha funcionado. Inténtalo de nuevo más tarde.",
    t_niet="Pronto podrás apuntarte. Vuelve en unos días.",
    voet="Nestmundo está en desarrollo. Las pantallas son ejemplos; algunas funciones, como las videollamadas y el acceso para abuelos, llegarán más tarde. Precios sujetos a cambios. Nestmundo no ofrece asesoramiento legal ni fiscal. Apple, iPad, Android, WhatsApp y YouTube son marcas de sus propietarios.",
)

TAALPAD = {"nl": "", "en": "en/", "es": "es/"}


def e(s):
    return html.escape(s, quote=True)


def opties(lijst):
    return "".join(f'<option value="{e(v)}">{e(t)}</option>' for v, t in lijst)


def pagina(lang):
    t = T[lang]
    p = t["pad"]
    talen = "".join(
        f'<a href="{p}{TAALPAD[l] or "./"}" hreflang="{l}" lang="{l}"{" aria-current=page" if l == lang else ""}>{l.upper()}</a>'
        for l in ("nl", "en", "es"))
    alternates = "".join(
        f'<link rel="alternate" hreflang="{l}" href="https://www.nestmundo.com/{TAALPAD[l]}">' for l in ("nl", "en", "es"))
    zorgen = "".join(f'<div class="zorg"><q>{e(q)}</q><strong>{e(a)}</strong></div>' for q, a in t["zorgen"])

    feats = []
    for i, f in enumerate(t["feats"]):
        beeld = ""
        if f["foto"]:
            beeld += f'<img class="foto" src="{p}assets/foto/{f["foto"]}.webp" alt="{e(f["alt"])}" width="1280" height="720" loading="lazy">'
            beeld += f'<img class="scherm{" staand" if f["staand"] else ""}" src="{p}assets/img/{f["scherm"]}.webp" alt="{e(f["salt"])}" loading="lazy">'
        else:
            beeld += f'<img class="foto" src="{p}assets/img/{f["scherm"]}.webp" alt="{e(f["salt"])}" width="1200" height="628" loading="lazy">'
        li = "".join(f"<li>{e(x)}</li>" for x in f["li"])
        eerlijk = f'<p class="eerlijk">{e(f["eerlijk"])}</p>' if f.get("eerlijk") else ""
        feats.append(
            f'<div class="feat{" om" if i % 2 else ""}"><div class="tekst"><span class="label">{e(f["label"])}</span>'
            f'<h2>{e(f["h"])}</h2><p>{e(f["p"])}</p><ul>{li}</ul>{eerlijk}</div><div class="beeld">{beeld}</div></div>')

    cijfers = "".join(f"<div><b>{e(a)}</b>{e(b)}</div>" for a, b in t["cijfers"])
    fases = "".join(f'<div class="fase"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["fases"])
    plannen = ""
    for pl in t["plannen"]:
        tag = f'<span class="tag">{e(pl["tag"])}</span>' if pl.get("tag") else ""
        soort = "founder" if pl["uit"] else "wachtlijst"
        knop = t["plan_knop_founder"] if pl["uit"] else t["plan_knop"]
        cls = "btn" if pl["uit"] else "btn licht"
        plannen += (f'<div class="plan{" uit" if pl["uit"] else ""}">{tag}<h3>{e(pl["naam"])}</h3>'
                    f'<div class="prijs">{e(pl["prijs"])}<small>{e(pl["per"])}</small></div><p>{e(pl["tekst"])}</p>'
                    f'<a class="{cls}" href="#aanmelden" data-soort="{soort}">{e(knop)}</a></div>')
    beloftes = "".join(f'<div class="belofte"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["beloftes"])
    punten = "".join(f"<li>{e(x)}</li>" for x in t["form_punten"])
    teksten = json.dumps({"ok": t["t_ok"], "dubbel": t["t_dubbel"], "fout": t["t_fout"], "nietActief": t["t_niet"]}, ensure_ascii=False)
    m = t["menu"]
    voettalen = " · ".join(f'<a href="{p}{TAALPAD[l] or "./"}" hreflang="{l}">{n}</a>' for l, n in (("nl", "Nederlands"), ("en", "English"), ("es", "Español")))

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["titel"])}</title>
<meta name="description" content="{e(t["omschrijving"])}">
<link rel="canonical" href="https://www.nestmundo.com/{TAALPAD[lang]}">
{alternates}
<meta property="og:title" content="{e(t["titel"])}">
<meta property="og:description" content="{e(t["omschrijving"])}">
<meta property="og:image" content="https://www.nestmundo.com/assets/foto/cover.webp">
<meta property="og:url" content="https://www.nestmundo.com/{TAALPAD[lang]}">
<meta name="theme-color" content="#1f4e79">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>
<a class="skip" href="#inhoud">{e(m[0])}</a>
<header class="top"><div class="wrap">
<a class="logo" href="{p}{TAALPAD[lang] or './'}"><img src="{p}assets/favicon.svg" alt="" width="28" height="28"><b>Nest<span>mundo</span></b></a>
<nav class="menu"><a href="#functies">{e(m[0])}</a><a href="#prijzen">{e(m[1])}</a><a href="#aanmelden">{e(m[2])}</a></nav>
<div class="talen">{talen}</div>
</div></header>

<main id="inhoud">
<section class="hero"><div class="wrap">
<div>
<span class="label">{e(t["hero_label"])}</span>
<h1>{e(t["hero_h1"])}</h1>
<p class="lead">{e(t["hero_lead"])}</p>
<ul class="chips">{"".join(f"<li>{e(c)}</li>" for c in t["chips"])}</ul>
<div class="knoppen"><a class="btn" href="#aanmelden" data-soort="founder">{e(t["cta"])}</a><a class="btn licht" href="#functies">{e(t["cta2"])}</a></div>
</div>
<img src="{p}assets/foto/cover.webp" alt="{e(t["hero_alt"])}" width="1280" height="720">
</div></section>

<section><div class="wrap">
<div class="kop"><span class="label">{e(t["zorgen_label"])}</span><h2>{e(t["zorgen_h2"])}</h2></div>
<div class="zorgen">{zorgen}</div>
</div></section>

<section id="functies" style="padding-top:20px"><div class="wrap">
{"".join(feats)}
</div></section>

<section class="cijfers" style="padding:44px 0"><div class="wrap"><div class="rij">{cijfers}</div></div></section>

<section><div class="wrap">
<div class="kop"><span class="label">{e(t["reis_label"])}</span><h2>{e(t["reis_h2"])}</h2></div>
<div class="tijdlijn">{fases}</div>
<p class="noot">{e(t["ook"])}</p>
</div></section>

<section class="prijzen" id="prijzen"><div class="wrap">
<div class="kop"><span class="label">{e(t["prijs_label"])}</span><h2>{e(t["prijs_h2"])}</h2></div>
<div class="plannen">{plannen}</div>
<p class="noot">{t["prijs_noot"]}</p>
</div></section>

<section><div class="wrap">
<div class="kop"><h2>{e(t["beloftes_h2"])}</h2></div>
<div class="beloftes">{beloftes}</div>
</div></section>

<section class="aanmelden" id="aanmelden"><div class="wrap">
<div>
<span class="label">{e(t["form_label"])}</span>
<h2>{e(t["form_h2"])}</h2>
<p>{e(t["form_p"])}</p>
<div class="feat" style="margin:0;display:block"><ul>{punten}</ul></div>
</div>
<form class="wl" id="wachtlijst-form" novalidate>
<fieldset class="veld"><legend>{e(t["f_soort"])}</legend><div class="keuze">
<label><input type="radio" name="soort" value="founder" checked><span><b>{e(t["f_founder"])}</b><br><span class="klein">{e(t["f_founder_uitleg"])}</span></span></label>
<label><input type="radio" name="soort" value="wachtlijst"><span><b>{e(t["f_wacht"])}</b><br><span class="klein">{e(t["f_wacht_uitleg"])}</span></span></label>
</div></fieldset>
<div class="veld"><label for="f-voornaam">{e(t["f_voornaam"])}</label><input type="text" id="f-voornaam" name="voornaam" maxlength="80" autocomplete="given-name"></div>
<div class="veld"><label for="f-email">{e(t["f_email"])}</label><input type="email" id="f-email" name="email" required maxlength="254" autocomplete="email"></div>
<div class="veld"><label for="f-plan">{e(t["f_plan"])}</label><select id="f-plan" name="verhuisplan">{opties(t["f_plan_opties"])}</select></div>
<div class="veld"><label for="f-regio">{e(t["f_regio"])}</label><select id="f-regio" name="regio">{opties(t["f_regio_opties"])}</select></div>
<div class="veld"><label for="f-kinderen">{e(t["f_kinderen"])}</label><select id="f-kinderen" name="kinderen">{opties(t["f_kinderen_opties"])}</select></div>
<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="veld vink"><input type="checkbox" id="f-ok" name="toestemming" value="ja" required><label for="f-ok" style="font-weight:400;margin:0">{e(t["f_ok"])}</label></div>
<button class="btn" type="submit" style="width:100%">{e(t["f_knop"])}</button>
<div class="melding" id="wachtlijst-melding" role="status" aria-live="polite"></div>
<p class="klein" style="margin-top:12px">{e(t["f_privacy"])}</p>
</form>
</div></section>
</main>

<footer><div class="wrap">
<div><b style="color:#fff">Nestmundo</b> · nestmundo.com · {voettalen}</div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>

<script type="application/json" id="wachtlijst-teksten">{teksten}</script>
<script src="{p}assets/config.js"></script>
<script src="{p}assets/wachtlijst.js"></script>
</body>
</html>
"""


for lang in ("nl", "en", "es"):
    uit = ROOT / TAALPAD[lang] / "index.html"
    uit.parent.mkdir(parents=True, exist_ok=True)
    uit.write_text(pagina(lang), encoding="utf-8")
    print("geschreven:", uit.relative_to(ROOT))
