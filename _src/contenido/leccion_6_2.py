# Lección 6.2 · En casa y en trámites
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Servicios públicos citados, comprobados el 29/11/2026:
# - App «Centro de Salud Online» del SES (web https://saludextremadura.ses.es/csonline/), con gestión de citas
#   (juntaex.es, noticia del 10/7/2026 sobre la tarjeta sanitaria virtual; ficha de la app en la App Store).
# - Piloto de cita por WhatsApp en el Área de Salud de Llerena-Zafra (juntaex.es/w/cita-previa-wasap, 2/9/2026).
# - Sede electrónica de la Junta de Extremadura: https://tramites.juntaex.es (juntaex.es/tramites/ayuda).
# - Carpeta Ciudadana del Gobierno: https://carpetaciudadana.gob.es (web y app «Mi Carpeta Ciudadana»).

# Constructor con casos de casa y trámites (cada chip enciende su ingrediente en el evaluador).
PASOS_CASA = [
    {'k': 'rol', 't': '¿Quién eres?', 'tf': '¿Quién eres?', 'chips': [
        {'t': 'Soy una persona mayor que vive sola', 'f': True},
        {'t': 'Soy un hijo que ayuda a su madre con los papeles', 'f': True},
        {'t': 'Somos una familia con dos niños pequeños'},
        {'t': 'Soy una persona que está empezando con el móvil'}]},
    {'k': 'tarea', 't': '¿Qué quieres que haga?', 'tf': '¿Qué quieres?', 'chips': [
        {'t': 'Explícame con palabras sencillas este párrafo de una carta', 'f': True},
        {'t': 'Hazme una lista de los pasos para pedir cita en el centro de salud con el móvil', 'f': True},
        {'t': 'Ayúdame a organizar los recibos de casa'},
        {'t': 'Explícame qué significa cada parte de una factura de la luz'}]},
    {'k': 'contexto', 't': '¿Para qué es?', 'tf': '¿Para qué es?', 'chips': [
        {'t': 'para saber qué tengo que hacer y en qué plazo', 'f': True},
        {'t': 'para que no se me olvide ningún paso', 'f': True},
        {'t': 'para saber cuánto pagamos al mes en total'},
        {'t': 'para entender por qué ha subido este mes'}]},
    {'k': 'formato', 't': '¿Cómo lo quieres?', 'tf': '¿Cómo de largo?', 'chips': [
        {'t': 'En 5 pasos numerados', 'f': True},
        {'t': 'En una lista corta', 'f': True},
        {'t': 'En una tabla con el recibo, el mes y lo que se paga'},
        {'t': 'En menos de 100 palabras'}]},
    {'k': 'tono', 't': '¿Con qué tono?', 'tf': '¿Cómo tiene que sonar?', 'chips': [
        {'t': 'Con palabras sencillas, para personas mayores', 'f': True},
        {'t': 'En lectura fácil, con frases cortas', 'f': True},
        {'t': 'Con un tono tranquilo y paciente'},
        {'t': 'Como si se lo explicaras a alguien que no sabe de papeles'}]},
    {'k': 'limites', 't': '¿Qué no quieres?', 'tf': '¿Qué no quieres?', 'chips': [
        {'t': 'No te inventes direcciones de internet ni teléfonos', 'f': True},
        {'t': 'Si no estás seguro de algo, dímelo', 'f': True},
        {'t': 'No uses ni pidas datos personales: no hacen falta'},
        {'t': 'Solo explícame lo que pone, sin darme consejos legales'}]},
]

LECCION = {
    'id': 'en-casa-y-tramites',
    'modulo': 6,
    'num': '6.2',
    'titulo': 'En casa y en trámites',
    'minutos': 25,
    'descripcion': 'Cómo te ayuda la IA con las cartas de la administración, los recibos y la cita médica sin darle nunca tus datos personales, y qué trámites haces siempre tú. Lección 6.2 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Felisa tiene 78 años y vive sola en Bodonal de la Sierra. Fue costurera toda la vida y todavía arregla los bajos de medio pueblo. Lo que no lleva bien son los papeles. Esta semana le ha llegado una carta del ayuntamiento sobre la rebaja de la tasa de la basura que pidió para pensionistas. Dice: «Se le requiere para que, en el plazo de diez [[días hábiles|Días en los que cuenta un plazo de la administración: no se cuentan los sábados, los domingos ni los festivos.]], subsane su solicitud aportando la documentación indicada. De no hacerlo, se le tendrá por desistida de su petición».</p>'
             '<p>Felisa la ha leído tres veces. «¿Desistida? ¿Me han dicho que no?». Además, tiene que pedir cita con su médica y en el centro de salud siempre comunica. Su hijo Joaquín vive en Sevilla y la ayuda por teléfono cuando puede. Le dice: «Mamá, hazle una foto a la carta y pásasela a la IA». Felisa duda: «¿Y le enseño mi DNI a un programa?».</p>'
             '<p>Felisa tiene razón en dudar. En esta lección vas a ver cómo te ayuda la IA a entender cartas y recibos y a preparar trámites, sin darle tus datos personales y sin olvidar que el trámite lo haces tú.</p>',
             '<p>Felisa tiene 78 años.</p>'
             '<p>Vive sola en Bodonal de la Sierra.</p>'
             '<p>Le ha llegado una carta del ayuntamiento. No la entiende.</p>'
             '<p>También tiene que pedir cita con su médica.</p>'
             '<p>Su hijo le dice: «Pregúntale a la IA».</p>'
             '<p>Felisa no quiere dar su DNI a la IA. Tiene razón.</p>'
             '<p>En esta lección vas a ver cómo te ayuda la IA en casa sin dar tus datos.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'en-casa-y-tramites-datos', 'titulo': '¿Se lo cuento a la IA?',
                'intro': '<p>Antes de pedirle ayuda a la IA con un papel de casa, hazte una pregunta: ¿qué le estoy contando? Coloca cada cosa: se la puedes contar tal cual, solo si antes quitas tus datos, o nunca. Es la lista de lo que no se comparte del módulo 5, aplicada a tu cocina.</p>',
                'intro_f': '<p>¿Qué le puedes contar a la IA? Coloca cada cosa en su grupo.</p>',
                'categorias': [
                    {'id': 'tal', 't': 'Tal cual', 'd': 'No dice nada de ti', 'p': 'Si no dice quién eres ni nada privado, adelante.'},
                    {'id': 'tapa', 't': 'Quitando mis datos', 'd': 'Tapa nombre, DNI, dirección y números', 'p': 'Tapa o borra nombres, DNI, direcciones, números de cuenta y de expediente antes de pegarlo.'},
                    {'id': 'nunca', 't': 'Nunca', 'd': 'Claves, salud, cuentas, documentos', 'p': 'Claves, datos de salud, números de cuentas y documentos de identidad: nunca a un chat de IA.'}],
                'items': [
                    {'t': '¿Qué significa «diez días hábiles»?', 'c': 'tal', 'f': True,
                     'x': 'Es una pregunta general: no dice nada de ti. Pregúntala tal cual.',
                     'xf': 'Tal cual. No dice nada de ti.'},
                    {'t': 'La foto de la carta del ayuntamiento, con tu nombre y tu dirección', 'tf': 'La foto de una carta con tu nombre', 'c': 'tapa', 'f': True,
                     'x': 'Antes de hacer la foto, tapa con un papel el nombre, la dirección, el DNI y el número de expediente. O copia solo el párrafo que no entiendes.',
                     'xf': 'Primero tapa tu nombre y tu dirección.'},
                    {'t': 'El PIN de tu tarjeta o la clave del banco', 'tf': 'La clave del banco', 'c': 'nunca', 'f': True,
                     'x': 'Las claves no se le dan a nadie: ni a la IA, ni a quien te llame diciendo que es del banco.',
                     'xf': 'Nunca. Las claves no se dan.'},
                    {'t': 'Lo que te dijo la médica sobre tu enfermedad', 'tf': 'Tu enfermedad', 'c': 'nunca', 'f': True,
                     'x': 'Los datos de salud son de los más delicados. Las dudas sobre tu salud, a tu médica o a tu farmacéutico. La IA, como mucho, te ayuda a ordenar preguntas generales para la consulta.',
                     'xf': 'Nunca. Tu salud la hablas con tu médica.'},
                    {'t': '¿Cómo se pide cita en la app del centro de salud?', 'tf': '¿Cómo pido cita con el móvil?', 'c': 'tal', 'f': True,
                     'x': 'Pregunta general, sin datos tuyos. Eso sí: la dirección de la app o de la web, compruébala tú en la página oficial.',
                     'xf': 'Tal cual. Pero mira tú la web oficial.'},
                    {'t': 'La factura de la luz entera, con la dirección y el número de cuenta', 'tf': 'La factura de la luz', 'c': 'tapa', 'f': True,
                     'x': 'Para entender una factura no hace falta ni tu dirección ni tu cuenta. Copia solo los conceptos y los importes, o tapa lo demás.',
                     'xf': 'Primero tapa tu dirección y tu cuenta.'},
                    {'t': 'Tu número de la Seguridad Social o de la tarjeta sanitaria', 'c': 'nunca',
                     'x': 'Son números que te identifican. Ningún chat de IA los necesita para ayudarte.'},
                    {'t': 'Un párrafo de la carta, sin nombres ni números', 'c': 'tal',
                     'x': 'Así es como se hace: solo el trozo que no entiendes, sin nada que diga quién eres.'},
                    {'t': 'Tu usuario y contraseña de Cl@ve', 'c': 'nunca',
                     'x': 'Con eso alguien podría hacer trámites en tu nombre. Nunca a nadie.'},
                    {'t': 'Ideas para hacer la compra de la semana con poco dinero', 'c': 'tal',
                     'x': 'Una pregunta de casa sin datos personales: perfecta para la IA.'},
                    {'t': 'La carta del banco con tus movimientos, para que te diga si hay algo raro', 'c': ['nunca', 'tapa'],
                     'x': 'Los movimientos del banco dicen mucho de ti. Si ves algo raro, llama a tu banco o ve a la oficina. Si solo no entiendes una palabra, pregunta la palabra.'},
                    {'t': 'Tu dirección, para que te diga la farmacia de guardia', 'c': 'tapa',
                     'x': 'Basta con decir el pueblo. Y la farmacia de guardia, compruébala en el cartel de la puerta de cualquier farmacia o llamando: la IA se la puede inventar.'}],
                'reto': {'t': 'Ahora tú: escribe un papel de casa con el que te gustaría ayuda.', 'tf': 'Escribe un papel de casa que no entiendes.', 'ph': 'por ejemplo, la carta del recibo del agua'}}),
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Las cartas de la administración, los recibos y los contratos están escritos con palabras que asustan: «requerimiento», «subsanar», «desistida», «periodo de facturación». La IA es muy buena traduciéndolas a palabras de todos los días. A Felisa le diría algo así: «No te han dicho que no. Te piden un papel que falta. Tienes diez días, sin contar sábados, domingos ni festivos. Si no lo llevas, se archiva tu petición».</p>'
             '<p>Pero hay dos reglas que no se saltan. La primera: <b>tus datos, fuera</b>. Para entender una carta no hace falta tu nombre, tu DNI, tu dirección ni tu número de expediente: tápalos antes de hacer la foto o copia solo el párrafo que no entiendes. La segunda: <b>la IA explica, pero no tramita</b>. No presenta papeles por ti, no sabe cómo va tu expediente y se puede equivocar con un plazo o con una dirección de internet. Lo que diga, compruébalo en la carta, en la web oficial o llamando a quien te la mandó.</p>'
             '<p>Para hacer el trámite, usa los canales oficiales. En Extremadura, la [[sede electrónica|Página oficial de una administración en internet donde se hacen trámites con validez, como presentar una solicitud.]] de la Junta está en <b>tramites.juntaex.es</b>. Para la cita médica, el SES tiene la app y la web <b>Centro de Salud Online</b>, además del teléfono de tu centro de salud; y en el área de salud de Llerena-Zafra está probando también la cita por WhatsApp. Y en <b>carpetaciudadana.gob.es</b> (o la app Mi Carpeta Ciudadana) ves tus trámites y citas con el Gobierno, entrando con [[Cl@ve|Sistema del Gobierno para identificarte en internet y hacer trámites. Su contraseña no se le da a nadie.]] o con certificado digital.</p>',
             '<h3>La idea clave</h3>'
             '<p>La IA te explica cartas y recibos con palabras fáciles.</p>'
             '<p>Primero tapa tu nombre, tu DNI y tu dirección.</p>'
             '<p>O copia solo la parte que no entiendes.</p>'
             '<p>La IA explica. Pero el trámite lo haces tú.</p>'
             '<p>Para pedir cita con la médica usa la app Centro de Salud Online. O llama a tu centro de salud.</p>'
             '<p>Si tienes dudas, llama a quien te mandó la carta.</p>'),
            ('dos',
             '<h3>La IA te ayuda a…</h3><ul class="lista-ok"><li>Entender una carta o un recibo con palabras sencillas.</li><li>Saber qué te piden y en qué plazo.</li><li>Hacer la lista de papeles que tienes que llevar.</li><li>Preparar qué vas a decir cuando llames.</li><li>Ordenar los gastos de casa en una tabla.</li></ul>'
             '<h3>Siempre tú</h3><ul><li>Presentar la solicitud o el papel, por la sede oficial o en persona.</li><li>Comprobar el plazo y la dirección web en la carta o en la página oficial.</li><li>Tus claves, tu DNI y tus datos de salud: fuera del chat.</li><li>Las dudas de salud, con tu médica o tu farmacéutico.</li><li>Pagar o firmar.</li></ul>',
             '<h3>La IA te ayuda</h3><ul class="lista-ok"><li>Te explica una carta.</li><li>Te dice qué te piden.</li><li>Te hace una lista de papeles.</li></ul>'
             '<h3>Siempre tú</h3><ul><li>Haces el trámite.</li><li>Guardas tus claves y tu DNI.</li><li>Hablas de tu salud con tu médica.</li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'elige-la-mejor', 'id': 'en-casa-y-tramites-elige', 'titulo': '¿Qué respuesta te ayuda de verdad?',
                'intro': '<p>Felisa (y su hijo Joaquín, por teléfono) le han preguntado a dos IA. Lee las dos respuestas y quédate con la que de verdad le ayuda. Después, toca cada criterio para ver dónde está la diferencia.</p>',
                'intro_f': '<p>Lee las dos respuestas. Elige la que ayuda más a Felisa.</p>',
                'rondas': [
                    {'f': True, 'pide': 'Explícame con palabras sencillas este párrafo: «Se le requiere para que, en el plazo de diez días hábiles, subsane su solicitud aportando la documentación indicada. De no hacerlo, se le tendrá por desistida de su petición».', 'mejor': 'b',
                     'a': {'t': '<p>Le han denegado la ayuda. <mark data-c="1">Tendrá que pagar una multa de 150 euros</mark> si no recurre. <mark data-c="2">Mándeme su DNI y su número de expediente</mark> y le digo cómo recurrir.</p>'},
                     'b': {'t': '<p>No le han dicho que no. Le piden <b>un papel que falta</b>.</p><ul><li>Tiene <b>10 días</b> para llevarlo. <mark data-c="3">No se cuentan sábados, domingos ni festivos.</mark></li><li>Si no lo lleva, su petición se archiva.</li><li><mark data-c="1">Qué papel es lo dice la carta, más abajo. Si no lo ve claro, llame al ayuntamiento.</mark></li></ul><p><mark data-c="2">No necesito sus datos para explicárselo.</mark></p>'},
                     'criterios': [
                         {'c': 1, 't': 'No se inventa nada: ni multas ni lo que no pone la carta.', 'tf': 'No se inventa cosas.'},
                         {'c': 2, 't': 'No pide datos personales, y lo dice.', 'tf': 'No pide tu DNI.'},
                         {'c': 3, 't': 'Explica la palabra difícil con palabras de todos los días.', 'tf': 'Explica fácil.'}],
                     'x': 'La A se inventa una multa que la carta no menciona y, encima, pide el DNI. La B explica lo que pone, en fácil, y manda a comprobar lo que no sabe.',
                     'xf': 'La A se inventa una multa y pide el DNI. La B explica fácil.'},
                    {'f': True, 'pide': '¿Cómo pido cita con mi médica de familia en Extremadura con el móvil?', 'mejor': 'a',
                     'a': {'t': '<p>El Servicio Extremeño de Salud (SES) tiene una app oficial, <b>Centro de Salud Online</b>, para gestionar tus citas. También puedes llamar a tu centro de salud.</p><ol><li>Descarga la app solo desde la tienda oficial de tu móvil.</li><li>Busca la opción de citas.</li><li>Elige médico de familia y el día.</li></ol><p><mark data-c="1">Las opciones pueden cambiar: compruébalo en la web de la Junta o pregunta en tu centro de salud.</mark> <mark data-c="2">Los datos que te pida la app, escríbelos solo en la app, no en este chat.</mark></p>'},
                     'b': {'t': '<p>¡Muy fácil! <mark data-c="1">Entra en www.citamedica-extremadura-rapida.com</mark>, que es la web oficial. <mark data-c="2">Escríbeme aquí tu número de tarjeta sanitaria y tu fecha de nacimiento</mark> y te busco hueco para mañana.</p>'},
                     'criterios': [
                         {'c': 1, 't': 'No se inventa direcciones web y manda a comprobar en la fuente oficial.', 'tf': 'No se inventa la web.'},
                         {'c': 2, 't': 'No pide los datos de tu tarjeta sanitaria.', 'tf': 'No pide tus datos.'},
                         {'c': 3, 't': 'No promete hacer el trámite por ti.', 'tf': 'No dice que pide la cita por ti.'}],
                     'x': 'La B se inventa una web (cuidado: así empiezan muchas estafas), pide tu tarjeta sanitaria y promete pedir la cita, cosa que un chat no puede hacer. La A te manda a la app oficial y te dice que lo compruebes.',
                     'xf': 'La B se inventa una web y pide tus datos. La A te manda a la app oficial.'},
                    {'pide': 'Hazme una tabla con lo que pago al mes en casa: luz unos 60 euros, agua 15, teléfono 30 y la comunidad 25.', 'mejor': 'b',
                     'a': {'t': '<p>Aquí la tienes. <mark data-c="1">Total: 120 euros al mes.</mark> <mark data-c="2">Te recomiendo cambiarte a la compañía X, que es la más barata de España.</mark></p>'},
                     'b': {'t': '<table><tr><th>Recibo</th><th>Al mes</th></tr><tr><td>Luz</td><td>60 €</td></tr><tr><td>Agua</td><td>15 €</td></tr><tr><td>Teléfono</td><td>30 €</td></tr><tr><td>Comunidad</td><td>25 €</td></tr><tr><td><b>Total</b></td><td><mark data-c="1"><b>130 €</b></mark></td></tr></table><p><mark data-c="2">Si quieres comparar compañías, mira los comparadores oficiales y tus contratos: los precios cambian.</mark></p>'},
                     'criterios': [
                         {'c': 1, 't': 'La suma está bien: 60 + 15 + 30 + 25 son 130.'},
                         {'c': 2, 't': 'No te empuja a una compañía: te manda a comparar tú.'}],
                     'x': 'La A suma mal (son 130, no 120) y te recomienda una compañía sin saber nada de tu contrato. Moraleja: las cuentas, compruébalas con la calculadora.'}]}),
            ('lab', {
                'tipo': 'constructor-prompts', 'id': 'en-casa-y-tramites-constructor', 'titulo': 'Monta un prompt para un papel de casa', 'pasos': PASOS_CASA,
                'intro': '<p>Ahora monta el prompt de Felisa, o el tuyo: una carta, un recibo o los pasos de una cita. Elige una opción en cada paso o escribe la tuya. Fíjate en que ninguna opción lleva datos personales: no hacen falta.</p>',
                'intro_f': '<p>Elige una opción en cada paso. El mensaje para la IA se escribe solo. No tiene tus datos.</p>'}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<ol><li>Busca en casa un papel que te cueste entender: una carta, un recibo, las condiciones de un contrato del móvil.</li>'
             '<li>Elige solo el párrafo o la parte que no entiendes. Si vas a hacer una foto, tapa antes con un papel tu nombre, tu dirección, tu DNI y cualquier número de cuenta, de cliente o de expediente.</li>'
             '<li>Abre un chat de IA gratis y pega el prompt que has montado, con ese trozo debajo.</li>'
             '<li>Lee la respuesta y comprueba dos cosas en el papel original: el plazo y lo que te piden. Si la IA te da una dirección de internet o un teléfono, búscalos tú en la web oficial antes de usarlos.</li>'
             '<li>Apunta en una nota lo que tienes que hacer, cuándo y dónde. Esa nota es lo que te llevas al trámite.</li></ol>'
             '<p>Si no tienes ningún papel a mano, practica con este párrafo inventado: <q>Se le comunica que el recibo del segundo trimestre ha sido devuelto por su entidad bancaria. Podrá abonarlo en periodo voluntario hasta la fecha indicada.</q></p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Busca una carta o un recibo que no entiendes.</li>'
             '<li>Tapa tu nombre, tu DNI y tu dirección.</li>'
             '<li>Copia en la IA solo la parte que no entiendes.</li>'
             '<li>Lee la respuesta.</li>'
             '<li>Mira en la carta el plazo.</li>'
             '<li>Apunta qué tienes que hacer.</li></ol>'
             '<p>Hazlo con alguien de tu familia si quieres.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>En casa se juntan casi todas las lecciones del curso:</p>'
             '<ul><li><b>La IA que ya usas (lección 1.3):</b> el dictado del móvil, el traductor o la cámara que lee texto ya te ayudan con los papeles. Puedes dictarle a la IA en vez de escribir.</li>'
             '<li><b>Datos personales y privacidad (módulo 5):</b> tu lista de lo que no se comparte nunca se pone a prueba aquí, con cartas y recibos de verdad.</li>'
             '<li><b>Errores e invenciones (módulo 5):</b> plazos, direcciones web y teléfonos son justo lo que más se inventa la IA. Compruébalos siempre en la fuente oficial.</li></ul>'
             '<p>Y lo mismo vale <b>en el trabajo</b> (lección 6.1), con las cartas de Hacienda o de la Seguridad Social de tu negocio, y <b>en la asociación</b> (lección 6.3), con las subvenciones y los papeles del ayuntamiento.</p>',
             '<ul><li><b>Tu móvil</b> ya te ayuda: puedes dictar en vez de escribir.</li>'
             '<li><b>Tus datos</b> no se dan nunca.</li>'
             '<li><b>Comprueba</b> los plazos y las webs en la carta o en la web oficial.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Piensa en alguien de tu familia o de tu calle que se agobie con los papeles, como Felisa. Enséñale el truco: tapar los datos, copiar solo lo que no se entiende y pedirle a la IA que lo explique con palabras sencillas. Y recuérdale que el trámite se hace en la web oficial o en la ventanilla, no en el chat.</p>'
             '<p>Si quieres, mándanos por WhatsApp qué papel habéis entendido mejor con la IA.</p>',
             '<p>Cuéntale a una persona mayor:</p><ul><li>La IA explica cartas con palabras fáciles.</li><li>Primero tapa tus datos.</li><li>El trámite lo haces tú.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'en-casa-y-tramites-explica', 'titulo': 'Explícaselo a…', 'tema': 'cómo usar la IA con los papeles de casa',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Para qué sirve, en una frase', 'lf': 'La IA te ayuda a…', 'ph': 'entender una carta difícil con palabras de todos los días'},
                    {'l': 'Lo primero que haces', 'lf': 'Antes, tapa…', 'ph': 'tapar tu nombre, tu DNI y tu dirección antes de hacer la foto'},
                    {'l': 'Lo que no hace la IA', 'lf': 'La IA no…', 'ph': 'no hace el trámite: eso se hace en la web oficial o en la ventanilla'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('Felisa quiere que la IA le explique la carta del ayuntamiento. ¿Qué hace primero?',
                 [('Tapa su nombre, su DNI y su dirección, o copia solo el párrafo que no entiende', True, False),
                  ('Le manda la carta entera con su DNI para que la IA lo tenga todo', False, False),
                  ('Le da también su clave de Cl@ve, por si acaso', False, True),
                  ('Nada: la IA ya sabe lo que pone su carta', False, True)],
                 'Para explicar una carta no hacen falta tus datos. Tápalos antes de hacer la foto o copia solo el trozo que no entiendes.',
                 'Primero tapa sus datos.'),
                ('La IA le explica la carta a Felisa. ¿Quién presenta el papel que falta?',
                 [('Felisa, por la sede electrónica o en el ayuntamiento', True, False),
                  ('La IA, que lo manda sola al ayuntamiento', False, False),
                  ('Nadie: si la IA lo ha explicado, ya está hecho', False, True),
                  ('La compañía que hace la IA', False, True)],
                 'La IA explica y ayuda a preparar, pero no tramita. El trámite se hace por los canales oficiales: la sede electrónica, el teléfono o la ventanilla.',
                 'Felisa. La IA no hace trámites.'),
                ('La IA te dice una dirección de internet para pedir cita médica. ¿Qué haces?',
                 [('La compruebo en la web oficial de la Junta o pregunto en mi centro de salud', True, False),
                  ('Entro enseguida y pongo mis datos', False, False),
                  ('Se la paso a todos mis contactos', False, True),
                  ('Le doy a la IA mi tarjeta sanitaria para que entre ella', False, True)],
                 'La IA se puede inventar direcciones web, y una web falsa es la puerta de muchas estafas. Para la cita, la app oficial del SES (Centro de Salud Online) o tu centro de salud.',
                 'La compruebo antes. La IA se puede inventar webs.'),
            ]),
            ('texto',
             '<p><label for="reflexion-6-2"><b>Tu reflexión en una línea:</b> ¿qué papel de tu casa te gustaría entender mejor, y qué datos vas a tapar antes de pedir ayuda?</label></p>'
             '<p><textarea id="reflexion-6-2" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-6-2-f"><b>Escribe una frase:</b> ¿qué datos tuyos no le das nunca a la IA?</label></p>'
             '<p><textarea id="reflexion-6-2-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('datos-y-privacidad', 'Datos personales y privacidad'), ('ia-que-ya-usas', 'La IA que ya usas sin saberlo')],
}
