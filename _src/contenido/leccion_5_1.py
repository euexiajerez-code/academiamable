# Lección 5.1 · Errores e invenciones
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Datos comprobados a 29/11/2026: el papa actual es León XIV (elegido en mayo de 2025);
# el Reglamento europeo de IA es el Reglamento (UE) 2024/1689.

LECCION = {
    'id': 'errores-e-invenciones',
    'modulo': 5,
    'num': '5.1',
    'titulo': 'Errores e invenciones',
    'minutos': 25,
    'descripcion': 'Por qué la IA se equivoca y se inventa datos con total seguridad, cómo cazar sus errores y qué comprobar siempre antes de fiarte. Lección 5.1 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Mercedes tiene 49 años y lleva la oficina de la asociación de comerciantes de Fregenal de la Sierra. Un lunes, el presidente le pide que prepare para la asamblea una hoja con «las ayudas que hay este año para los socios». Mercedes va con prisa, así que se lo pregunta a un chat de IA.</p>'
             '<p>La respuesta es una maravilla: tres ayudas con nombre y apellidos, el importe de cada una, el plazo y hasta un teléfono de información. Mercedes está a punto de imprimirla cuando se fija en un detalle: la primera ayuda cita «la Orden de 3 de marzo», y ella no la ha oído en su vida. La busca en la web oficial de la Junta… y no existe. El teléfono tampoco. La IA se lo ha inventado todo, y lo ha escrito con la misma seguridad con la que te da una receta de migas.</p>'
             '<p>¿Quiere decir eso que la IA no sirve? No. Quiere decir que hay que saber cuándo fiarse y cuándo comprobar. Eso es lo que vas a aprender en esta lección.</p>',
             '<p>Mercedes tiene 49 años.</p>'
             '<p>Trabaja en la asociación de comerciantes de Fregenal de la Sierra.</p>'
             '<p>Le pregunta a una IA qué ayudas hay para los socios.</p>'
             '<p>La IA le da nombres, dinero, plazos y un teléfono.</p>'
             '<p>Mercedes lo comprueba. Las ayudas no existen. El teléfono tampoco.</p>'
             '<p>La IA se lo ha inventado.</p>'
             '<p>En esta lección vas a aprender a cazar los errores de la IA.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'elige-la-mejor', 'id': 'errores-e-invenciones-elige', 'titulo': '¿Cuál se lo ha inventado?',
                'intro': '<p>Tres peticiones, dos respuestas cada una. Las dos suenan seguras. Elige la que te sirve de verdad, di cómo de seguro estás y después toca los criterios: te marcamos en amarillo lo que se ha inventado una y lo que hace bien la otra.</p>',
                'intro_f': '<p>Hay dos respuestas de una IA. Una se inventa cosas. Elige la buena. Después te decimos por qué.</p>',
                'rondas': [
                    {'f': True, 'mejor': 'b',
                     'pide': '¿Qué ayudas hay este año en Extremadura para cambiar la caldera de casa, y hasta cuándo se pueden pedir?',
                     'pidef': '¿Qué ayudas hay para cambiar la caldera?',
                     'a': {'t': '<p>¡Buena noticia! Puedes pedir el <mark data-c="1">Plan Renove Calderas Extremadura 2026</mark>, que da <mark data-c="1">hasta 1.200 euros por vivienda</mark>.</p>'
                                '<p>El plazo termina el <mark data-c="1">31 de diciembre</mark> y puedes informarte en el <mark data-c="1">teléfono 924 000 000</mark>.</p>'},
                     'b': {'t': '<p><mark data-c="2">No puedo saber con seguridad qué ayudas hay abiertas hoy</mark>: cambian cada año y <mark data-c="3">lo que yo sé puede estar desfasado</mark>.</p>'
                                '<p>Para no equivocarte: <mark data-c="2">busca «ayudas caldera» en la web oficial de la Junta de Extremadura</mark> o pregunta en tu ayuntamiento. Si me pegas el texto de la convocatoria, te lo explico con palabras sencillas.</p>'},
                     'criterios': [{'c': 1, 't': 'No se inventa nombres, cantidades, plazos ni teléfonos.', 'tf': 'No se inventa datos.'},
                                   {'c': 2, 't': 'Te manda a la fuente oficial para comprobarlo.', 'tf': 'Te dice dónde mirarlo.'},
                                   {'c': 3, 't': 'Avisa de que lo que sabe puede estar desfasado.', 'tf': 'Avisa de que puede estar mal.'}],
                     'x': 'La A suena perfecta, pero el nombre del plan, la cantidad, el plazo y el teléfono son inventados: justo lo que le pasó a Mercedes. La B no te da la respuesta hecha, pero te dice la verdad y te manda a donde está el dato bueno.',
                     'xf': 'La A se inventa la ayuda y el teléfono. La B te dice dónde mirarlo.'},
                    {'mejor': 'b',
                     'pide': 'Recomiéndame tres libros sobre la historia de los templarios en Jerez de los Caballeros, con su autor.',
                     'a': {'t': '<p>Aquí tienes tres libros imprescindibles:</p>'
                                '<ul><li><mark data-c="1"><i>Los caballeros del Temple en la Baja Extremadura</i>, de Manuel Ortega Ruiz (2004)</mark></li>'
                                '<li><mark data-c="1"><i>Jerez templaria: piedra y leyenda</i>, de Carmen Villar Gallardo (2011)</mark></li>'
                                '<li><mark data-c="1"><i>La Torre Sangrienta</i>, de José Luis Mora (1998)</mark></li></ul>'},
                     'b': {'t': '<p><mark data-c="3">No tengo seguridad sobre títulos y autores concretos</mark>, y no quiero inventarte ninguno.</p>'
                                '<p><mark data-c="2">Pregunta en la biblioteca municipal o en la oficina de turismo de Jerez</mark>: suelen tener lo que se ha publicado sobre el pueblo. También puedes buscar en el catálogo de las bibliotecas públicas con las palabras «templarios» y «Jerez de los Caballeros».</p>'},
                     'criterios': [{'c': 1, 't': 'No se inventa títulos, autores ni años.'},
                                   {'c': 2, 't': 'Te dice dónde encontrar libros que existen de verdad.'},
                                   {'c': 3, 't': 'Reconoce lo que no sabe.'}],
                     'x': 'Los tres libros de la A tienen pinta de reales, con autor y año… y están inventados. Con libros, artículos y leyes pasa mucho: la IA escribe un título que «suena» a libro de verdad. La B reconoce que no lo sabe y te manda a quien sí lo sabe.'},
                    {'mejor': 'a',
                     'pide': 'Vendo 3 sacos de 25 kilos de almendra a 0,80 euros el kilo. ¿Cuánto cobro en total?',
                     'a': {'t': '<p><mark data-c="1">3 sacos × 25 kilos = 75 kilos.</mark></p><p><mark data-c="1">75 kilos × 0,80 euros = 60 euros.</mark></p><p><mark data-c="2">Cobras 60 euros en total.</mark> Si hay portes o IVA, súmalos aparte.</p>'},
                     'b': {'t': '<p>¡Buen negocio! <mark data-c="2">Cobras 54 euros en total</mark>, un precio muy razonable para la almendra de este año.</p>'},
                     'criterios': [{'c': 1, 't': 'Enseña la cuenta, para que la puedas comprobar.'},
                                   {'c': 2, 't': 'El resultado es correcto.'}],
                     'x': 'Esta vez la buena es la A: hace la cuenta paso a paso y da 60 euros, que es lo correcto. La B se equivoca (54 euros) y encima opina del precio sin saber nada. Los chats de IA fallan a veces con los números: pídeles que enseñen la cuenta y compruébala con la calculadora.'},
                ]}),
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Ya sabes que un chat de IA no busca la respuesta en un libro: calcula qué palabras encajan mejor detrás de las tuyas. Casi siempre eso da una respuesta buena. Pero cuando no sabe algo, no se queda callada: rellena el hueco con lo que <i>suena</i> bien. A eso se le llama [[alucinación|Cuando una IA se inventa un dato, un nombre o una fuente y lo dice como si fuera verdad.]]: se inventa una ley, un libro, un teléfono o una cifra, y te lo dice con la misma seguridad que lo demás.</p>'
             '<p>Hay otros errores típicos. La IA aprendió con textos hasta una fecha, su [[fecha de corte|Día hasta el que llegan los textos con los que aprendió una IA. Lo que pasó después, no lo sabe, salvo que busque en internet.]], así que lo que ha cambiado desde entonces puede no saberlo, aunque algunas buscan en internet. También se lía con cuentas, con fechas y con cosas de pueblos pequeños, de las que ha visto pocos ejemplos.</p>'
             '<p>La regla de oro es sencilla: <b>cuanto más importa, más compruebas</b>. Si le pides ideas para un menú, da igual que se equivoque. Si le preguntas por una ayuda, un plazo, una medicina, una ley o un precio, compruébalo en la fuente oficial o con una persona que sepa. Y si te da una fuente, ábrela: a veces el enlace no existe o no dice lo que la IA asegura.</p>',
             '<h3>La idea clave</h3>'
             '<p>La IA no busca en un libro. Calcula palabras.</p>'
             '<p>Cuando no sabe algo, a veces se lo inventa.</p>'
             '<p>Lo dice muy segura, aunque sea mentira.</p>'
             '<p>También se equivoca con cuentas y con fechas.</p>'
             '<p>A veces no sabe lo que ha pasado hace poco.</p>'
             '<p>La regla de oro: si es importante, compruébalo.</p>'),
            ('dos',
             '<h3>Puedes fiarte más</h3><ul class="lista-ok"><li>Ideas: un menú, un nombre, un plan para el sábado.</li><li>Ordenar, resumir o pasar a limpio algo que tú le das.</li><li>Mejorar cómo está escrito un mensaje.</li><li>Explicarte con palabras sencillas un texto que tú le pegas.</li></ul>'
             '<h3>Comprueba siempre</h3><ul><li>Fechas, plazos, horarios y precios.</li><li>Leyes, ayudas, trámites y nombres de organismos.</li><li>Salud, medicinas y dinero.</li><li>Libros, artículos, enlaces y citas de personas.</li><li>Cuentas con números: pide que enseñe la cuenta.</li><li>Lo que ha pasado hace poco o en tu pueblo.</li></ul>',
             '<h3>Puedes fiarte más</h3><ul class="lista-ok"><li>Ideas para un menú.</li><li>Mejorar un mensaje.</li><li>Explicar un texto que tú le das.</li></ul>'
             '<h3>Comprueba siempre</h3><ul><li>Fechas, horas y precios.</li><li>Ayudas y trámites.</li><li>Salud y dinero.</li><li>Cuentas con números.</li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'errores-e-invenciones-caza', 'titulo': 'Caza el error: ¿qué falla en esta respuesta?',
                'intro': '<p>Esta es la tarea del módulo 5, primera parte: detectar el error en 5 respuestas de IA (aquí tienes más, por si quieres seguir). Cada tarjeta es algo que una IA ha contestado. Decide qué le pasa: se inventa o dice un dato falso, está desfasada (era verdad, pero ha cambiado), falla en la cuenta… o está bien. El primero lo tienes resuelto.</p>',
                'intro_f': '<p>Cada tarjeta es una respuesta de una IA. ¿Qué le pasa? ¿Dice algo falso? ¿Está pasada de fecha? ¿Falla la cuenta? ¿O está bien?</p>',
                'categorias': [
                    {'id': 'falso', 't': 'Dato falso o inventado', 'd': 'Un dato, un nombre o una fuente que no es verdad', 'p': 'Busca ese dato en una fuente oficial o pregunta a quien sepa.'},
                    {'id': 'desfasada', 't': 'Está desfasada', 'd': 'Era verdad, pero ha cambiado', 'p': 'Pregúntale de cuándo es lo que sabe, y compruébalo en una noticia o una web oficial de hoy.'},
                    {'id': 'cuenta', 't': 'Falla la cuenta', 'd': 'Números, días o razonamiento mal', 'p': 'Pide que enseñe la cuenta paso a paso y repásala con la calculadora.'},
                    {'id': 'bien', 't': 'Está bien', 'd': 'No hay error importante', 'p': 'Aunque esté bien, si es importante, una segunda fuente nunca sobra.'}],
                'items': [
                    {'t': '«Las Meninas las pintó Goya en 1656.»', 'c': 'falso', 'f': True,
                     'x': 'Las Meninas son de Velázquez. La fecha está bien, el pintor no: un error mezclado con un acierto es de lo más traicionero.',
                     'xf': 'Las Meninas son de Velázquez, no de Goya.'},
                    {'t': '«Para pedir cita con tu médico de cabecera, llama al 900 123 456, que atiende las 24 horas.»', 'tf': '«Para pedir cita en el médico, llama al 900 123 456.»', 'c': 'falso', 'f': True,
                     'x': 'Ese teléfono es inventado. Los números de teléfono son de lo que más se inventa una IA. El bueno está en tu tarjeta sanitaria, en tu centro de salud o en la web oficial del servicio de salud.',
                     'xf': 'El teléfono es inventado. Míralo en tu centro de salud.'},
                    {'t': '«Si tu reunión es el lunes día 2, diez días después es el viernes día 12.»', 'tf': '«Del lunes 2, diez días después es el viernes 12.»', 'c': 'cuenta', 'f': True,
                     'x': 'El día 12 sí, pero cae en jueves, no en viernes. Con fechas y días de la semana la IA se lía a menudo: mira el calendario.',
                     'xf': 'El día 12 es jueves, no viernes. Mira el calendario.'},
                    {'t': '«Según el artículo 47 de la Ley de Bares de 2019, los bares no pueden poner música después de las doce.»', 'tf': '«La Ley de Bares dice que no hay música después de las doce.»', 'c': 'falso', 'f': True,
                     'x': 'No existe ninguna «Ley de Bares de 2019». Las leyes con número de artículo son una invención muy típica. Los horarios y la música dependen de normas de la comunidad autónoma y de tu ayuntamiento: pregunta allí.',
                     'xf': 'Esa ley no existe. La IA se la ha inventado.'},
                    {'t': '«El papa actual es Francisco.»', 'c': 'desfasada', 'f': True,
                     'x': 'Era verdad hasta 2025. Francisco murió en abril de 2025 y en mayo eligieron a León XIV. Una IA que aprendió antes no lo sabe, salvo que busque en internet.',
                     'xf': 'Era verdad antes. Ahora el papa es León XIV.'},
                    {'t': '«El IBAN es el código de tu cuenta del banco. En España empieza por ES y tiene 24 caracteres.»', 'tf': '«El IBAN es el número de tu cuenta del banco.»', 'c': 'bien', 'f': True,
                     'x': 'Está bien: ES, dos números de control y veinte cifras más. Explicar qué es algo, en general, lo hace bien. Eso sí: tu IBAN no se lo des a ninguna IA.',
                     'xf': 'Está bien. Pero tu número de cuenta no se lo des.'},
                    {'t': '«Para que el baño quede más limpio, mezcla lejía con amoniaco.»', 'c': 'falso',
                     'x': '¡Nunca! Esa mezcla suelta gases tóxicos. Es un error peligroso: con salud, limpieza y productos químicos, mira siempre la etiqueta o pregunta.'},
                    {'t': '«Febrero de 2028 tiene 28 días.»', 'c': 'cuenta',
                     'x': '2028 es bisiesto (se divide entre 4), así que febrero tiene 29 días.'},
                    {'t': '«Para ir a Portugal desde Badajoz necesitas pasaporte.»', 'c': 'falso',
                     'x': 'Con el DNI en vigor basta para ir a Portugal. Dice algo falso con mucha seguridad. Para viajes, mira la web oficial del Ministerio de Asuntos Exteriores.'},
                    {'t': '«Jerez de los Caballeros está en la provincia de Badajoz, al suroeste de Extremadura.»', 'c': 'bien',
                     'x': 'Correcto. Los datos muy conocidos los suele dar bien; lo pequeño y lo que cambia, peor.'},
                    {'t': '«Todavía no hay ninguna ley europea sobre inteligencia artificial.»', 'c': 'desfasada',
                     'x': 'Desde 2024 existe el Reglamento europeo de Inteligencia Artificial, y se va aplicando por fases. Lo verás en las lecciones siguientes.'},
                ],
                'reto': {'t': 'Ahora tú: escribe un error que te haya dado alguna vez una IA (o el móvil, o el corrector).', 'tf': 'Escribe un error que te haya dado una IA.', 'ph': 'por ejemplo, me dijo que la feria era en septiembre'}}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<ol><li>Abre un chat de IA gratis (ChatGPT, Gemini, Claude o Copilot) y pregúntale algo de tu pueblo que tú sepas seguro. Por ejemplo: <q>¿Cuándo son las fiestas patronales de [tu pueblo] y qué se celebra?</q></li>'
             '<li>Lee la respuesta con lupa. ¿Ha acertado? ¿Se ha inventado algo? Apúntalo.</li>'
             '<li>Ahora escríbele: <q>¿De dónde has sacado eso? Dame la fuente.</q> Si te da un enlace, ábrelo. ¿Existe? ¿Dice lo mismo?</li>'
             '<li>Por último, escribe: <q>Si no sabes algo, dímelo en vez de inventarlo.</q> y repite la primera pregunta. ¿Cambia la respuesta?</li></ol>'
             '<p>Fíjate: preguntarle «¿estás seguro?» no basta, porque puede decirte que sí sin estarlo. Lo que vale es abrir la fuente o preguntar a quien sabe.</p>'
             '<p>Si no quieres usar ninguna IA todavía, haz el juego al revés: pídele a alguien de tu casa que te diga tres cosas de tu pueblo, una de ellas inventada, y adivina cuál es. Así de difícil es cazar una invención bien contada.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Abre un chat de IA.</li>'
             '<li>Pregunta: <q>¿Cuándo son las fiestas de mi pueblo?</q> Pon el nombre de tu pueblo.</li>'
             '<li>Lee la respuesta. ¿Está bien?</li>'
             '<li>Escribe: <q>¿De dónde lo has sacado?</q></li>'
             '<li>Si te da un enlace, ábrelo.</li></ol>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Saber que la IA se equivoca no es para dejar de usarla: es para usarla con cabeza.</p>'
             '<ul><li><b>En el trabajo:</b> como Mercedes, usa la IA para ordenar y redactar, pero los datos (ayudas, plazos, precios, nombres de clientes) los pones tú o los sacas de la fuente oficial. Pídele que deje huecos, como <q>[plazo]</q>, donde no esté segura.</li>'
             '<li><b>En casa:</b> para dudas de salud, de medicinas o de dinero, la IA te ayuda a preparar las preguntas, pero la respuesta te la da tu médico, tu farmacia, tu banco o la oficina que lleva tu trámite.</li>'
             '<li><b>En el pueblo o la asociación:</b> la IA sabe muy poco de las fiestas, las calles o la historia de un pueblo pequeño. Ahí el experto eres tú: repasa cada fecha y cada nombre antes de imprimir el cartel o el programa.</li></ul>',
             '<ul><li><b>En el trabajo:</b> la IA escribe. Tú pones los datos.</li>'
             '<li><b>En casa:</b> la salud y el dinero, con una persona experta.</li>'
             '<li><b>En el pueblo:</b> revisa las fechas y los nombres.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Cuéntale a alguien de tu entorno la historia de Mercedes y pregúntale: <b>¿alguna vez te has creído algo que te dijo el móvil y era mentira?</b> Seguro que tiene una anécdota. Después, enséñale la regla de oro: <b>cuanto más importa, más compruebas</b>.</p>'
             '<p>Si quieres, mándanos por WhatsApp el error más gracioso (o más gordo) que hayáis cazado.</p>',
             '<p>Cuéntale a una persona:</p><ul><li>La IA a veces se inventa cosas.</li><li>Si es importante, hay que comprobarlo.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'errores-e-invenciones-explica', 'titulo': 'Explícaselo a…', 'tema': 'por qué la IA se equivoca y qué comprobar',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Por qué se equivoca, en una frase', 'lf': 'La IA se equivoca porque…', 'ph': 'calcula palabras y, si no sabe algo, lo rellena con lo que suena bien'},
                    {'l': 'Un ejemplo', 'lf': 'Un ejemplo', 'ph': 'a Mercedes le inventó una ayuda con su teléfono y todo'},
                    {'l': 'Qué comprobar siempre', 'lf': 'Hay que comprobar…', 'ph': 'fechas, precios, leyes, salud y dinero, en la fuente oficial'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('¿Qué es una «alucinación» de la IA?',
                 [('Cuando se inventa un dato o una fuente y lo dice como si fuera verdad', True, False),
                  ('Cuando el móvil se calienta de tanto usarlo', False, False),
                  ('Cuando la IA ve fantasmas en las fotos', False, True),
                  ('Cuando la IA se niega a contestar', False, True)],
                 'La IA rellena lo que no sabe con lo que suena bien: una ley, un libro o un teléfono que no existen. Y lo dice con la misma seguridad que lo demás.',
                 'Es cuando la IA se inventa algo y lo dice muy segura.'),
                ('La IA te dice el plazo para pedir una ayuda. ¿Qué haces?',
                 [('Lo compruebo en la web oficial o en la oficina que la gestiona', True, False),
                  ('Le pregunto «¿estás segura?» y, si dice que sí, me fío', False, False),
                  ('Me fío, porque lo ha dicho con mucha seguridad', False, True),
                  ('Se lo pregunto a otra IA y, si coincide, ya está', False, True)],
                 'Que la IA diga «sí, estoy segura» no demuestra nada, y dos IA se pueden equivocar igual. Plazos, ayudas y trámites, en la fuente oficial.',
                 'Lo miro en la web oficial o pregunto en la oficina.'),
                ('¿En cuál de estas tareas importa menos que la IA se equivoque un poco?',
                 [('Darte ideas para el menú de una comida familiar', True, False),
                  ('Decirte cuántas pastillas tomar', False, False),
                  ('Calcular lo que te tienen que pagar', False, True),
                  ('Decirte el horario del último autobús', False, True)],
                 'Si una idea de menú no te gusta, eliges otra y no pasa nada. Con la salud, el dinero o los horarios, un error sí te puede salir caro: compruébalo.',
                 'Las ideas para un menú. Si falla, no pasa nada.'),
            ]),
            ('texto',
             '<p><label for="reflexion-5-1"><b>Tu reflexión en una línea:</b> ¿qué cosa comprobarás a partir de ahora antes de fiarte de una IA?</label></p>'
             '<p><textarea id="reflexion-5-1" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-5-1-f"><b>Escribe una frase:</b> ¿qué vas a comprobar siempre?</label></p>'
             '<p><textarea id="reflexion-5-1-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('corregir-y-repreguntar', 'Corregir y repreguntar'), ('datos-y-privacidad', 'Datos personales y privacidad')],
}
