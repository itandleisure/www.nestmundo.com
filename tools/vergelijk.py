# Vergelijkingspagina's: Nestmundo eerlijk naast andere apps.
# Alleen namen van andere apps, geen logo's of huisstijl.
# Wordt aangeroepen vanuit bouw.py met diens globals (e, T, LOGO, ...).

KOLOMMEN = ["nm", "duo", "squla", "anton", "khan", "fl"]
NAMEN = {"nm": "Nestmundo", "duo": "Duolingo", "squla": "Squla", "anton": "ANTON",
         "khan": "Khan Academy Kids", "fl": "Google Family Link"}

# Map per taal; vs-pagina's staan eronder (bv. vergelijken/duolingo/)
MAP = {"nl": "vergelijken/", "en": "en/compare/", "es": "es/comparar/", "de": "de/vergleich/"}
VS = ["duo", "squla", "anton"]
VS_SLUG = {"duo": "duolingo", "squla": "squla", "anton": "anton"}


def C(code, nl="", en="", es=""):
    """code: j (ja), d (deels), n (nee), - (niet van toepassing), t (alleen tekst)"""
    return (code, {"nl": nl, "en": en, "es": es})


# Elke rij: (label per taal, cellen per kolom). Rijen met thuis=True staan ook op de homepage.
RIJEN = [
    ("groep", dict(nl="Voor wie en wat kost het", en="Who it is for and what it costs", es="Para quién es y cuánto cuesta")),
    (dict(nl="Gemaakt voor", en="Made for", es="Pensada para"), {
        "nm": C("t", "Gezinnen die emigreren, met jonge kinderen", "Families moving abroad with young children", "Familias que emigran con niños pequeños"),
        "duo": C("t", "Tieners en volwassenen: talen, rekenen, muziek en schaken", "Teens and adults: languages, maths, music and chess", "Adolescentes y adultos: idiomas, matemáticas, música y ajedrez"),
        "squla": C("t", "Basisschoolkinderen in Nederland", "Primary school children in the Netherlands", "Niños de primaria en los Países Bajos"),
        "anton": C("t", "Schoolkinderen, vooral in Duitsland, Oostenrijk en Zwitserland", "School children, mainly in Germany, Austria and Switzerland", "Escolares, sobre todo en Alemania, Austria y Suiza"),
        "khan": C("t", "Kinderen van 2 tot 8 jaar, Engelstalig", "Children aged 2 to 8, in English", "Niños de 2 a 8 años, en inglés"),
        "fl": C("t", "Ouders die schermtijd en apps beheren", "Parents managing screen time and apps", "Padres que gestionan tiempo de pantalla y apps"),
    }, False),
    (dict(nl="Betaal je per gezin of per kind?", en="Do you pay per family or per child?", es="¿Pagas por familia o por niño?"), {
        "nm": C("t", "Per gezin: 2 ouders en 3 kinderen", "Per family: 2 parents and 3 children", "Por familia: 2 padres y 3 niños"),
        "duo": C("t", "Per persoon, of Family tot 6 accounts", "Per person, or Family for up to 6 accounts", "Por persona, o Family hasta 6 cuentas"),
        "squla": C("t", "Per kind", "Per child", "Por niño"),
        "anton": C("t", "Gratis; Plus ook als gezinsversie", "Free; Plus also as a family version", "Gratis; Plus también en versión familiar"),
        "khan": C("t", "Gratis", "Free", "Gratis"), "fl": C("t", "Gratis", "Free", "Gratis"),
    }, False),
    (dict(nl="Prijs voor een gezin met 3 kinderen", en="Price for a family with 3 children", es="Precio para una familia con 3 niños"), {
        "nm": C("t", "€79 per jaar of €8 per maand", "€79 a year or €8 a month", "79 € al año o 8 € al mes"),
        "duo": C("t", "Family ca. €123 per jaar", "Family approx. €123 a year", "Family aprox. 123 € al año"),
        "squla": C("t", "Ca. €370 per jaar", "Approx. €370 a year", "Aprox. 370 € al año"),
        "anton": C("t", "Gratis", "Free", "Gratis"),
        "khan": C("t", "€0"), "fl": C("t", "€0"),
    }, True),
    (dict(nl="Wat zit erin?", en="What is included?", es="¿Qué incluye?"), {
        "nm": C("t", "Alles: leren, spelletjes, bellen, voorlezen, uitjeskaart en hulp voor ouders. Extra kind €2 per maand", "Everything: learning, games, calls, read-aloud, outings map and help for parents. Extra child €2 a month", "Todo: aprender, juegos, llamadas, cuentos, mapa de salidas y ayuda para padres. Niño extra 2 € al mes"),
        "duo": C("t", "Family: Super voor iedereen, dus geen reclame en onbeperkt oefenen. Talen, rekenen, muziek en schaken", "Family: Super for everyone, so no ads and unlimited practice. Languages, maths, music and chess", "Family: Super para todos, sin anuncios y práctica ilimitada. Idiomas, matemáticas, música y ajedrez"),
        "squla": C("t", "Alle vakken voor één kind, ca. €11 per maand. Elk extra kind €1 per maand korting", "All subjects for one child, approx. €11 a month. Each extra child €1 a month off", "Todas las asignaturas para un niño, aprox. 11 € al mes. Cada niño extra 1 € al mes de descuento"),
        "anton": C("t", "Alles gratis. Plus voegt offline leren en extra's toe", "Everything free. Plus adds offline learning and extras", "Todo gratis. Plus añade aprender sin conexión y extras"),
        "khan": C("t", "Alles gratis", "Everything free", "Todo gratis"),
        "fl": C("t", "Schermtijd, apps goedkeuren en locatie", "Screen time, app approval and location", "Tiempo de pantalla, aprobar apps y ubicación"),
    }, False),
    (dict(nl="Gratis te gebruiken", en="Free to use", es="Gratis"), {
        "nm": C("n", "14 dagen gratis proberen", "14-day free trial", "14 días de prueba gratis"),
        "duo": C("j", "Basis gratis, met reclame", "Basic version free, with ads", "Versión básica gratis, con anuncios"),
        "squla": C("n", "Gratis proefperiode", "Free trial", "Prueba gratuita"),
        "anton": C("j", "Plus is optioneel", "Plus is optional", "Plus es opcional"),
        "khan": C("j", "Helemaal gratis", "Completely free", "Totalmente gratis"),
        "fl": C("j"),
    }, False),
    (dict(nl="Al jaren op de markt, met veel gebruikers", en="Established for years, with many users", es="Años en el mercado, con muchos usuarios"), {
        "nm": C("n", "Nee, we beginnen net", "No, we are just starting", "No, acabamos de empezar"),
        "duo": C("j"), "squla": C("j"), "anton": C("j"), "khan": C("j"), "fl": C("j"),
    }, False),
    ("groep", dict(nl="Leren voor kinderen", en="Learning for children", es="Aprender para niños")),
    (dict(nl="Een nieuwe taal leren", en="Learning a new language", es="Aprender un idioma nuevo"), {
        "nm": C("j", "Spaans en Nederlands, voor kinderen", "Spanish and Dutch, for children", "Español y neerlandés, para niños"),
        "duo": C("j", "Veel talen, sterke methode", "Many languages, strong method", "Muchos idiomas, método sólido"),
        "squla": C("d", "Engels, geen Spaans", "English, no Spanish", "Inglés, sin español"),
        "anton": C("d", "Vooral Duits, ook als tweede taal", "Mainly German, also as a second language", "Sobre todo alemán, también como segunda lengua"),
        "khan": C("d", "Engels lezen en schrijven", "English reading and writing", "Leer y escribir en inglés"),
        "fl": C("n"),
    }, True),
    (dict(nl="Spaanse schoolstof (cursos)", en="Spanish school level (cursos)", es="Nivel escolar español (cursos)"), {
        "nm": C("d", "Woordjes en rekenen op niveau; meer gepland", "Words and maths at their level; more planned", "Palabras y matemáticas a su nivel; más previsto"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, True),
    (dict(nl="Nederlandse schoolstof bijhouden (groep 1 t/m 8)", en="Keeping up with Dutch school work (years 1 to 8)", es="Seguir el temario escolar neerlandés (grupos 1 a 8)"), {
        "nm": C("d", "Taal, rekenen, aardrijkskunde, topografie, geschiedenis en natuur; spelling en lezen gepland", "Language, maths, geography, topography, history and nature; spelling and reading planned", "Lengua, matemáticas, geografía, topografía, historia y naturaleza; ortografía y lectura previstas"),
        "duo": C("n"),
        "squla": C("j", "Heel uitgebreid, alle vakken", "Very complete, all subjects", "Muy completo, todas las asignaturas"),
        "anton": C("n", "Duits leerplan", "German curriculum", "Temario alemán"),
        "khan": C("n"), "fl": C("n"),
    }, False),
    ("groep", dict(nl="Vakken", en="Subjects", es="Asignaturas")),
    (dict(nl="Rekenen", en="Maths", es="Matemáticas"), {
        "nm": C("j", "Tellen, sommen, klokkijken en geld", "Counting, sums, telling time and money", "Contar, sumas, la hora y el dinero"),
        "duo": C("j", "Eigen rekencursus, ook voor de basisschool", "Own maths course, including primary level", "Curso propio, también de primaria"),
        "squla": C("j", "", "", ""),
        "anton": C("j", "", "", ""),
        "khan": C("j", "", "", ""),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Taal en woordjes", en="Language and vocabulary", es="Lengua y vocabulario"), {
        "nm": C("j", "In de nieuwe én de eigen taal", "In the new and their own language", "En el idioma nuevo y en el propio"),
        "duo": C("j", "Voor tieners en volwassenen", "For teens and adults", "Para adolescentes y adultos"),
        "squla": C("j", "Nederlands", "Dutch", "Neerlandés"),
        "anton": C("d", "Duits leerplan", "German curriculum", "Temario alemán"),
        "khan": C("d", "Engels", "English", "Inglés"),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Spelling", en="Spelling", es="Ortografía"), {
        "nm": C("p", "", "", ""),
        "duo": C("n", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("d", "Duits leerplan", "German curriculum", "Temario alemán"),
        "khan": C("d", "Engels", "English", "Inglés"),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Begrijpend lezen", en="Reading comprehension", es="Comprensión lectora"), {
        "nm": C("p", "", "", ""),
        "duo": C("n", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("d", "Duits leerplan", "German curriculum", "Temario alemán"),
        "khan": C("d", "Engels", "English", "Inglés"),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Engels", en="English", es="Inglés"), {
        "nm": C("n", "Wel Spaans en Nederlands", "Spanish and Dutch instead", "Sí español y neerlandés"),
        "duo": C("j", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("j", "", "", ""),
        "khan": C("j", "De hele app is Engels", "The whole app is in English", "Toda la app es en inglés"),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Andere vreemde talen", en="Other foreign languages", es="Otros idiomas"), {
        "nm": C("j", "Spaans en Nederlands", "Spanish and Dutch", "Español y neerlandés"),
        "duo": C("j", "Heel veel talen", "Very many languages", "Muchísimos idiomas"),
        "squla": C("j", "", "", ""),
        "anton": C("d", "Duits als tweede taal", "German as a second language", "Alemán como segunda lengua"),
        "khan": C("n", "", "", ""),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Aardrijkskunde en topografie", en="Geography and topography", es="Geografía y topografía"), {
        "nm": C("j", "Per groep, met offline kaarten", "Per school year, with offline maps", "Por curso, con mapas sin conexión"),
        "duo": C("n", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("d", "Duits leerplan", "German curriculum", "Temario alemán"),
        "khan": C("n", "", "", ""),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Geschiedenis", en="History", es="Historia"), {
        "nm": C("j", "Per groep, van groep 1-2 tot 7-8", "Per school year, from age 4 to 12", "Por curso, de 4 a 12 años"),
        "duo": C("n", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("d", "Duits leerplan", "German curriculum", "Temario alemán"),
        "khan": C("n", "", "", ""),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Natuur en techniek", en="Nature and technology", es="Naturaleza y tecnología"), {
        "nm": C("j", "Per groep, van groep 1-2 tot 7-8", "Per school year, from age 4 to 12", "Por curso, de 4 a 12 años"),
        "duo": C("n", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("d", "Duits leerplan", "German curriculum", "Temario alemán"),
        "khan": C("d", "Een beetje natuur", "Some nature", "Algo de naturaleza"),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Muziek", en="Music", es="Música"), {
        "nm": C("n", "", "", ""),
        "duo": C("j", "Noten lezen en spelen op het scherm", "Read music and play on screen", "Leer partituras y tocar en pantalla"),
        "squla": C("j", "", "", ""),
        "anton": C("j", "", "", ""),
        "khan": C("n", "", "", ""),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Tekenen", en="Drawing", es="Dibujo"), {
        "nm": C("j", "Stap-voor-stap tekenles", "Step-by-step drawing lessons", "Clases de dibujo paso a paso"),
        "duo": C("n", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("n", "", "", ""),
        "khan": C("d", "Creatieve opdrachten", "Creative activities", "Actividades creativas"),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Verkeer", en="Traffic safety", es="Educación vial"), {
        "nm": C("n", "", "", ""),
        "duo": C("n", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("n", "", "", ""),
        "khan": C("n", "", "", ""),
        "fl": C("n", "", "", ""),
    }, False),
    (dict(nl="Oefentoetsen", en="Practice tests", es="Exámenes de práctica"), {
        "nm": C("n", "", "", ""),
        "duo": C("n", "", "", ""),
        "squla": C("j", "", "", ""),
        "anton": C("d", "Toetsjes per onderwerp", "Short tests per topic", "Pruebas por tema"),
        "khan": C("n", "", "", ""),
        "fl": C("n", "", "", ""),
    }, False),
    ("groep", dict(nl="Hoe je leert", en="How you learn", es="Cómo se aprende")),
    (dict(nl="Uitleg in twee talen, ook voorgelezen", en="Explanations in two languages, also read aloud", es="Explicaciones en dos idiomas, también leídas"), {
        "nm": C("j", "", "", ""),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    (dict(nl="Hoeveelheid lesstof", en="Amount of learning content", es="Cantidad de contenido"), {
        "nm": C("d", "Kleiner, groeit elke maand", "Smaller, growing every month", "Menos, crece cada mes"),
        "duo": C("j", "Zeer veel", "A lot", "Muchísimo"),
        "squla": C("j", "Zeer veel", "A lot", "Muchísimo"),
        "anton": C("j", "Zeer veel", "A lot", "Muchísimo"),
        "khan": C("j", "Veel", "Plenty", "Mucho"),
        "fl": C("-"),
    }, True),
    (dict(nl="Leren levert speeltijd op", en="Learning earns play time", es="Aprender da tiempo de juego"), {
        "nm": C("j", "Vol stickerboek geeft echte speeltijd", "A full sticker book unlocks real play time", "Un álbum lleno da tiempo de juego real"),
        "duo": C("n"),
        "squla": C("d", "Beloningen en spelletjes in de app", "Rewards and games inside the app", "Premios y juegos dentro de la app"),
        "anton": C("d", "Munten voor spelletjes in de app", "Coins for games inside the app", "Monedas para juegos dentro de la app"),
        "khan": C("n"), "fl": C("n"),
    }, True),
    ("groep", dict(nl="Voorlezen en luisterboeken", en="Read-aloud and audiobooks", es="Cuentos y audiolibros")),
    (dict(nl="Prentenboeken met eigen verhalen, voorgelezen", en="Picture books with our own stories, read aloud", es="Libros ilustrados con historias propias, leídos en voz alta"), {
        "nm": C("j", "Nieuwe verhalen, gemaakt door ons", "New stories, made by us", "Historias nuevas, hechas por nosotros"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"),
        "khan": C("j", "Veel voorleesboeken, Engelstalig", "Many read-along books, in English", "Muchos libros narrados, en inglés"),
        "fl": C("n"),
    }, False),
    (dict(nl="Familie leest voor met de eigen stem", en="Family read aloud in their own voice", es="La familia lee en voz alta con su propia voz"), {
        "nm": C("j", "Via een link in WhatsApp", "Through a WhatsApp link", "Con un enlace de WhatsApp"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"),
        "khan": C("n", "Wel voorleesboeken, niet in eigen stem", "Has read-along books, not in a family voice", "Tiene libros narrados, no con voz de la familia"),
        "fl": C("n"),
    }, True),
    (dict(nl="Opnames bewaren als geluidsbestand", en="Keep recordings as an audio file", es="Guardar las grabaciones como archivo de audio"), {
        "nm": C("j", "Om voor altijd te houden", "To keep forever", "Para siempre"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    ("groep", dict(nl="Familie op afstand", en="Family far away", es="La familia a distancia")),
    (dict(nl="Videobellen met familie en vrienden", en="Video calls with family and friends", es="Videollamadas con familia y amigos"), {
        "nm": C("j", "Met een spelletje erbij; 5 uur video per maand", "With a game alongside; 5 hours of video a month", "Con un juego a la vez; 5 horas de vídeo al mes"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, True),
    (dict(nl="Familie en vrienden doen mee zonder account of wachtwoord", en="Family and friends join without an account or password", es="Familia y amigos participan sin cuenta ni contraseña"), {
        "nm": C("j", "Via WhatsApp, e-mail, sms of QR-code", "Via WhatsApp, email, text or QR code", "Por WhatsApp, email, SMS o código QR"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    (dict(nl="Familie ziet wat de kinderen leren", en="Family see what the children learn", es="La familia ve lo que aprenden los niños"), {
        "nm": C("j", "En sturen een duim, hartje of extra speeltijd", "And send a thumbs-up, a heart or extra play time", "Y envían un pulgar, un corazón o tiempo de juego extra"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    ("groep", dict(nl="Spelen en schermtijd", en="Play and screen time", es="Juego y tiempo de pantalla")),
    (dict(nl="Spelletjes om gewoon te spelen", en="Games just for fun", es="Juegos solo para divertirse"), {
        "nm": C("j", "Ruim 60, ook gewoon voor de lol", "Over 60, also just for fun", "Más de 60, también solo por diversión"),
        "duo": C("d", "Alleen schaken, met echte partijen", "Only chess, with real matches", "Solo ajedrez, con partidas reales"),
        "squla": C("d", "Kleine spelletjes als beloning", "Small games as a reward", "Pequeños juegos como premio"),
        "anton": C("d", "Mini-games met verdiende munten", "Mini-games with earned coins", "Minijuegos con monedas ganadas"),
        "khan": C("n", "Leeractiviteiten, geen losse spelletjes", "Learning activities, no separate games", "Actividades de aprendizaje, no juegos aparte"),
        "fl": C("-"),
    }, False),
    (dict(nl="Online tegen vriendjes spelen, ook als die in Nederland wonen", en="Play online against friends, even back home", es="Jugar online contra amigos, también en el país de origen"), {
        "nm": C("j", "Met klassement, alleen vriendjes die beide ouders goedkeuren, geen chat", "With leaderboards, only friends both parents approve, no chat", "Con clasificación, solo amigos aprobados por ambos padres, sin chat"),
        "duo": C("d", "Wekelijkse ranglijst, vooral met onbekenden", "Weekly leagues, mostly with strangers", "Ligas semanales, sobre todo con desconocidos"),
        "squla": C("n"), "anton": C("n"), "khan": C("n"),
        "fl": C("-"),
    }, True),
    (dict(nl="Zonder reclame", en="No ads", es="Sin anuncios"), {
        "nm": C("j"),
        "duo": C("d", "Gratis versie heeft reclame, betaalde niet", "Free version has ads, paid does not", "La versión gratis tiene anuncios, la de pago no"),
        "squla": C("j", "Betaald abonnement", "Paid subscription", "Suscripción de pago"),
        "anton": C("j", "Ook de gratis versie", "Even the free version", "También la versión gratis"),
        "khan": C("j", "Helemaal gratis, zonder reclame", "Completely free, no ads", "Totalmente gratis, sin anuncios"),
        "fl": C("-"),
    }, True),
    (dict(nl="Jij kiest de YouTube-kanalen", en="You choose the YouTube channels", es="Tú eliges los canales de YouTube"), {
        "nm": C("j", "Per kind, zonder zoekbalk", "Per child, no search bar", "Por niño, sin buscador"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"),
        "fl": C("d", "Via het toezicht van YouTube zelf", "Through YouTube's own supervision", "Con la supervisión de YouTube"),
    }, False),
    (dict(nl="Speeltijdklok per kind en per onderdeel", en="Play-time clock per child and per activity", es="Reloj de juego por niño y por actividad"), {
        "nm": C("j", "Jij stelt zelf in hoeveel, per kind en per onderdeel", "You set how much, per child and per section", "Tú decides cuánto, por hijo y por sección"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"),
        "fl": C("j", "Per app op het toestel", "Per app on the device", "Por app en el dispositivo"),
    }, False),
    (dict(nl="Schermtijd en andere apps op het hele toestel", en="Screen time and other apps on the whole device", es="Tiempo de pantalla y otras apps en todo el dispositivo"), {
        "nm": C("d", "Binnen Nestmundo; vastgezet blijft je kind in Nestmundo (Android en iPad)", "Inside Nestmundo; once locked, your child stays in Nestmundo (Android and iPad)", "Dentro de Nestmundo; con la tableta bloqueada, tu hijo se queda en Nestmundo (Android y iPad)"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"),
        "fl": C("j", "Daar is het voor gemaakt", "That is what it is built for", "Está hecha para eso"),
    }, False),
    ("groep", dict(nl="Structuur thuis", en="Routine at home", es="Rutina en casa")),
    (dict(nl="Klusjes, zakgeld en beloningen", en="Chores, pocket money and rewards", es="Tareas, paga y recompensas"), {
        "nm": C("j"), "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    (dict(nl="Klusjes met plaatjes, ook voor wie nog niet leest", en="Picture chores, also for children who can't read yet", es="Tareas con dibujos, también para quien aún no lee"), {
        "nm": C("j", "", "", ""),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    ("groep", dict(nl="Hulp bij het emigreren", en="Help with moving abroad", es="Ayuda para emigrar")),
    (dict(nl="Stappenplan op een tijdlijn", en="Step-by-step plan on a timeline", es="Plan paso a paso en una línea de tiempo"), {
        "nm": C("j", "Van uitschrijven tot inschrijven in je nieuwe land", "From deregistering to registering in your new country", "Desde darte de baja hasta empadronarte en tu nuevo país"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, True),
    (dict(nl="Vertaalzinnen voor huisarts, school en gemeente", en="Phrases for the doctor, school and town hall", es="Frases para el médico, el colegio y el ayuntamiento"), {
        "nm": C("j", "In twee talen, ook voorgelezen", "In two languages, also read aloud", "En dos idiomas, también leídas"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    (dict(nl="Ouders leren zelf ook mee", en="Parents learn too", es="Los padres también aprenden"), {
        "nm": C("j", "Iedereen in het gezin, plus vertaalzinnen", "Everyone in the family, plus ready-made phrases", "Toda la familia, más frases listas"),
        "duo": C("j", "Sterk voor volwassenen, geen vertaalhulp", "Strong for adults, no translation help", "Fuerte para adultos, sin ayuda para traducir"),
        "squla": C("n", "Alleen voor kinderen", "Children only", "Solo para niños"),
        "anton": C("n", "Gemaakt voor schoolkinderen", "Made for school children", "Hecha para escolares"),
        "khan": C("n", "Alleen voor kinderen", "Children only", "Solo para niños"),
        "fl": C("n"),
    }, True),
    (dict(nl="Echte taalcoach voor online les", en="Real language coach for online lessons", es="Profesor de idiomas real para clases online"), {
        "nm": C("j", "Extra, apart te boeken", "Extra, booked separately", "Extra, se reserva aparte"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    (dict(nl="Uitjeskaart: speeltuinen, stranden, restaurants", en="Outings map: playgrounds, beaches, restaurants", es="Mapa de salidas: parques, playas, restaurantes"), {
        "nm": C("j", "Getipt door andere ouders", "Tips from other parents", "Recomendados por otros padres"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, True),
    (dict(nl="Prikbord voor ouders", en="Notice board for parents", es="Tablón para padres"), {
        "nm": C("j", "Per land (Spanje, Nederland, Duitsland, Engeland): hulpvraag, tip, samen iets doen, te geef, te koop of lenen", "Per country (Spain, the Netherlands, Germany, England): ask for help, share a tip, meet up, give away, sell or lend", "Por país (España, Países Bajos, Alemania, Inglaterra): pedir ayuda, dar un consejo, quedar, regalar, vender o prestar"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
    (dict(nl="Gids met aanbevolen bedrijven", en="Guide to recommended businesses", es="Guía de empresas recomendadas"), {
        "nm": C("j", "Gestorías, artsen, makelaars; nooit te koop", "Gestorías, doctors, estate agents; never for sale", "Gestorías, médicos, inmobiliarias; nunca a la venta"),
        "duo": C("n"), "squla": C("n"), "anton": C("n"), "khan": C("n"), "fl": C("n"),
    }, False),
]

TEKST = {
    "nl": dict(
        menu="Vergelijken", label="Eerlijk vergeleken",
        titel="Nestmundo vergeleken met Duolingo, Squla, ANTON en meer",
        h1="Nestmundo naast andere apps, eerlijk vergeleken",
        intro="We zijn trots op Nestmundo, maar andere apps zijn op sommige punten echt beter. Dat zeggen we er gewoon bij. Zo kies je wat bij jullie gezin past, of gebruik je ze samen.",
        legenda=("Ja", "Deels", "Nee", "Niet van toepassing", "Gepland"),
        functie="Functie",
        thuis_h="Hoe verhoudt Nestmundo zich tot andere apps?",
        thuis_p="Een paar punten op een rij. Waar anderen sterker zijn, staat het er ook.",
        thuis_link="Bekijk de hele vergelijking",
        vs_h="Eén op één vergeleken", vs_knop="Lees de vergelijking",
        vs_kaart={"duo": "De bekendste taalapp, naast een gezinsapp voor emigranten.",
                  "squla": "Dé leerapp van de Nederlandse basisschool.",
                  "anton": "De grote gratis leerapp uit Duitsland."},
        noot="Gecontroleerd in december 2026. Prijzen en functies van andere apps kunnen veranderen, kijk voor de actuele stand op hun eigen website. Duolingo, Squla, ANTON, Khan Academy Kids en Google Family Link zijn merken van hun eigenaren. Nestmundo is niet met hen verbonden. Zie je iets dat niet klopt? Laat het ons weten, dan passen we het aan.",
        vs_titel="Nestmundo of {x}? Wat is het verschil",
        vs_h1="Nestmundo of {x}?",
        zij_h="Waar {x} sterker is", wij_h="Waar Nestmundo sterker is",
        kies_zij_h="Kies {x} als…", kies_wij_h="Kies Nestmundo als…",
        samen_h="Of gebruik ze samen", tabel_h="Alles naast elkaar",
        ander_h="Meer vergelijkingen", alles="Alle apps in één tabel",
        cta_h="Benieuwd hoe Nestmundo voor jullie werkt?", cta_p="Probeer het straks 14 dagen gratis, of word een van de eerste 250 founder-gezinnen.",
    ),
    "en": dict(
        menu="Compare", label="An honest comparison",
        titel="Nestmundo compared with Duolingo, Squla, ANTON and more",
        h1="Nestmundo next to other apps, compared honestly",
        intro="We are proud of Nestmundo, but other apps are genuinely better at some things. We simply say so. That way you can pick what suits your family, or use them together.",
        legenda=("Yes", "Partly", "No", "Not applicable", "Planned"),
        functie="Feature",
        thuis_h="How does Nestmundo compare with other apps?",
        thuis_p="A few points side by side. Where others are stronger, we say so.",
        thuis_link="See the full comparison",
        vs_h="One-to-one comparisons", vs_knop="Read the comparison",
        vs_kaart={"duo": "The best-known language app, next to a family app for expats.",
                  "squla": "The leading learning app for Dutch primary schools.",
                  "anton": "The big free learning app from Germany."},
        noot="Checked in December 2026. Prices and features of other apps can change, so check their own websites for the latest. Duolingo, Squla, ANTON, Khan Academy Kids and Google Family Link are trademarks of their owners. Nestmundo is not affiliated with them. Spotted a mistake? Let us know and we will fix it.",
        vs_titel="Nestmundo or {x}? What's the difference",
        vs_h1="Nestmundo or {x}?",
        zij_h="Where {x} is stronger", wij_h="Where Nestmundo is stronger",
        kies_zij_h="Choose {x} if…", kies_wij_h="Choose Nestmundo if…",
        samen_h="Or use them together", tabel_h="Everything side by side",
        ander_h="More comparisons", alles="All apps in one table",
        cta_h="Curious how Nestmundo would work for your family?", cta_p="Try it free for 14 days soon, or become one of the first 250 founder families.",
    ),
    "es": dict(
        menu="Comparar", label="Comparación honesta",
        titel="Nestmundo comparada con Duolingo, Squla, ANTON y más",
        h1="Nestmundo frente a otras apps, con honestidad",
        intro="Estamos orgullosos de Nestmundo, pero otras apps son mejores en algunas cosas. Lo decimos sin más. Así eliges lo que encaja con tu familia, o las usas juntas.",
        legenda=("Sí", "En parte", "No", "No aplica", "Previsto"),
        functie="Función",
        thuis_h="¿Cómo se compara Nestmundo con otras apps?",
        thuis_p="Algunos puntos lado a lado. Donde otras son mejores, también lo decimos.",
        thuis_link="Ver la comparación completa",
        vs_h="Comparaciones una a una", vs_knop="Leer la comparación",
        vs_kaart={"duo": "La app de idiomas más conocida, frente a una app familiar para emigrantes.",
                  "squla": "La app de aprendizaje de la primaria neerlandesa.",
                  "anton": "La gran app de aprendizaje gratuita de Alemania."},
        noot="Comprobado en diciembre de 2026. Los precios y funciones de otras apps pueden cambiar; consulta su propia web. Duolingo, Squla, ANTON, Khan Academy Kids y Google Family Link son marcas de sus propietarios. Nestmundo no tiene relación con ellos. ¿Ves algo incorrecto? Avísanos y lo corregimos.",
        vs_titel="¿Nestmundo o {x}? Las diferencias",
        vs_h1="¿Nestmundo o {x}?",
        zij_h="Donde {x} es mejor", wij_h="Donde Nestmundo es mejor",
        kies_zij_h="Elige {x} si…", kies_wij_h="Elige Nestmundo si…",
        samen_h="O úsalas juntas", tabel_h="Todo lado a lado",
        ander_h="Más comparaciones", alles="Todas las apps en una tabla",
        cta_h="¿Quieres ver cómo funcionaría Nestmundo para tu familia?", cta_p="Pruébala gratis 14 días muy pronto, o sé una de las primeras 250 familias fundadoras.",
    ),
}

VS_TEKST = {
    "duo": {
        "nl": dict(
            lead="Duolingo is de bekendste taalapp ter wereld. Nestmundo is een gezinsapp voor gezinnen die emigreren. Ze lijken op elkaar, maar doen iets anders. Hier eerlijk naast elkaar.",
            zij=["Een bewezen methode, gebruikt door miljoenen mensen.", "Heel veel talen, en ook rekenen, muziek en schaken.", "Sterk voor tieners en volwassenen die zelf een taal willen leren.", "Er is een gratis versie, met reclame."],
            wij=["Gemaakt voor jonge kinderen, ook als ze nog niet lezen.", "Spaans én Nederlands op het niveau van de Spaanse en de Nederlandse school, zodat je kind de eigen taal niet kwijtraakt.", "Leren levert echte speeltijd op, en jij bepaalt wat je kind kijkt en speelt.", "Bellen en voorlezen met familie en vrienden, en hulp bij het emigreren, in één app voor het hele gezin."],
            kies_zij="Jij als ouder zelf Spaans wilt leren, of je tiener er een taal bij wil oefenen.",
            kies_wij="Je jonge kinderen hebt die mee verhuizen, en je één veilige plek wilt voor leren, spelen en contact met familie.",
            samen="Veel ouders leren zelf met Duolingo, terwijl de kinderen Nestmundo gebruiken. Dat werkt prima naast elkaar."),
        "en": dict(
            lead="Duolingo is the best-known language app in the world. Nestmundo is a family app for families moving abroad. They look alike, but do different things. Here they are, side by side.",
            zij=["A proven method used by millions of people.", "Many languages, plus maths, music and chess.", "Great for teens and adults who want to learn a language themselves.", "There is a free version, with ads."],
            wij=["Made for young children, even before they can read.", "Spanish and Dutch at the level of Spanish and Dutch schools, so your child keeps their own language.", "Learning earns real play time, and you decide what your child watches and plays.", "Video calls and read-aloud with family and friends, plus help with moving abroad, in one app for the whole family."],
            kies_zij="You as a parent want to learn Spanish yourself, or your teenager wants to practise another language.",
            kies_wij="You have young children moving with you and want one safe place for learning, playing and staying close to family.",
            samen="Many parents learn with Duolingo themselves while the children use Nestmundo. They work fine side by side."),
        "es": dict(
            lead="Duolingo es la app de idiomas más conocida del mundo. Nestmundo es una app para familias que emigran. Se parecen, pero hacen cosas distintas. Aquí van lado a lado.",
            zij=["Un método probado que usan millones de personas.", "Muchos idiomas, y también matemáticas, música y ajedrez.", "Muy buena para adolescentes y adultos que quieren aprender un idioma.", "Tiene una versión gratis, con anuncios."],
            wij=["Hecha para niños pequeños, incluso antes de saber leer.", "Español y neerlandés al nivel del colegio español y del neerlandés, para que tu hijo no pierda su idioma.", "Aprender da tiempo de juego real, y tú decides qué ve y a qué juega.", "Videollamadas y cuentos con familia y amigos, y ayuda para emigrar, en una sola app para toda la familia."],
            kies_zij="Tú quieres aprender español, o tu hijo adolescente quiere practicar otro idioma.",
            kies_wij="Tienes niños pequeños que se mudan contigo y quieres un solo sitio seguro para aprender, jugar y estar cerca de la familia.",
            samen="Muchos padres aprenden con Duolingo mientras los niños usan Nestmundo. Funcionan bien juntas."),
    },
    "squla": {
        "nl": dict(
            lead="Squla is in Nederland dé leerapp voor de basisschool. Nestmundo is gemaakt voor gezinnen die naar het buitenland verhuizen. Hier eerlijk naast elkaar.",
            zij=["Heel veel oefenstof voor groep 1 tot en met 8.", "Alle vakken van de Nederlandse basisschool.", "Al jaren bekend bij Nederlandse ouders en scholen."],
            wij=["Ook Spaans, op het niveau van de Spaanse school (cursos), met uitleg in twee talen.", "Speeltijd verdienen, filmpjes en spelletjes die jij kiest, en een speeltijdklok per kind.", "Bellen en voorlezen met familie en vrienden, klusjes, en hulp bij het emigreren.", "Eén prijs voor het hele gezin, niet per kind: €79 per jaar."],
            kies_zij="Je in Nederland woont en vooral extra wilt oefenen met de Nederlandse schoolstof.",
            kies_wij="Je gaat emigreren of al in het buitenland woont, en je kind de nieuwe taal wil leren zonder de eigen taal te verliezen.",
            samen="Woon je net in het buitenland en wil je de Nederlandse schoolstof heel grondig bijhouden? Dan kan Squla goed naast Nestmundo werken."),
        "en": dict(
            lead="Squla is the leading learning app for Dutch primary schools. Nestmundo is made for families moving abroad. Here they are, side by side.",
            zij=["A huge amount of practice material for years 1 to 8.", "Every subject of the Dutch primary school.", "Well known among Dutch parents and schools for years."],
            wij=["Spanish too, at the level of Spanish schools (cursos), explained in two languages.", "Earn play time, videos and games you choose, and a play-time clock per child.", "Calls and read-aloud with family and friends, chores, and help with moving abroad.", "One price for the whole family, not per child: €79 a year."],
            kies_zij="You live in the Netherlands and mostly want extra practice with Dutch school work.",
            kies_wij="You are moving abroad or already live there, and want your child to learn the new language without losing their own.",
            samen="Just moved abroad and want to keep up very thoroughly with Dutch school work? Then Squla can work well next to Nestmundo."),
        "es": dict(
            lead="Squla es la app de aprendizaje de referencia para la primaria en los Países Bajos. Nestmundo está hecha para familias que se mudan al extranjero. Aquí van lado a lado.",
            zij=["Muchísimos ejercicios para los grupos 1 a 8.", "Todas las asignaturas de la primaria neerlandesa.", "Conocida desde hace años por padres y colegios neerlandeses."],
            wij=["También español, al nivel del colegio español (cursos), con explicaciones en dos idiomas.", "Ganar tiempo de juego, vídeos y juegos que eliges tú, y un reloj de juego por niño.", "Llamadas y cuentos con familia y amigos, tareas y ayuda para emigrar.", "Un solo precio para toda la familia, no por niño: 79 € al año."],
            kies_zij="Vives en los Países Bajos y sobre todo quieres practicar el temario escolar neerlandés.",
            kies_wij="Vas a emigrar o ya vives fuera, y quieres que tu hijo aprenda el nuevo idioma sin perder el suyo.",
            samen="¿Acabas de mudarte al extranjero y quieres seguir muy a fondo el temario neerlandés? Entonces Squla puede ir bien junto a Nestmundo."),
    },
    "anton": {
        "nl": dict(
            lead="ANTON is een grote, gratis leerapp uit Duitsland. Nestmundo is een gezinsapp voor gezinnen die emigreren. Hier eerlijk naast elkaar.",
            zij=["Gratis en zonder reclame.", "Heel veel oefeningen, volgens het Duitse leerplan.", "Sterk in Duits als tweede taal, voor kinderen die in Duitsland gaan wonen.", "Veel gebruikt op scholen."],
            wij=["Gemaakt voor gezinnen die emigreren: de nieuwe taal en de eigen taal op schoolniveau, nu met Spaans en Nederlands.", "Leren levert echte speeltijd op, en jij bepaalt welke filmpjes en spelletjes er zijn.", "Familie en vrienden bellen en lezen voor, ook van ver weg.", "Hulp bij het emigreren: prikbord, uitjes en een gids per regio."],
            kies_zij="Je naar Duitsland verhuist, of een gratis app zoekt met veel oefenstof.",
            kies_wij="Je naar het buitenland verhuist en één app wilt voor leren, spelen, familie en je nieuwe leven daar.",
            samen="ANTON is gratis, dus je kunt het gerust naast Nestmundo gebruiken."),
        "en": dict(
            lead="ANTON is a large, free learning app from Germany. Nestmundo is a family app for families moving abroad. Here they are, side by side.",
            zij=["Free and without ads.", "A huge number of exercises, following the German curriculum.", "Strong in German as a second language, for children moving to Germany.", "Widely used in schools."],
            wij=["Made for families moving abroad: the new language and their own language at school level, starting with Spanish and Dutch.", "Learning earns real play time, and you decide which videos and games are there.", "Calls and read-aloud with family and friends, even from far away.", "Help with moving abroad: notice board, outings and a local guide."],
            kies_zij="You are moving to Germany, or want a free app with lots of practice material.",
            kies_wij="You are moving abroad and want one app for learning, playing, family and your new life there.",
            samen="ANTON is free, so you can happily use it next to Nestmundo."),
        "es": dict(
            lead="ANTON es una gran app de aprendizaje gratuita de Alemania. Nestmundo es una app para familias que emigran. Aquí van lado a lado.",
            zij=["Gratis y sin anuncios.", "Muchísimos ejercicios, según el temario alemán.", "Fuerte en alemán como segunda lengua, para niños que se mudan a Alemania.", "Muy usada en colegios."],
            wij=["Hecha para familias que emigran: el nuevo idioma y el propio a nivel escolar, empezando por español y neerlandés.", "Aprender da tiempo de juego real, y tú decides qué vídeos y juegos hay.", "Llamadas y cuentos con familia y amigos, aunque estén lejos.", "Ayuda para emigrar: tablón, salidas y una guía por región."],
            kies_zij="Te mudas a Alemania, o buscas una app gratis con muchos ejercicios.",
            kies_wij="Te mudas al extranjero y quieres una sola app para aprender, jugar, la familia y tu nueva vida allí.",
            samen="ANTON es gratis, así que puedes usarla tranquilamente junto a Nestmundo."),
    },
}

# Duits: de Engelse teksten, vertaald via tools/duits.py
def _duits():
    import duits
    TEKST["de"] = duits.vertaal(TEKST["en"])
    for v in VS_TEKST.values():
        v["de"] = duits.vertaal(v["en"])
    for rij in RIJEN:
        if rij[0] == "groep":
            rij[1]["de"] = duits.vertaal(rij[1]["en"])
            continue
        rij[0]["de"] = duits.vertaal(rij[0]["en"])
        for code, tekst in rij[1].values():
            tekst["de"] = duits.vertaal(tekst["en"])


_duits()

TEKEN = {"j": ("ja", "✓"), "d": ("deels", "◐"), "n": ("nee", "–"), "-": ("nvt", "·"), "p": ("gepland", "◷")}


import pijnpunten
import werkgevers


def bouw(g):
    e, T, TAALPAD, SITE = g["e"], g["T"], g["TAALPAD"], g["SITE"]
    LOGO, LOGO_LICHT, PRIVACY = g["LOGO"], g["LOGO_LICHT"], g["PRIVACY"]

    def cel(c, lang, k):
        code, noot = c
        n = noot[lang]
        if code == "t":
            return f'<td><span class="vnoot sterk">{e(n)}</span></td>'
        cls, teken = TEKEN[code]
        lab = TEKST[lang]["legenda"]["jdn-p".index(code)]
        return (f'<td><span class="vt-{cls}" title="{e(lab)}" aria-label="{e(lab)}">{teken}</span>'
                + (f'<span class="vnoot">{e(n)}</span>' if n else "") + "</td>")

    def tabel(lang, kolommen, alleen_thuis=False):
        v = TEKST[lang]
        kop = "".join(f'<th scope="col"{" class=wij" if k == "nm" else ""}>{e(NAMEN[k])}</th>' for k in kolommen)
        rijen = ""
        for lab, cellen, *rest in RIJEN:
            if lab == "groep":
                if not alleen_thuis:
                    rijen += f'<tr class="groep"><th colspan="{len(kolommen) + 1}" scope="rowgroup">{e(cellen[lang])}</th></tr>'
                continue
            thuis = rest[0]
            if alleen_thuis and not thuis:
                continue
            rijen += (f'<tr><th scope="row">{e(lab[lang])}</th>'
                      + "".join(cel(cellen[k], lang, k).replace("<td>", '<td class="wij">' if k == "nm" else "<td>", 1) for k in kolommen)
                      + "</tr>")
        leg = v["legenda"]
        legenda = (f'<p class="legenda"><span><span class="vt-ja">✓</span> {e(leg[0])}</span>'
                   f'<span><span class="vt-deels">◐</span> {e(leg[1])}</span>'
                   f'<span><span class="vt-nee">–</span> {e(leg[2])}</span>'
                   f'<span><span class="vt-gepland">◷</span> {e(leg[4])}</span></p>')
        breed = " breed" if len(kolommen) > 4 else ""
        return (f'<div class="vtabel{breed} reveal"><table class="vt"><thead><tr><th scope="col">{e(v["functie"])}</th>{kop}</tr></thead>'
                f'<tbody>{rijen}</tbody></table></div>{legenda}')

    def schil(lang, pad, titel, omschrijving, alt, body):
        """pad: pad van deze pagina vanaf de root, bv. 'vergelijken/duolingo/'"""
        t = T[lang]
        p = "../" * pad.count("/")
        home = f'{p}{TAALPAD[lang] or "./"}'
        talen = "".join(
            f'<a href="{p}{alt[l]}" hreflang="{l}" lang="{l}"{" aria-current=page" if l == lang else ""}>{l.upper()}</a>'
            for l in ("nl", "en", "es", "de"))
        alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{alt[l]}">' for l in ("nl", "en", "es", "de"))
        voettalen = " · ".join(f'<a href="{p}{alt[l]}" hreflang="{l}">{n}</a>'
                               for l, n in (("nl", "Nederlands"), ("en", "English"), ("es", "Español"), ("de", "Deutsch")))
        m = t["menu"]
        return p, f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(omschrijving)}">
<link rel="canonical" href="{SITE}{pad}">
{alternates}
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(omschrijving)}">
<meta property="og:image" content="{SITE}assets/foto/cover.webp">
<meta name="theme-color" content="#fffaf5">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.bunny.net/css?family=inter:400,500,600,700,800&display=swap">
<link rel="stylesheet" href="{p}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="vergelijk">
<header class="top"><div class="balk">
<a class="logo" href="{home}">{LOGO_LICHT}</a>
<nav class="menu"><a href="{home}#functies">{e(m[0])}</a>{pijnpunten.menu_link(lang, p)}<a href="{home}#prijzen">{e(m[1])}</a><a href="{p}{MAP[lang]}" aria-current="page">{e(TEKST[lang]["menu"])}</a></nav>
<div class="talen">{talen}</div>
<a class="btn klein-btn" href="{home}#aanmelden">{e(t["cta"])}</a>
</div></header>
<main id="inhoud">
{body}
<section class="sectie kort"><div class="wrap smal"><div class="pblok groen reveal mid-tekst">
<h2>{e(TEKST[lang]["cta_h"])}</h2><p class="zacht">{e(TEKST[lang]["cta_p"])}</p>
<a class="btn groot" href="{home}#aanmelden">{e(t["cta"])}</a>
</div></div></section>
</main>
<footer><div class="wrap">
<div class="voet-rij"><span class="logo">{LOGO}</span><span>www.nestmundo.com · {voettalen} · <a href="{p}{TAALPAD[lang]}privacy/">{e(PRIVACY[lang]["menu"])}</a>{werkgevers.voet_link(lang, p)}</span></div>
<div>{e(t["voet"])}</div>
<div>© 2026 Nestmundo</div>
</div></footer>
<script src="{p}assets/effecten.js"></script>
</body>
</html>
"""

    def vs_kaarten(lang, p, behalve=None):
        v = TEKST[lang]
        return "".join(
            f'<a class="vskaart reveal" href="{p}{MAP[lang]}{VS_SLUG[k]}/"><b>Nestmundo <span>vs</span> {e(NAMEN[k])}</b>'
            f'<span class="zacht">{e(v["vs_kaart"][k])}</span><span class="pijl-link">{e(v["vs_knop"])} →</span></a>'
            for k in VS if k != behalve)

    uit = {}
    for lang in ("nl", "en", "es", "de"):
        v = TEKST[lang]
        # overzichtspagina
        alt = {l: MAP[l] for l in MAP}
        body_p = "../" * MAP[lang].count("/")
        body = f"""<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(v["label"])}</span>
<h1>{e(v["h1"])}</h1>
<p class="lead">{e(v["intro"])}</p>
</div></div></section>
<section class="sectie kort"><div class="wrap">
{tabel(lang, KOLOMMEN)}
<p class="gratis">{e(v["noot"])}</p>
</div></section>
<section class="sectie kort"><div class="wrap">
<div class="kop mid reveal"><h2>{e(v["vs_h"])}</h2></div>
<div class="vskaarten">{vs_kaarten(lang, body_p)}</div>
</div></section>"""
        _, html = schil(lang, MAP[lang], v["titel"], v["intro"], alt, body)
        uit[MAP[lang] + "index.html"] = html

        # één-op-één pagina's
        for k in VS:
            x = NAMEN[k]
            w = VS_TEKST[k][lang]
            pad = f"{MAP[lang]}{VS_SLUG[k]}/"
            alt = {l: f"{MAP[l]}{VS_SLUG[k]}/" for l in MAP}
            bp = "../" * pad.count("/")
            zij = "".join(f"<li>{e(a)}</li>" for a in w["zij"])
            wij = "".join(f"<li>{e(a)}</li>" for a in w["wij"])
            body = f"""<section class="hero klein-hero">
<div class="blobs" aria-hidden="true"><span class="b1"></span><span class="b2"></span></div>
<div class="wrap"><div class="hero-tekst">
<span class="pill">{e(v["label"])}</span>
<h1>{e(v["vs_h1"].format(x=x))}</h1>
<p class="lead">{e(w["lead"])}</p>
</div></div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="vs-twee">
<div class="pblok reveal"><h2>{e(v["zij_h"].format(x=x))}</h2><ul class="vinkjes grijs">{zij}</ul></div>
<div class="pblok groen reveal"><h2>{e(v["wij_h"])}</h2><ul class="vinkjes">{wij}</ul></div>
</div>
<div class="vs-twee">
<div class="pblok reveal"><h3>{e(v["kies_zij_h"].format(x=x))}</h3><p class="zacht" style="margin:0">{e(w["kies_zij"])}</p></div>
<div class="pblok reveal"><h3>{e(v["kies_wij_h"])}</h3><p class="zacht" style="margin:0">{e(w["kies_wij"])}</p></div>
</div>
<div class="pblok reveal"><h3>{e(v["samen_h"])}</h3><p class="zacht" style="margin:0">{e(w["samen"])}</p></div>
</div></section>
<section class="sectie kort"><div class="wrap smal">
<div class="kop mid reveal"><h2>{e(v["tabel_h"])}</h2></div>
{tabel(lang, ["nm", k])}
<p class="gratis">{e(v["noot"])}</p>
</div></section>
<section class="sectie kort"><div class="wrap">
<div class="kop mid reveal"><h2>{e(v["ander_h"])}</h2></div>
<div class="vskaarten">{vs_kaarten(lang, bp, behalve=k)}<a class="vskaart reveal" href="{bp}{MAP[lang]}"><b>{e(v["alles"])}</b><span class="zacht">{e(", ".join(NAMEN[c] for c in KOLOMMEN[1:]))}</span><span class="pijl-link">{e(v["menu"])} →</span></a></div>
</div></section>"""
            _, html = schil(lang, pad, v["vs_titel"].format(x=x), w["lead"], alt, body)
            uit[pad + "index.html"] = html
    return uit, tabel


def thuis_blok(g, lang, p, tabel):
    e = g["e"]
    v = TEKST[lang]
    kaartjes = "".join(
        f'<a href="{p}{MAP[lang]}{VS_SLUG[k]}/">Nestmundo vs {e(NAMEN[k])}</a>' for k in VS)
    return f"""<section class="sectie" id="vergelijken"><div class="wrap">
<div class="kop mid reveal"><span class="pill">{e(v["label"])}</span><h2>{e(v["thuis_h"])}</h2><p class="zacht" style="font-size:1.1rem;margin:0">{e(v["thuis_p"])}</p></div>
{tabel(lang, ["nm", "duo", "squla", "anton"], alleen_thuis=True)}
<p class="meer-link reveal"><a href="{p}{MAP[lang]}">{e(v["thuis_link"])} →</a></p>
<p class="vs-links reveal">{kaartjes}</p>
</div></section>"""
