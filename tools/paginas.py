# -*- coding: utf-8 -*-
"""Contenido de las cinco páginas, en los dos idiomas.

El inglés es el del documento del cliente (Copy v5.2), sin cambios de sentido
y con su ortografía de Estados Unidos. El español no es traducción literal:
está reescrito para que suene natural en México.
"""
from ajustes import FORM_COPIA, FORM_CORREO
from iconos import icono
from piezas import ANCHA, COL, CUARTO, MEDIA, cab, carrusel, duo, foto, img, p, par, rejilla, t

MAPA = """<figure class="mapa">
  <svg viewBox="20 0 800 520" role="img" aria-label="Map of Mexico: Careyes on the Pacific coast, between Puerto Vallarta and Manzanillo">
    <g class="m-tierra">
      <path d="M37 13 L95 14 L96 8 L191 47 L264 47 L308 34 L324 78 L362 96 L400 106 L452 102 L488 154 L539 201 L530 301 L542 337 L574 387 L596 412 L618 416 L657 409 L685 402 L714 382 L717 368 L728 342 L740 328 L773 319 L806 319 L813 331 L807 347 L798 358 L782 375 L775 406 L756 424 L706 441 L708 474 L688 495 L672 511 L637 484 L632 470 L598 471 L558 482 L550 480 L503 468 L480 452 L435 430 L419 421 L364 391 L329 353 L340 346 L339 321 L310 273 L272 238 L243 207 L234 182 L195 142 L169 118 L127 48 L96 36 Z"/>
      <path d="M34 12 L96 8 L100 62 L127 113 L160 158 L184 204 L211 247 L226 279 L220 284 L162 237 L126 178 L88 144 L71 82 L65 70 Z"/>
      <ellipse cx="811" cy="352" rx="3.200" ry="8"/><circle cx="147" cy="400" r="2.600"/><circle cx="153" cy="384" r="1.600"/><circle cx="99" cy="407" r="1.600"/>
    </g>
    <line class="m-ruta" x1="340.600" y1="346.100" x2="345.800" y2="379.500"/>
    <line class="m-ruta" x1="363.600" y1="388.500" x2="345.800" y2="379.500"/>
    <line class="m-guia" x1="340.600" y1="346.100" x2="352" y2="316"/>
    <line class="m-guia" x1="363.600" y1="388.500" x2="368" y2="426"/>
    <circle class="m-punto" cx="340.600" cy="346.100" r="4"/>
    <circle class="m-punto" cx="363.600" cy="388.500" r="4"/>
    <circle class="m-onda" cx="345.800" cy="379.500" r="13"/>
    <circle class="m-onda" cx="345.800" cy="379.500" r="13"/>
    <circle class="m-aro" cx="345.800" cy="379.500" r="13" stroke-width="1.400"/>
    <circle class="m-casa" cx="345.800" cy="379.500" r="6"/>
    <text x="352" y="289">Puerto Vallarta<tspan class="m-sub" x="352" dy="18">2½ – 3 h</tspan></text>
    <text class="m-man" x="376" y="444" text-anchor="end">Manzanillo<tspan class="m-sub" x="376" dy="18">1½ h</tspan></text>
    <text class="m-aqui" x="322" y="388" text-anchor="end">Careyes</text>
  </svg>
</figure>"""


# ═════════════════════════ INICIO ═════════════════════════

def _momento(n, alt, ic, tes, es, ten, en):
    return (f'<div class="txt">{foto(n, alt, CUARTO)}'
            f'<div class="tit">{icono(ic)}<h3>{t(tes, ten)}</h3></div>{p(es, en)}</div>')


def _tarjeta(url, n, alt, tes, es, ten, en):
    return (f'<a class="tarj" href="{url}">{foto(n, alt, MEDIA, zoom=False)}'
            f'<h3>{t(tes, ten)}</h3>{p(es, en)}</a>')


INICIO = "\n\n".join([
    cab("Alegría es para lo que se hizo esta casa", "Alegría means joy, and the house was made for it",
        p("Mañanas sin prisa, comidas largas, tardes en la alberca y noches bajo las estrellas.",
          "Slow mornings, long lunches, afternoons by the pool and evenings under the stars.", "lead")
        + p("Casa Alegría ocupa más de 8,000 metros cuadrados privados en Playa Rosa, en el corazón de Careyes, con selva tropical por tres lados y una vista panorámica del océano Pacífico.",
            "Casa Alegría sits on two private acres in Playa Rosa, at the heart of Careyes, with tropical jungle on three sides and a panoramic view of the Pacific Ocean.")),

    foto(3, "The infinity pool seen from the palapa, with jungle on both sides and the Pacific beyond"),

    "<section>" + cab("Un día en Casa Alegría", "A day at Casa Alegría") + '<div class="dia">' + "\n".join([
        _momento(14, "A round table and four chairs under a pergola, at the edge of the jungle", "amanecer",
                 "Mañana", "Las chachalacas despiertan antes que tú. Café en tu terraza mientras la primera luz sube por la palapa. Unos largos en la alberca y después el desayuno frente a la selva: shakshuka verde, fruta cortada esa mañana, pan todavía tibio.",
                 "Morning", "The chachalacas are up before you are. Coffee on your terrace as the first light climbs over the palapa. A few laps in the pool, then breakfast by the jungle: green shakshuka, fruit cut that morning, bread still warm."),
        _momento(2, "Loungers beside the pool, below the palapa steps", "sol",
                 "Mediodía", "Bajar caminando a Playa Rosa a flotar en el mar, o una hora perezosa en un camastro a la sombra. La comida se alarga, con ceviche, una copa fría de blanco de Baja y ningún lugar al que ir.",
                 "Midday", "A walk down to Playa Rosa to float in the ocean, or a lazy hour on a lounger in the shade. Lunch stretches on, with ceviche, a cold glass of Baja white and nowhere to be."),
        _momento(10, "A suite with its doors open to the terrace and the garden", "hamaca",
                 "Tarde", "Una siesta con las puertas abiertas al jardín, un libro en la terraza, una lancha a las cuevas marinas o una cabalgata larga por la playa de Teopa.",
                 "Afternoon", "A siesta with the doors open to the garden, a book on the terrace, a boat to the sea caves, or a long horseback ride along Teopa beach."),
        _momento(22, "The pool and the palapa against an orange sky at sunset", "luna",
                 "Noche", "El sol se hunde en el Pacífico en un incendio naranja y se encienden las luces de la alberca. Copas en la palapa, cena a la luz de las velas y, si refresca, todos alrededor del fogón mientras el cielo se llena de estrellas.",
                 "Evening", "The sun sinks into the Pacific in a blaze of orange and the pool lights come on. Drinks at the palapa, dinner by candlelight, and on a cool night, gathering around the fire pit as stars fill the sky."),
    ]) + "</div></section>",

    "<section>" + par((1, "The pool curving past loungers toward the palapa and the house"),
                      (8, "The sunken fire pit lounge under a pergola")) + rejilla([
        ("terreno", "Más de 8,000 m² privados", "En Playa Rosa, el corazón de Careyes.",
         "Two private acres", "In Playa Rosa, the heart of Careyes."),
        ("casas", "Dos casas", "Una con vista al mar y otra a la selva, cada una con cocina y sala.",
         "Two houses", "One with an ocean view and one with a jungle view, each with its own kitchen and living room."),
        ("cama", "Cuatro suites", "Cama king, sábanas de lino, aire acondicionado, ventilador y terraza en todas.",
         "Four suites", "A king-size bed, linen sheets, air conditioning, a ceiling fan and a terrace in every one."),
        ("alberca", "Alberca de 40 metros", "Infinita, de agua salada y con luz bajo el agua.",
         "40-meter infinity pool", "Saltwater, with underwater lighting."),
        ("palapa", "Palapa abierta", "Sala y comedor frente al atardecer sobre el Pacífico.",
         "Open-air palapa", "Living and dining rooms, facing the sunset over the Pacific."),
        ("equipo", "Equipo completo", "Mayordomo, ama de llaves y Chalyn, cocinera formada con el chef tapatío Chema Romo.",
         "Full staff", "A butler, a housekeeper and Chalyn, a cook trained under Guadalajara chef Chema Romo."),
        ("playa", "A un paso de la playa", "Playa Rosa queda a cinco minutos caminando o dos en coche.",
         "Close to the beach", "A five-minute walk or two-minute drive to Playa Rosa beach."),
        ("wifi", "Wi-Fi rápido", "Estable y en toda la propiedad.",
         "Fast Wi-Fi", "Reliable throughout the property."),
    ], "ico-4") + "</section>",

    duo(foto(4, "The palapa living room, its thatched roof held up by whole tree trunks", COL),
        "Dos casas, un solo refugio", "Two houses, one retreat",
        p("La Casa del Mar y la Casa de la Selva tienen dos suites, sala y cocina cada una, para que familias y grupos de amigos pasen el día juntos y conserven un lugar tranquilo que es suyo.",
          "The Ocean House and the Jungle House each have two suites, a living room and a kitchen, so families and groups of friends can spend the day together while still having a quiet place of their own.")
        + p("La diseñó el arquitecto de Careyes Álvaro Chavarín Colima, con interiores de Filipe Lencastre y jardines de Diego Quiñones.",
            "Designed by Careyes architect Alvaro Chavarin Colima, with interiors by Filipe Lencastre and landscaping by Diego Quiñones.")
        + f'<a class="btn btn-2" href="la-casa.html">{t("Conocer la casa", "See the house")}</a>'),

    "<section>" + cab("Las suites", "The suites") + '<div class="tarjs">' + "\n".join([
        _tarjeta("las-suites.html#maya", 13, "The Maya Suite, with a window onto its terrace", "Maya", "Casa del Mar, planta alta", "Maya", "Ocean House, upper floor"),
        _tarjeta("las-suites.html#serena", 11, "The Serena Suite, with embroidered pillows and woven palm lamps", "Serena", "Casa del Mar, planta baja", "Serena", "Ocean House, ground floor"),
        _tarjeta("las-suites.html#ceiba", 19, "The Ceiba Suite, with a shutter door open to the trees", "Ceiba", "Casa de la Selva", "Ceiba", "Jungle House"),
        _tarjeta("las-suites.html#magia", 20, "The Magia Suite, opening onto a terrace among the treetops", "Magia", "Casa de la Selva", "Magia", "Jungle House"),
    ]) + "</div></section>",

    duo(foto(5, "The long table under the palapa, looking out to the pool", COL),
        "En la mesa", "At the table",
        p("Chalyn prepara cada comida con ingredientes frescos de la región y hierbas del jardín.",
          "Chalyn prepares every meal with fresh, local ingredients and herbs from the garden.")
        + f'<a class="btn btn-2" href="servicios.html">{t("Mesa y servicio", "Dining and services")}</a>', der=True),

    f'''<section id="sec-tarifas" hidden>
{cab("Tarifas", "Rates")}
<div class="tarifas"><div id="tarifas"></div><p id="tarifas-nota"></p></div>
</section>''',
])

_op = "".join(f"<option>{n}</option>" for n in range(1, 9))
_act = 'data-activo="si"' if FORM_CORREO else 'data-activo="no"'
_ocultos = (f'<input type="hidden" name="_cc" value="{FORM_COPIA}">' if FORM_COPIA else "") + \
           '<input type="hidden" name="_subject" value="Casa Alegría · inquiry">'
FORMULARIO = f'''<section id="reservar" class="reservar">
{cab("Cuéntanos tus fechas", "Tell us your dates", p("Escríbenos y te respondemos con disponibilidad y tarifas.", "Send us a note and we will reply with availability and rates.", "lead"))}
<form id="resv" action="{"https://formsubmit.co/" + FORM_CORREO if FORM_CORREO else "#reservar"}" method="POST" {_act}>
  {_ocultos}
  <label>{t("Nombre", "Name")}<input type="text" name="nombre" autocomplete="name" required></label>
  <label>{t("Correo", "Email")}<input type="email" name="email" autocomplete="email" required></label>
  <label>{t("Llegada", "Arrival")}<input type="date" name="llegada"></label>
  <label>{t("Salida", "Departure")}<input type="date" name="salida"></label>
  <label>{t("Huéspedes", "Guests")}<select name="huespedes">{_op}</select></label>
  <label>{t("Teléfono", "Phone")}<input type="tel" name="telefono" autocomplete="tel"></label>
  <label class="todo">{t("¿Algo que debamos saber?", "Anything we should know?")}<textarea name="mensaje"></textarea></label>
  <div class="todo"><button class="btn btn-1" type="submit">{t("Enviar solicitud", "Send inquiry")}</button></div>
  <p class="aviso" id="aviso" role="status" hidden>{t("El sitio está en revisión y este formulario todavía no envía solicitudes.", "This site is in review and the form is not sending inquiries yet.")}</p>
</form>
</section>'''

# ═════════════════════════ LA CASA ═════════════════════════

LA_CASA = "\n\n".join([
    cab("Dos casas, un solo refugio", "Two houses, one retreat",
        p("En la propiedad hay dos casas independientes, la Casa del Mar y la Casa de la Selva, cada una con dos suites, sala y cocina. Así, familias y grupos de amigos pasan el día juntos, jugando en la alberca y echados en la palapa, y conservan un lugar tranquilo que es suyo.",
          "There are two separate houses on the property, the Ocean House and the Jungle House, each with two suites, a living room and a kitchen, so families and groups of friends can spend the day together playing in the pool and lounging in the expansive open-air palapa while still having a quiet place of their own.", "lead")),

    '<section class="serie">' + cab("La historia de la casa", "The story of the house") + "\n".join([
        duo(foto(1, "The pool and terrace, with the palapa and the white house behind", COL), "", "",
            p("Casa Alegría la diseñó Álvaro Chavarín Colima, arquitecto que lleva décadas en la comunidad de Careyes y que aprendió del propio Gianfranco Brignone. Trabajó de cerca con Mark, dueño de la casa junto con su esposa Maya, y cuyo padre fue un arquitecto reconocido en Estados Unidos.",
              "Casa Alegría was designed by Alvaro Chavarin Colima, an architect who has been part of the Careyes community for decades and learned from Gianfranco Brignone himself. He worked closely with Mark, who owns the house with his wife, Maya, and whose father was a prominent U.S. architect.")
            + p("Buscaban una lectura moderna de la arquitectura audaz y distintiva de Careyes, con la soltura y el acabado de un hotel boutique. La construyó Joseph Chavherz, primo de Álvaro, de modo que la casa fue un asunto de familia desde el primer boceto hasta el último detalle.",
                "Their aim was a modern interpretation of Careyes' bold, distinctive architecture, with the ease and polish of a boutique hotel. Alvaro's cousin, Joseph Chavherz, built it, making the house a family affair from the first sketch to the last detail.")),
        duo(foto(4, "Tree trunks wrapped in strangler vines holding up the palapa roof", COL), "", "",
            p("Mandan los materiales naturales de la región. Los muros exteriores van acabados en chukum, una pasta tradicional mexicana hecha con resina del árbol del mismo nombre, aplicada a mano para que se mantenga suave, fresca y de tono cálido bajo la luz del trópico.",
              "Natural, native materials lead the way. The exterior walls are finished in chukum, a traditional Mexican plaster made with resin from the chukum tree, applied by hand so it stays soft, cool and warm-toned in the tropical light.")
            + p("Las pérgolas de rama natural rayan de sombra las terrazas. Troncos enteros envueltos en matapalo sostienen el techo de palma de la palapa, y sentarse debajo se siente como descansar a la sombra de la selva misma.",
                "Pergolas constructed of natural branches throw striped shade across the terraces. Whole tree trunks wrapped in strangler vines hold up the palapa's thatched roof, and sitting beneath it feels like resting in the shade of the jungle itself."), der=True),
        duo(foto(9, "The garden and the palapa seen from a shaded terrace", COL), "", "",
            p("Los interiores son de Filipe Lencastre, que trabajó con los hoteles Aman y con Cuixmala antes de hacer de la Costalegre su casa: muros blancos, lámparas tejidas de palma, madera tallada y textiles mexicanos de colores fuertes, todo tranquilo y luminoso, con estallidos de color por todas partes.",
              "The interiors are by Filipe Lencastre, who worked with Aman resorts and Cuixmala before making Costalegre his home: white walls, woven palm lamps, carved wood and bold Mexican textiles, calm and bright with bursts of color throughout.")
            + p("Los jardines son de Diego Quiñones, vecino de Careyes de muchos años que aprendió el oficio con Gianfranco. Palmas Bismarck plateadas y cactus enmarcan las vistas, heliconias y ginger rojo encienden las terrazas, y bugambilias, plumerias y bromelias derraman color a lo largo de los caminos. Las hierbas para la cocina de Chalyn crecen a unos pasos de la mesa y, se mire a donde se mire, la selva parece meterse en la casa.",
                "The gardens are by Diego Quiñones, a long-time Careyes resident who learned his craft from Gianfranco. Silver Bismarck palms and cacti frame the views, heliconias and red ginger brighten the terraces, and bougainvillea, plumeria and bromeliads spill color along the paths. Herbs for Chalyn's kitchen grow just steps from the table, and everywhere you look, the jungle seems to reach right into the house.")),
        '<div class="cierre">' + p("Cuando las casas quedaron terminadas, Maya le puso el nombre. Imaginó una casa que diera pura alegría a quien se quedara en ella, y así se convirtió en Casa Alegría.",
            "Once the houses were finished, Maya gave the place its name. She imagined a house that would bring pure joy to everyone who stayed, and so it became Casa Alegría.", "lead") + "</div>",
    ]) + "</section>",

    "<section>" + cab("La Casa del Mar", "The Ocean House") + carrusel([
        (7, "The Ocean House living room, with tall windows opening to the jungle"),
        (6, "The deep white sofa, with the main kitchen a few steps up"),
        (8, "The sunken fire pit lounge, with the long outdoor dining table behind"),
    ], "Sala, cocina principal y fogón", "Living room, main kitchen and fire pit") + '<div class="cols">'
        + p("La sala de la planta baja está hecha para una partida de backgammon, una tocada en familia o una tarde perezosa con una novela: techos altísimos, ventanales que abren a la selva y un sofá blanco y hondo lleno de cojines mexicanos de colores.",
            "The living room on the ground floor is made for a game of backgammon, a jam session with the family, or a lazy afternoon with a novel, with soaring ceilings, tall windows that open to the jungle, and a deep white sofa piled with brightly colored Mexican pillows.")
        + p("Unos escalones arriba, la cocina principal es el dominio de Chalyn, con isla y bancos para quien quiera mirar, probar y platicar. Afuera, una mesa larga bajo una pérgola invita a desayunos y comidas sin prisa, entre la terraza de Serena y un fogón hundido para las raras noches frescas.",
            "A few steps up, the main kitchen is Chalyn's domain, with an island and bar stools for anyone who wants to watch, taste and talk. Outside, a long dining table under a pergola sets the stage for leisurely breakfasts and lunches. It sits between the Serena terrace and a sunken fire pit lounge for gathering on rare cool evenings.")
        + "</div></section>",

    "<section>" + cab("La Casa de la Selva", "The Jungle House") + carrusel([
        (16, "The Jungle House living room, with hand-painted stripes and woven chairs"),
        (15, "The Jungle House kitchen, with a stone island and brightly colored stools"),
        (17, "The living room and kitchen of the Jungle House, open to the terrace"),
    ], "Sala y cocina", "Living room and kitchen") + '<div class="cols">'
        + p("La Casa de la Selva tiene su propia sala y una cocina completamente equipada, así que puede funcionar como una casa aparte. Unas rayas pintadas a mano en los colores de los textiles mexicanos le dan vida a la sala y enmarcan un sofá blanco mullido, sillas tejidas y mesas de cobre martillado sobre un tapete natural.",
            "The Jungle House has its own living room and fully equipped kitchen, so it can run as a home of its own. Hand-painted stripes in the colors of Mexican textiles make the living room feel vibrant while framing a plush white sofa, woven chairs, and hammered copper tables on an inviting natural rug.")
        + p("En la cocina, una isla de piedra con bancos rojos, amarillos, azules y verdes es donde todos acaban, para platicar o para el antojo de la madrugada. Unas puertas anchas se pliegan y abren a una terraza con mesa y cuatro sillas bajo una pérgola, y la sala y la cocina se derraman hacia la selva.",
            "In the kitchen, a stone island with bright red, yellow, blue and green stools is where everyone ends up, for a chat or a late-night snack. Wide doors fold open to a terrace with a table and four chairs under a pergola, so the living room and kitchen spill out into the jungle.")
        + "</div></section>",

    "<section>" + cab("La alberca", "The pool") + foto(23, "The pool glowing turquoise at dusk, winding past the palapa toward the jungle") + '<div class="cols">'
        + p("Una alberca infinita de agua salada, de 40 metros, serpentea por el centro de la propiedad como un lago con su propia orilla, y su borde parece derramarse sobre las copas de los árboles. Puedes nadar despacio con la selva y el mar a la vista, flotar bajo el cielo abierto o estirarte en un camastro con el ruido del agua y el parloteo de la selva de fondo.",
            "A 40-meter saltwater infinity pool winds through the center of the property like a lake with its own shoreline, its edge seeming to spill into the treetops. Swim slow laps with the jungle and ocean in view, float under the open sky, or stretch out on a lounger to the sound of cascading water and the chatter of the jungle.")
        + p("El agua salada es suave con la piel y con los ojos. Al anochecer se encienden las luces sumergidas y el agua brilla turquesa en la última luz. Es el momento en que todos regresan a la palapa para las copas del atardecer y, más tarde, el baile.",
            "The saltwater is soft on skin and eyes. At dusk, the underwater lights come on and the water glows turquoise in the fading light. It's the moment everyone drifts back to the palapa for sunset drinks, and later, dancing.")
        + "</div></section>",

    "<section>" + cab("La palapa", "The palapa") + par(
        (5, "The dining table under the palapa, with the pool beyond"),
        (3, "The view from the palapa over the daybeds and the pool to the Pacific")) + '<div class="cols">'
        + p("Junto a la alberca, una gran palapa de techo de palma alberga la sala y el comedor principales, los dos al aire libre. Bajo su techo alto de palma tejida el aire se mantiene fresco y en sombra incluso a mediodía, y la brisa entra libre por los costados.",
            "Next to the pool, a large thatched-roof palapa holds the main open-air living and dining rooms. Beneath its high roof of woven palm, the air stays shaded and cool even at midday, and the breeze moves freely through the openings in its sides.")
        + p("Los sofás hondos empotrados miran a la alberca y cañón abajo hacia el Pacífico, y en la mesa caben catorce personas sin apreturas. La vida en Casa Alegría pasa por la palapa, del primer café en el camastro al último brindis de la noche.",
            "Deep built-in sofas look out over the pool and down the canyon to the Pacific, and the dining table seats fourteen comfortably. Life at Casa Alegría flows through the palapa, from the first coffee on the daybed to the last toast of the night.")
        + "</div></section>",
])

# ═════════════════════════ LAS SUITES ═════════════════════════

LAS_SUITES = "\n\n".join([
    cab("Maya, Serena, Ceiba y Magia", "Maya, Serena, Ceiba and Magia",
        p("Cada suite tiene cama king con sábanas de lino, aire acondicionado, ventilador de techo, ventanas con postigos y mosquiteros, y secadora de pelo en el baño. En cada baño hay jabón líquido, shampoo, acondicionador y crema para manos, y las toallas de playa sobran.",
          "Every suite has a king bed dressed in linen sheets, air conditioning, a ceiling fan, windows with shutters and screens, and a hair dryer in the bathroom. Body wash, shampoo, conditioner and hand lotion are provided in each bathroom, and beach towels are plentiful.", "lead")),

    '<section class="serie">' + cab("La Casa del Mar", "The Ocean House") + "\n".join([
        duo(carrusel([(13, "The Maya Suite bed, with a window onto the terrace"),
                      (12, "The Maya terrace under its pergola, with the Pacific beyond")],
                     "La suite y su terraza", "The suite and its terrace", COL),
            "Maya", "Maya",
            p("La suite principal lleva el nombre de Maya y ocupa todo el piso alto de la Casa del Mar. Un ventanal enmarca el Pacífico por encima de la copa de los árboles, así que despiertas con la calma del mar y puedes ver el atardecer desde la cama. La vista sigue hasta el baño, donde puedes meterte a la tina mientras el cielo se pone naranja y rosa.",
              "The primary suite is named for Maya and takes up the entire top floor of the Ocean House. A picture window frames the Pacific above the jungle canopy, so you wake to the tranquility of the ocean and can enjoy the sunset from the comfort of your bed. The view carries into the bathroom, where you can soak in the tub as the sky turns orange and pink.")
            + p("Dos lavabos miran a la selva y hay un vestidor amplio. Afuera, un camastro bajo una pérgola y dos sillas son el lugar para el café de la mañana, una copa al caer el sol o la última bebida bajo las estrellas.",
                "Two sinks face the jungle, and a large walk-in closet accommodates your every need. Outside on the terrace, a daybed under a pergola and two chairs are perfect for your morning coffee, drinks as the sun is setting, or a nightcap under the stars."),
            ("Casa del Mar, planta alta", "Ocean House, upper floor"), ident="maya", nivel="h3"),
        duo(carrusel([(11, "The Serena Suite bed, with embroidered pillows and woven palm lamps"),
                      (10, "The Serena terrace, with the suite open to the garden"),
                      (9, "The view from the Serena terrace to the palapa and the pool")],
                     "La suite y su terraza", "The suite and its terrace", COL),
            "Serena", "Serena",
            p("Hace honor a su nombre: está en una esquina tranquila de la Casa del Mar. Abres las puertas corredizas y entra el jardín, con bugambilias, flores olorosas y el mar asomándose entre los árboles. Afuera, una pérgola da sombra a dos sillas y una mesa, un rincón apacible para dejar correr la tarde.",
              "True to its name, this suite sits in a quiet corner of the Ocean House. Slide open the wide doors and the garden comes in: bougainvillea, fragrant flowers and glimpses of the ocean through the trees. Outside, a pergola shades two chairs and a table, a peaceful spot to while away the afternoon.")
            + p("La alberca y la palapa quedan a unos pasos, lo bastante cerca para un chapuzón antes del desayuno o a medianoche. Tiene baño propio con regadera y buen clóset, y está en planta baja, en el centro de todo.",
                "The pool and the palapa's open-air living and dining rooms are a few short steps away, close enough for a swim before breakfast or a late-night dip. The suite has its own bathroom with a shower and ample closet space, and it's right on the ground floor, at the center of it all."),
            ("Casa del Mar, planta baja", "Serene. Ocean House, ground floor"), der=True, ident="serena", nivel="h3"),
    ]) + "</section>",

    '<section class="serie">' + cab("La Casa de la Selva", "The Jungle House") + "\n".join([
        duo(carrusel([(19, "The Ceiba Suite, with two woven seats and a shutter door open to the trees"),
                      (21, "The Ceiba terrace at the jungle's edge"),
                      (14, "The terrace shared with the Jungle House kitchen and living room")],
                     "La suite y sus dos terrazas", "The suite and its two terraces", COL),
            "Ceiba", "Ceiba",
            p("Nombrada por el gran árbol que el México antiguo tuvo por sagrado, Ceiba es el corazón tranquilo y acogedor de la Casa de la Selva. Tiene cama king con dos asientos tejidos a los pies, un escritorio para una hora de lectura o de escritura, y clósets generosos.",
              "Named for the great canopy tree held sacred in ancient Mexico, Ceiba is the calm, inviting heart of the Jungle House. It has a king bed with two woven seats at its foot, a desk for a quiet hour of reading or writing, and generous closets.")
            + p("Una puerta abre a una terraza al filo de la selva, donde la vista es todo verde. La otra abre a la terraza que comparte con la cocina y la sala, perfecta para desayunar juntos.",
                "One door opens to a terrace at the jungle's edge, where the view is all green. The other opens to the terrace shared with the Jungle House kitchen and living room, just right for breakfast together."),
            ("El árbol de la vida. Casa de la Selva", "Tree of Life. Jungle House"), ident="ceiba", nivel="h3"),
        duo(foto(20, "The Magia Suite, its shutters open to a terrace among the treetops", COL),
            "Magia", "Magia",
            p("Abre los postigos altos por la mañana y entenderás de dónde viene el nombre. El cuarto da a una terraza ancha suspendida sobre la selva, con las copas de los árboles rodando cerro abajo y las flores naranjas del tabachincillo encendidas al sol. Los carpinteros picotean, las chachalacas gritan y el piso blanco toma una luz verde y suave.",
              "Fold back the tall shutters in the morning and you'll see where the name comes from. The room opens onto a wide terrace that hangs over the jungle, with treetops rolling down the hillside and the orange blossoms of the tabachincillo glowing in the sun. Woodpeckers tap, chachalacas call, and the white floor takes on a soft green light.")
            + p("Adentro hay cama king, escritorio y espacio de sobra para deshacer maletas. De noche, las lámparas tejidas de palma riegan encajes de sombra por los muros mientras la selva arranca su propia banda sonora del otro lado de los mosquiteros.",
                "Inside are a king bed, a desk and plenty of room to unpack. At night, lamps woven from palm scatter lacy patterns across the walls while the jungle comes alive with its own soundtrack just beyond the screens."),
            ("Casa de la Selva", "Magic. Jungle House"), der=True, ident="magia", nivel="h3"),
        duo(foto(18, "The Jungle House bath, with a double vanity, a rain shower and a round window", COL),
            "El baño de la Casa de la Selva", "The Jungle House bath",
            p("Ceiba y Magia comparten un baño amplio con vestidor abierto, lavabo doble, mucha repisa y una banca acojinada bajo una ventana redonda que mira a través de la casa hacia la selva, un lugar precioso para quedarse un rato.",
              "Ceiba and Magia share a spacious bathroom with an open dressing area, a double vanity, plenty of shelf space, and a sumptuous, cushioned bench beneath a round window that looks through the house to the jungle beyond, a lovely spot to linger.")
            + p("La regadera de lluvia y el inodoro van detrás de una puerta con seguro, así que compartir es fácil. Ideal para familias o amigos cercanos que viajan juntos.",
                "The rain shower and the toilet sit behind a lockable door, so sharing is easy. It's ideal for families or close friends traveling together."), nivel="h3"),
    ]) + "</section>",
])

# ═════════════════════════ MESA Y SERVICIO ═════════════════════════

SERVICIOS = "\n\n".join([
    cab("El equipo de la casa", "Your staff",
        p("Desde que llegas, un equipo cuida la casa y a todos los que están en ella, para que lo único que tengas que hacer sea disfrutar.",
          "From the moment you arrive, a team looks after the house and everyone in it, so all you have to do is enjoy.", "lead")),

    duo(foto(4, "The palapa living room, ready for the day", COL), "", "",
        p("Eric, el mayordomo, pone la mesa bajo la palapa, sirve cada comida y prepara tus bebidas favoritas. Chalyn, la cocinera, mantiene a todos bien comidos de la mañana a la noche. El ama de llaves arregla las suites todos los días, con sábanas de lino limpias y toallas frescas, y se encarga de tu lavandería.",
          "Eric, the butler, sets the table under the palapa, serves every meal and mixes your favorite drinks. Chalyn, the cook, keeps everyone well fed from morning to night. The housekeeper makes up the suites each day, with crisp linen sheets and fresh towels, and takes care of your laundry.")
        + p("Para todo lo demás, de paseos en lancha a picnics en la playa y reservaciones en Playa Rosa, nuestro equipo de concierge hace los arreglos. Cálidos, discretos y orgullosos de la casa, hacen que Casa Alegría se sienta como un hogar.",
            "For everything else, from boat trips to picnics on the beach and reservations at Playa Rosa, our concierge team handles the arrangements. Warm, discreet and proud of the house, they make Casa Alegría feel like home."), der=True),

    '<section class="serie">' + cab("En la mesa", "At the table",
        p("Cada comida la prepara Chalyn, que se formó con el chef tapatío Chema Romo. Juntos crearon el menú de la casa: cocina de costa fresca y sana, hecha con la pesca del día, fruta y verdura de la región y hierbas del jardín, de raíz mexicana y con un toque mediterráneo ligero.",
          "Every meal at Casa Alegría is prepared by Chalyn, who trained under Guadalajara chef Chema Romo. Together they created the house menu: fresh, healthy coastal cooking built on the catch of the day, local fruit and vegetables and herbs from the garden, with Mexican roots and a light Mediterranean touch.", "lead")) + "\n".join([
        duo(foto(6, "The main kitchen of the Ocean House, open to the living room", COL), "Las mañanas", "Mornings",
            p("Empiezan con fruta fresca, jugo y café, y después un omelet de queso y hierbas, shakshuka verde o una torre de hotcakes. Chalyn hace casi todo desde cero, del yogur que sirve con fruta de temporada y granola de la casa al pudín de chía.",
              "Mornings start with fresh fruit, juice and coffee, then a cheese and herb omelet, green shakshuka or a stack of pancakes. Chalyn makes almost everything from scratch, from the yogurt served with seasonal fruit and homemade granola to chia pudding."), nivel="h3"),
        duo(foto(3, "The view from the palapa over the pool to the Pacific", COL), "Comida y cena", "Lunch and dinner",
            p("La comida es larga y sin prisa bajo la palapa: ceviche de la pesca del día, ensalada de pulpo, burrata con jitomate maduro o gazpacho frío de sandía en los días más calientes. En la cena la mesa se alumbra con velas para un robalo con limón y alcaparras, pollo rostizado a las hierbas o chuletas de cordero a la parrilla. Si se lo pides, Chalyn hornea bagels o prepara un pastel para un cumpleaños o una celebración.",
              "Lunch is long and unhurried under the palapa: ceviche of the day's catch, octopus salad, burrata with ripe tomatoes, or chilled watermelon gazpacho on the hottest days. At dinner, the table is lit by candles for branzino with lemon and capers, herb-roasted chicken or grilled lamb chops. Ask, and Chalyn will bake bagels or make a cake for a birthday or special celebration."), der=True, nivel="h3"),
        duo(foto(14, "The outdoor table of the Jungle House, set among the trees", COL), "A tu gusto", "To your taste",
            p("El pescado se compra fresco todos los días, y el pollo y el cordero son orgánicos. Antes de que llegues, el equipo te preguntará por tus comidas favoritas y por cualquier restricción, y Chalyn planea el menú alrededor de eso.",
              "Fish is bought fresh each day, and chicken and lamb are organic. Before you arrive, the team will ask about your favorite foods and any dietary needs, and Chalyn will plan the menu around them.")
            + p("El vino y los destilados se compran a tu gusto, de los mejores vinos de Baja California a los clásicos franceses e italianos. Y como esto es Jalisco, la casa del tequila, nunca anda lejos una buena botella.",
                "Wine and spirits are bought to your taste, from Baja California's best wines to French and Italian classics. And since this is Jalisco, the home of tequila, a good bottle is never far away."), nivel="h3"),
    ]) + "</section>",

    foto(22, "The palapa and the pool at sunset"),

    "<section>" + cab("Qué incluye", "What's included") + rejilla([
        ("equipo", "Incluido", "La propiedad completa y su equipo: Eric, Chalyn y un ama de llaves cuidan la casa, las comidas, las suites y tu lavandería cada día. El concierge te ayuda a planear antes de llegar y durante el viaje.",
         "Included", "The whole property and its staff: Eric, Chalyn and a housekeeper look after the house, the meals, the suites and your laundry each day. Our concierge team helps plan your stay before you arrive and while you're here."),
        ("mesa", "A precio de costo", "El súper, el vino y los destilados.",
         "Billed at cost", "Groceries, wine and spirits."),
        ("cuenta", "Aparte", "Una cuota de servicio del 5% sobre la tarifa por noche, que va directa al equipo. Las actividades, los traslados al aeropuerto y las propinas.",
         "Extra", "A 5% service charge on the nightly rate, which goes directly to the staff. Activities, airport transfers and gratuities."),
    ]) + "</section>",
])

# ═════════════════════════ CAREYES ═════════════════════════

def _via(ic, nombre_es, nombre_en, des, den, es, en):
    return (f'<div class="via">{icono(ic)}<div><b>{t(nombre_es, nombre_en)}</b>'
            f'<p class="dato">{t(des, den)}</p>{p(es, en)}</div></div>')


CAREYES = "\n\n".join([
    cab("Careyes", "Careyes",
        p("Careyes está en el tramo de costa del Pacífico que se conoce como Costalegre. El financiero italiano Gianfranco Brignone lo fundó a finales de los sesenta como un enclave privado, e invitó a familia, amigos y exploradores afines a construir juntos una comunidad.",
          "Careyes is on the stretch of Pacific coast known as the Costalegre. Italian financier Gianfranco Brignone founded it in the late 1960s as a private enclave, encouraging family, friends and like-minded explorers to come build a community together.", "lead")
        + p("Se le conoce por su arquitectura de colores encendidos, sus caletas protegidas y una cultura fuerte de arte y de polo. En temporada, las ballenas jorobadas pasan frente a la costa y las tortugas marinas anidan en las playas. Careyes se ha mantenido chico, tranquilo y aparte, algo raro de encontrar en México.",
            "It's known for brightly colored architecture, protected coves, and a strong arts and polo culture. In season, humpback whales pass offshore and sea turtles nest on the beaches. Careyes has stayed small, quiet and set apart, a rare find in Mexico.")),

    duo(foto(3, "The view from Casa Alegría down the canyon to the Pacific", COL), "La playa", "The beach",
        p("La playa de Playa Rosa queda a cinco minutos caminando o dos en coche. Está en una bahía tranquila y resguardada que usan sobre todo los residentes y huéspedes de Careyes, con agua calmada y tibia para nadar.",
          "Playa Rosa beach is a five-minute walk or two-minute drive away. It sits in a quiet, sheltered bay used mostly by Careyes residents and guests, where the water is calm and warm for swimming.")
        + p("Se pueden rentar camastros, lanchas y tablas de remo, y hay un restaurante y un bar en la arena. También podemos montar eventos privados y picnics junto al agua.",
            "You can rent lounge chairs, boats and paddleboards, and there's a restaurant and bar on the sand. We can also set up private events and picnics by the water.")),

    "<section>" + cab("Experiencias", "Experiences",
        p("Careyes es chico, pero hay mucho que hacer. Nuestro equipo de concierge puede organizar una gran variedad de experiencias.",
          "Careyes is small, but there's plenty to do. Our concierge team can arrange a wide variety of experiences.", "lead")) + rejilla([
        ("ola", "En el agua", "Paseos en lancha por la costa a las cuevas marinas y la Copa del Sol, ballenas de diciembre a marzo, esnórquel, paddle, pesca deportiva y buceo.",
         "On the water", "Boat trips along the coast to the sea caves and the Copa del Sol, whale watching from December to March, snorkeling, paddleboarding, sport fishing and scuba-diving."),
        ("tortuga", "Tortugas marinas", "Liberación de crías al atardecer con la Fundación Careyes, en el santuario de Playa Teopa, de octubre a marzo.",
         "Sea turtles", "Sunset hatchling releases with the Careyes Foundation at Playa Teopa's turtle sanctuary, from October to March."),
        ("caballo", "En tierra", "Cabalgatas por la selva y la playa, caminatas guiadas, bici de montaña y tenis. El golf del Four Seasons Tamarindo está a 40 minutos.",
         "On land", "Horseback rides through the jungle and along the beach, guided hikes, mountain biking and tennis. Golf at the Four Seasons Resort Tamarindo is 40 minutes away."),
        ("polo", "Polo", "Partidos en el Careyes Polo Club de noviembre a abril, con la Copa Agua Alta en Semana Santa.",
         "Polo", "Matches at the Careyes Polo Club from November to April, including the Copa Agua Alta during Easter week."),
        ("bienestar", "Bienestar", "Masajes, yoga y pilates, en la casa misma.",
         "Wellness", "Massages, yoga and Pilates, right at the house."),
        ("mesa", "Salir a comer", "El restaurante de Playa Rosa en la playa, Punto Como en el Pueblo, Lilo Beach Club, Malabar junto al campo de polo, Shio Sushi y La Duna en El Careyes, y Casa de Nada en Teopa. En Playa Rosa te cocinan lo que pesques.",
         "Dining out", "Playa Rosa's restaurant on the beach, Punto Como in the Pueblo, Lilo Beach Club, Malabar by the polo field, Shio Sushi and La Duna in El Careyes, and Casa de Nada on Teopa. Playa Rosa will cook the fish you catch."),
    ]) + "</section>",

    foto(23, "The pool lit up at dusk, with the hills of Careyes behind"),

    "<section>" + cab("Cómo llegar", "Getting here",
        p("Careyes está sobre la carretera 200, entre Manzanillo y Puerto Vallarta.",
          "Careyes is on Highway 200, between Manzanillo and Puerto Vallarta.", "lead"))
        + '<div class="llegar">' + MAPA + '<div class="vias">' + "\n".join([
        _via("avion", "Manzanillo (ZLO)", "Manzanillo (ZLO)", "Cerca de 1½ horas en coche", "About 1½ hours by car",
             "El aeropuerto internacional más cercano.", "The closest international airport."),
        _via("avion", "Puerto Vallarta (PVR)", "Puerto Vallarta (PVR)", "De 2½ a 3 horas en coche", "About 2½ to 3 hours by car",
             "Con más vuelos desde Estados Unidos y Canadá.", "With the most flights from the US and Canada."),
        _via("jet", "Vuelos privados", "Private flights", "Pista de Chamela, a 15 minutos", "Chamela airstrip, 15 minutes away",
             "Chalacatepec queda a unos 40 minutos.", "Chalacatepec is about 40 minutes away."),
    ]) + "</div></div>"
        + '<div class="nota">' + p("Con gusto te reservamos un chofer privado desde cualquiera de los dos aeropuertos. En Careyes escasean los taxis, así que muchos huéspedes también rentan coche.",
            "We're happy to book a private driver from either airport. Taxis are scarce in Careyes, so many guests also rent a car.") + "</div></section>",

    "<section>" + cab("Bueno saber", "Good to know") + rejilla([
        ("personas", "Hasta ocho adultos", "En cuatro suites, todas con cama king. Las camas están empotradas y no se separan en individuales.",
         "Up to eight adults", "In four suites, each with a king bed. The beds are built in and can't be split into twins."),
        ("cama", "Camas extra", "Los sillones de Maya y Serena tienen el ancho de una cama king y ahí duerme un niño o un adulto de complexión menor. Hay cunas si las pides.",
         "Extra beds", "The couches in the Maya and Serena suites are the width of a king bed and can sleep a child or a smaller adult. Cribs are available on request."),
        ("escalera", "Escaleras", "A Maya se sube por 16 escalones y a la Casa de la Selva se baja por 17. Serena, la cocina y sala principales, la alberca y la palapa están en planta baja, con apenas unos escalones entre ellas.",
         "Stairs", "The Maya Suite is up 16 steps and the Jungle House is down 17. The Serena Suite, the main kitchen and living room, the pool and the palapa are all on the ground level, with only a few steps between them."),
        ("alberca", "La alberca", "Tiene cerca de 1.5 metros de profundidad en todo su largo, sin parte baja.",
         "The pool", "About 1.5 meters (5 feet) deep throughout, with no shallow end."),
        ("idiomas", "Idiomas", "El personal de la casa habla español. El concierge habla inglés y está siempre a un mensaje.",
         "Languages", "The house staff speak Spanish. Our concierge team speaks English and is always a message away and ready to help."),
        ("nofumar", "Sin humo", "No se fuma en interiores.",
         "Smoking", "No smoking indoors."),
    ]) + "</section>",
])

# ═════════════════════════ PÁGINAS ═════════════════════════

# ═════════════════════════ GALERÍA ═════════════════════════

TERCIO = "(max-width:640px) 46vw, 420px"


def _galeria(es, en, fotos):
    return "<section>" + cab(es, en) + '<div class="gal">' + "\n".join(foto(n, a, ANCHA if i == 0 else TERCIO) for i, (n, a) in enumerate(fotos)) + "</div></section>"


GALERIA = "\n\n".join([
    _galeria("La alberca y la palapa", "The pool and the palapa", [
        (1, "The pool curving past loungers toward the palapa and the house"),
        (2, "Loungers beside the pool, below the palapa steps"),
        (3, "The view from the palapa over the pool to the Pacific"),
        (4, "The palapa living room, its thatched roof held up by whole tree trunks"),
        (5, "The dining table under the palapa, with the pool beyond"),
        (9, "The garden, the pool and the palapa seen from a shaded terrace"),
    ]),
    _galeria("La Casa del Mar", "The Ocean House", [
        (7, "The Ocean House living room, with tall windows opening to the jungle"),
        (6, "The deep white sofa, with the main kitchen a few steps up"),
        (8, "The sunken fire pit lounge under a pergola"),
        (13, "The Maya Suite, with a window onto its terrace"),
        (12, "The Maya terrace under its pergola, with the Pacific beyond"),
        (11, "The Serena Suite, with embroidered pillows and woven palm lamps"),
        (10, "The Serena terrace, with the doors open to the suite"),
    ]),
    _galeria("La Casa de la Selva", "The Jungle House", [
        (16, "The Jungle House living room, with hand-painted stripes and woven chairs"),
        (15, "The Jungle House kitchen, with a stone island and brightly colored stools"),
        (17, "The living room and kitchen of the Jungle House, open to the terrace"),
        (14, "A round table and four chairs under a pergola, at the edge of the jungle"),
        (19, "The Ceiba Suite, with a shutter door open to the trees"),
        (20, "The Magia Suite, opening onto a terrace among the treetops"),
        (21, "The Magia terrace, over the jungle canopy"),
        (18, "The Jungle House bath, with a double vanity and a round window"),
    ]),
    _galeria("Al atardecer", "At sunset", [
        (22, "The pool and the palapa against an orange sky at sunset"),
        (23, "The pool glowing turquoise at dusk, winding past the palapa"),
        (24, "Sunset over the lit infinity pool, seen from the palapa"),
    ]),
])

PAGINAS = {
    "index.html": ({
        "titulo": "Casa Alegría · Private villa in Careyes, Mexico",
        "desc": "A jungle retreat above the Pacific. Two private acres in Playa Rosa, Careyes: two houses, four suites, a 40-meter saltwater infinity pool and a full staff.",
        "foto": 24, "alt": "Sunset over the lit infinity pool, seen from the palapa at Casa Alegría",
        "h1": ("Un refugio en la selva, sobre el Pacífico", "A jungle retreat above the Pacific"),
    }, INICIO),
    "la-casa.html": ({
        "titulo": "The House · Casa Alegría, Careyes",
        "desc": "Two houses on two private acres in Careyes: the Ocean House and the Jungle House, a 40-meter saltwater pool and an open-air palapa.",
        "foto": 2, "alt": "The palapa, the pool and the terrace at Casa Alegría by day",
        "h1": ("La casa", "The House"),
    }, LA_CASA),
    "las-suites.html": ({
        "titulo": "The Suites · Casa Alegría, Careyes",
        "desc": "Maya, Serena, Ceiba and Magia: four suites with king beds and linen sheets, each opening onto a terrace.",
        "foto": 12, "alt": "The terrace of the Maya Suite, with the Pacific beyond the treetops",
        "h1": ("Las suites", "The Suites"),
    }, LAS_SUITES),
    "servicios.html": ({
        "titulo": "Dining and Services · Casa Alegría, Careyes",
        "desc": "A butler, a housekeeper and a cook trained under Guadalajara chef Chema Romo. Fresh coastal cooking from the catch of the day and herbs from the garden.",
        "foto": 5, "alt": "The dining table under the palapa at Casa Alegría",
        "h1": ("Mesa y servicio", "Dining and Services"),
    }, SERVICIOS),
    "careyes.html": ({
        "titulo": "Beyond the House · Casa Alegría, Careyes",
        "desc": "Careyes, the beach, boat trips, turtle releases and polo, and how to get here from Manzanillo or Puerto Vallarta.",
        "foto": 22, "alt": "Casa Alegría at sunset, the palapa and pool against an orange sky",
        "h1": ("Más allá de la casa", "Beyond the House"),
    }, CAREYES),
    "galeria.html": ({
        "titulo": "Gallery · Casa Alegría, Careyes",
        "desc": "Photographs of Casa Alegría in Careyes: the infinity pool, the palapa, the four suites and the sunset over the Pacific.",
        "foto": 23, "alt": "The pool at Casa Alegría glowing turquoise at dusk",
        "h1": ("Galería", "Gallery"),
    }, GALERIA),
}
