# Lección 3.1 · ChatGPT, Claude, Gemini y Copilot
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Datos de herramientas comprobados en fuentes oficiales el 29/11/2026. Precios, límites y nombres
# de modelos cambian a menudo: están escritos sin cifras exactas a propósito.

LECCION = {
    'id': 'asistentes-de-chat',
    'modulo': 3,
    'num': '3.1',
    'titulo': 'ChatGPT, Claude, Gemini y Copilot',
    'minutos': 25,
    'descripcion': 'ChatGPT, Claude, Gemini y Copilot: en qué se parecen, en qué se diferencian y cómo elegir el chat de IA según para qué lo quieres. Lección 3.1 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Pilar tiene 47 años y lleva la oficina de la cooperativa agrícola de Barcarrota. En plena campaña de la aceituna tiene que mandar a los socios un aviso con los horarios de entrega en el molino. Su compañero Fermín le dice: «Pídeselo a ChatGPT, que es el bueno». Su hija, desde Sevilla, le dice que no, que ella usa Gemini, que ya viene en el móvil.</p>'
             '<p>Pilar, que es de las que no se fían de nada a la primera, hace la misma pregunta a los dos. Los dos avisos están bien escritos… pero no son iguales. Uno le pone un horario que ella no le ha dado. El otro le deja huecos y le pregunta a qué hora abre el molino. «¿Y ahora cuál es el bueno?», piensa.</p>'
             '<p>En esta lección vas a conocer los chats de IA más usados y, sobre todo, a elegir el que te conviene para cada cosa.</p>',
             '<p>Pilar trabaja en una cooperativa de aceite.</p>'
             '<p>Tiene que escribir un aviso para los socios.</p>'
             '<p>Un compañero le dice: «Usa ChatGPT».</p>'
             '<p>Su hija le dice: «Usa Gemini».</p>'
             '<p>Pilar pregunta lo mismo a las dos. Las respuestas son distintas.</p>'
             '<p>En esta lección vas a ver qué chat de IA usar para cada cosa.</p>'),
        ]),
        ('Descubre', [
            ('info',
             '<h3>La idea clave</h3>'
             '<p>ChatGPT, Claude, Gemini y Copilot son cuatro [[asistentes de chat|Programas de IA con los que hablas escribiendo o con la voz. Contestan, escriben, resumen y explican.]] de empresas distintas. Por dentro, cada uno funciona con su propio [[modelo|El «cerebro» de cálculo de una IA. Cada empresa tiene el suyo y le cambia el nombre y la versión cada pocos meses.]], que cambia de versión cada pocos meses. Por eso no te aprendas nombres de versiones: te los cambian enseguida.</p>'
             '<p>Para lo de todos los días (escribir un aviso, resumir una carta, explicar algo con palabras sencillas, traducir) los cuatro se parecen mucho más de lo que dicen sus anuncios. Todos tienen una versión gratis con un límite de uso, todos pueden equivocarse y todos te contestan con la misma seguridad cuando aciertan que cuando se inventan algo.</p>'
             '<p>Las diferencias están en los detalles: dónde viene ya instalado, si crea imágenes, si te pide cuenta, la edad mínima y qué hace con tus conversaciones. Y una cosa importante: la misma pregunta te puede dar respuestas distintas en cada uno, e incluso en el mismo si se la repites. Por eso, cuando algo importa, compara y comprueba.</p>',
             '<h3>La idea clave</h3>'
             '<p>ChatGPT, Claude, Gemini y Copilot son chats de IA.</p>'
             '<p>Cada uno es de una empresa diferente.</p>'
             '<p>Los cuatro escriben, resumen y explican.</p>'
             '<p>Los cuatro tienen una versión gratis.</p>'
             '<p>Los cuatro se pueden equivocar.</p>'
             '<p>Cada uno puede dar una respuesta diferente.</p>'),
            ('dos',
             '<h3>ChatGPT y Gemini</h3><ul><li><b>ChatGPT</b> (de la empresa OpenAI): el más conocido. Tiene versión gratis con límite, crea imágenes, puedes hablarle con la voz y puede buscar en internet. En España, desde agosto de 2026, la versión gratis enseña [[anuncios|Publicidad. En ChatGPT gratis salen debajo de algunas respuestas, separados del texto.]] debajo de algunas respuestas.</li>'
             '<li><b>Gemini</b> (de Google): funciona con tu cuenta de Google y ya viene en muchos móviles Android. Gratis crea y edita imágenes, y con «Gemini Live» puedes conversar con la voz.</li></ul>'
             '<h3>Claude y Copilot</h3><ul><li><b>Claude</b> (de la empresa Anthropic): te pide una cuenta con tu correo y solo es para mayores de 18 años. No crea fotos ni dibujos; se centra en escribir, leer documentos y conversar. Sí puede hacer esquemas y gráficos sencillos.</li>'
             '<li><b>Copilot</b> (de Microsoft): viene en los ordenadores con Windows, en el navegador Edge y tiene aplicación para el móvil. Gratis crea imágenes, y está metido también en Word y Excel en algunos planes de pago.</li></ul>'
             '<p>También hay chats dentro de otras aplicaciones, como <b>Meta AI</b> en WhatsApp, Instagram y Facebook (el círculo azul). Funcionan igual: escribes y te contestan.</p>',
             '<h3>ChatGPT y Gemini</h3><ul><li><b>ChatGPT</b> es el más conocido. Hace dibujos. Tiene anuncios en la versión gratis.</li>'
             '<li><b>Gemini</b> es de Google. Viene en muchos móviles. Hace dibujos.</li></ul>'
             '<h3>Claude y Copilot</h3><ul><li><b>Claude</b> es para mayores de 18 años. No hace dibujos.</li>'
             '<li><b>Copilot</b> es de Microsoft. Viene en los ordenadores. Hace dibujos.</li></ul>'),
            ('lab', {
                'tipo': 'clasifica', 'id': 'asistentes-de-chat-para-que', 'titulo': '¿Qué le pides y a quién?',
                'intro': '<p>La pregunta no es «¿cuál es el mejor?», sino «¿cuál me sirve para esto?». Coloca cada encargo: le vale cualquier chat, necesitas uno que busque en internet (y comprobar la fuente), necesitas uno que haga imágenes, o mejor ninguno: pregúntale a una persona o mira una fuente oficial. El primero ya está hecho.</p>',
                'intro_f': '<p>¿Qué chat usar para cada cosa? A veces sirve cualquiera. A veces es mejor preguntar a una persona.</p>',
                'categorias': [
                    {'id': 'cualquiera', 't': 'Te vale cualquiera', 'tf': 'Vale cualquier chat', 'd': 'Escribir, resumir, explicar', 'p': 'Para escribir, resumir o explicar, usa el que ya tengas a mano: se parecen mucho.'},
                    {'id': 'internet', 't': 'Que busque en internet', 'tf': 'Que busque en internet', 'd': 'Datos de hoy, con su fuente', 'p': 'Pídele que te diga de dónde lo saca y abre tú ese enlace.'},
                    {'id': 'imagen', 't': 'Que haga imágenes', 'tf': 'Que haga dibujos', 'd': 'Dibujos y carteles', 'p': 'ChatGPT, Gemini y Copilot hacen imágenes en su versión gratis; Claude no.'},
                    {'id': 'persona', 't': 'Mejor una persona', 'tf': 'Mejor una persona', 'd': 'O una fuente oficial', 'p': 'Salud, dinero, leyes y trámites: la última palabra es de una persona experta o de la web oficial.'}],
                'items': [
                    {'t': 'Escribir el aviso de horarios de entrega para los socios', 'tf': 'Escribir un aviso para los socios', 'c': 'cualquiera', 'f': True,
                     'x': 'Redactar es lo que mejor hacen todos. Los horarios se los das tú: así no se los inventa.', 'xf': 'Cualquier chat. Tú le das las horas.'},
                    {'t': 'Saber qué tiempo va a hacer el sábado en Barcarrota', 'tf': 'Saber el tiempo del sábado', 'c': 'internet', 'f': True,
                     'x': 'Es un dato de hoy: hace falta un chat que busque en internet. O, más fácil, la aplicación del tiempo.', 'xf': 'Que busque en internet. O mira la aplicación del tiempo.'},
                    {'t': 'Un dibujo de un olivo para el cartel de la cooperativa', 'tf': 'Un dibujo de un olivo', 'c': 'imagen', 'f': True,
                     'x': 'Necesitas uno que cree imágenes. En su versión gratis lo hacen ChatGPT, Gemini y Copilot.', 'xf': 'Uno que haga dibujos.'},
                    {'t': 'Decidir si un socio puede cobrar una ayuda de la PAC', 'tf': 'Saber si te dan una ayuda', 'c': 'persona', 'f': True,
                     'x': 'Las ayudas tienen requisitos que cambian cada año. La IA te puede explicar palabras, pero quien decide es la oficina que la tramita.', 'xf': 'Mejor una persona. Pregunta en la oficina.'},
                    {'t': 'Explicar con palabras sencillas una frase difícil de un contrato', 'tf': 'Explicar una frase difícil', 'c': 'cualquiera', 'f': True,
                     'x': 'Cualquiera te lo explica bien. Copia solo la frase, sin nombres ni números de cuenta.', 'xf': 'Cualquier chat. No pongas tus datos.'},
                    {'t': 'Saber si mañana hay huelga de autobuses a Badajoz', 'c': 'internet',
                     'x': 'Es una noticia de hoy. Que te dé el enlace, y compruébalo en la web de la empresa de autobuses.'},
                    {'t': 'Saber si puedes tomar un jarabe con tus pastillas de la tensión', 'c': 'persona',
                     'x': 'Medicinas: tu médico o tu farmacéutico. Como mucho, la IA te ayuda a preparar las preguntas.'},
                    {'t': 'Traducir al portugués el aviso para los socios de Portugal', 'c': 'cualquiera',
                     'x': 'Todos traducen bien. Si se va a imprimir, que lo lea antes alguien que hable portugués.'},
                    {'t': 'La imagen de una botella de aceite para la etiqueta', 'c': 'imagen',
                     'x': 'Imagen. Y ojo: si la vas a vender, revisa letras, detalles y que no se parezca a una marca que ya existe.'},
                    {'t': 'El precio del aceite en origen esta semana', 'c': ['internet', 'persona'],
                     'x': 'Es un dato que cambia cada semana. Que lo busque con su fuente, y compáralo con lo que publica tu cooperativa o la lonja.'},
                    {'t': 'Ideas para la merienda de fin de campaña con 60 euros', 'c': 'cualquiera',
                     'x': 'Para dar ideas, cualquiera. Los precios del súper, los miras tú.'}],
                'reto': {'t': 'Ahora tú: ¿qué le pedirías esta semana a un chat de IA? ¿Qué necesita: cualquiera, internet, imágenes o una persona?', 'tf': '¿Qué le pedirías tú a un chat?', 'ph': 'por ejemplo, el menú de la semana con lo que tengo en la nevera'}}),
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'asistentes-de-chat-mitos', 'titulo': 'Mitos de los chats de IA',
                'intro': '<p>Alrededor de estos chats se oye de todo en el bar y en los grupos de WhatsApp. ¿Qué es verdad y qué es mito? Di también cómo de seguro estás.</p>',
                'intro_f': '<p>Lee cada frase. ¿Es verdad o es un mito?</p>',
                'cartas': [
                    {'t': 'Si dos IA te dicen lo mismo, seguro que es verdad.', 'tf': 'Si dos IA dicen lo mismo, es verdad.', 'v': False, 'f': True,
                     'x': 'Pueden haber aprendido el mismo error de los mismos textos. Que coincidan da algo de confianza, pero lo importante se comprueba en una fuente fiable.', 'xf': 'Es un mito. Las dos se pueden equivocar.'},
                    {'t': 'La misma pregunta puede tener respuestas distintas en cada chat, y hasta en el mismo chat si la repites.', 'tf': 'La misma pregunta puede tener respuestas distintas.', 'v': True, 'f': True,
                     'x': 'Calculan palabra a palabra con algo de azar. Por eso comparar dos respuestas es tan útil.', 'xf': 'Es verdad. Cada vez puede contestar diferente.'},
                    {'t': 'Para usar un chat de IA hay que pagar.', 'tf': 'Para usar un chat de IA hay que pagar.', 'v': False, 'f': True,
                     'x': 'Los cuatro tienen versión gratis, con un límite de uso. Todo este curso se hace gratis.', 'xf': 'Es un mito. Hay versiones gratis.'},
                    {'t': 'Todos los chats de IA crean dibujos y fotos.', 'tf': 'Todos los chats hacen dibujos.', 'v': False, 'f': True,
                     'x': 'ChatGPT, Gemini y Copilot crean imágenes en su versión gratis. Claude no crea fotos ni dibujos, aunque sí esquemas y gráficos.', 'xf': 'Es un mito. Claude no hace dibujos.'},
                    {'t': 'La versión de pago nunca se equivoca.', 'v': False, 'f': True,
                     'x': 'La de pago te deja usarla más y tiene funciones extra, pero también se inventa cosas. Pagar no te libra de comprobar.', 'xf': 'Es un mito. La de pago también se equivoca.'},
                    {'t': 'En muchos chats, lo que escribes puede servir para entrenar la IA si no cambias un ajuste.', 'v': True,
                     'x': 'Suele estar en los ajustes, con nombres como «Mejorar el modelo» o «Actividad». Lo verás en la lección 3.4.'},
                    {'t': 'Hay que elegir un chat y usar solo ese.', 'v': False,
                     'x': 'Puedes usar varios. Para algo importante, preguntar a dos y comparar es una gran costumbre.'},
                    {'t': 'Cada chat tiene una edad mínima, y no es la misma en todos.', 'v': True,
                     'x': 'Claude es solo para mayores de 18 años. ChatGPT y Gemini piden una edad mínima según el país y permiso de los padres para menores.'},
                ]}),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'elige-la-mejor', 'id': 'asistentes-de-chat-compara', 'titulo': 'Dos IA, la misma pregunta',
                'intro': '<p>Así es la tarea de este módulo: la misma pregunta a dos IA. Aquí tienes las respuestas de dos chats a lo que preguntó Pilar y a otras cosas. No te decimos cuál es cuál, porque da igual: lo que importa es saber en qué fijarse. Elige la mejor y mira los criterios.</p>',
                'intro_f': '<p>Dos chats contestan lo mismo. Elige la mejor respuesta. Después te decimos por qué.</p>',
                'rondas': [
                    {'f': True,
                     'pide': 'Escríbeme un aviso corto para los socios de la cooperativa con los horarios de entrega de aceituna en el molino.',
                     'pidef': 'Escribe un aviso para los socios con el horario del molino.',
                     'a': {'t': '<p><b>Aviso a los socios</b></p><p>Os recordamos que el molino recoge aceituna <mark data-c="1">de lunes a sábado, de 8:00 a 20:00</mark>, <mark data-c="1">y los domingos de 9:00 a 14:00</mark>.</p><p><mark data-c="2">La cooperativa agradece profundamente vuestra inestimable colaboración en esta campaña tan importante para el desarrollo socioeconómico de nuestra comarca.</mark></p>'},
                     'b': {'t': '<p><b>Aviso a los socios</b></p><p>Horario de entrega de aceituna en el molino:</p><p>De lunes a viernes: de <mark data-c="1">[hora]</mark> a <mark data-c="1">[hora]</mark><br>Sábados: de [hora] a [hora]<br>Domingos: [abierto o cerrado]</p><p>Gracias por vuestra colaboración.</p><p><mark data-c="3">No conozco vuestro horario: dime las horas y te lo dejo listo para mandar.</mark></p>'},
                     'mejor': 'b',
                     'criterios': [{'c': 1, 't': 'No se inventa datos que no le has dado.', 'tf': 'No se inventa las horas.'},
                                   {'c': 2, 't': 'Es corto y va al grano, como pediste.', 'tf': 'Es corto.'},
                                   {'c': 3, 't': 'Te dice lo que falta y te ofrece completarlo.', 'tf': 'Te pide las horas.'}],
                     'x': 'Las dos están bien escritas, pero la A se ha inventado el horario: si Pilar no se da cuenta, tendrá a los socios en la puerta a deshora. La B deja huecos y pregunta. Esto pasa con cualquier marca: unas veces acierta una y otras la otra.',
                     'xf': 'La A se inventa las horas. La B deja huecos. La B es mejor.'},
                    {'f': True,
                     'pide': '¿Cuándo es la poda del olivo en Extremadura? Contéstame en pocas frases.',
                     'pidef': '¿Cuándo se podan los olivos?',
                     'a': {'t': '<p>En Extremadura, la poda del olivo se suele hacer <mark data-c="2">al terminar la recogida, a finales del invierno</mark>, cuando ya han pasado las heladas más fuertes.</p><p><mark data-c="3">Depende mucho de la zona y del año: para tu finca, pregunta en tu cooperativa o en la oficina comarcal agraria.</mark></p>'},
                     'b': {'t': '<p><mark data-c="1">La poda del olivo en Extremadura está regulada por ley y debe hacerse obligatoriamente entre el 15 de enero y el 28 de febrero</mark>, <mark data-c="2">según establecen las normas agrarias vigentes en la región para todos los olivareros.</mark></p>'},
                     'mejor': 'a',
                     'criterios': [{'c': 1, 't': 'No se inventa normas ni fechas exactas.', 'tf': 'No se inventa una ley.'},
                                   {'c': 2, 't': 'Contesta lo que se le pregunta, con prudencia.', 'tf': 'Contesta con cuidado.'},
                                   {'c': 3, 't': 'Te dice con quién comprobarlo.', 'tf': 'Te dice a quién preguntar.'}],
                     'x': 'La B suena muy oficial, pero se ha sacado de la manga una ley y unas fechas. La A da una orientación, reconoce que depende y te manda a quien sabe. Cuando dos IA no coinciden en un dato, eso es una señal: compruébalo.',
                     'xf': 'La B se inventa una ley. La A te dice a quién preguntar. La A es mejor.'},
                    {'pide': 'Resume en tres puntos esta carta del banco sobre la cuenta de la cooperativa. (Pilar pega solo el texto, sin números de cuenta.)',
                     'a': {'t': '<ul><li><mark data-c="1">Suben la comisión de mantenimiento a partir del mes que viene.</mark></li><li><mark data-c="1">Si tenéis la nómina o los recibos domiciliados, no se cobra.</mark></li><li><mark data-c="2">Si no estáis de acuerdo, podéis cancelar la cuenta sin coste en dos meses.</mark></li></ul>'},
                     'b': {'t': '<p>Este documento es una comunicación de la entidad financiera en la que se informa de diversas modificaciones en las condiciones contractuales, entre las que destacan algunas cuestiones relativas a comisiones, así como otros aspectos que conviene revisar con detenimiento. <mark data-c="3">Para analizarla mejor, dime el número de cuenta y el CIF de la cooperativa.</mark></p>'},
                     'mejor': 'a',
                     'criterios': [{'c': 1, 't': 'Hace lo que se le pide: tres puntos claros.'},
                                   {'c': 2, 't': 'Te dice qué puedes hacer tú.'},
                                   {'c': 3, 't': 'No te pide datos que no necesita.'}],
                     'x': 'La A cumple: tres puntos y qué hacer. La B da vueltas sin decir nada y, encima, te pide el número de cuenta y el CIF: no hacen falta para resumir una carta. Aun así, con la A, comprueba los plazos en la carta original.'},
                ]}),
            ('tarea',
             '<h3>Tarea del módulo · 15 minutos</h3>'
             '<p>Esta es la tarea del módulo 3: <b>haz la misma pregunta a dos IA y compara las respuestas</b>.</p>'
             '<ol><li>Abre dos chats de IA gratis, por ejemplo dos de estos: ChatGPT, Gemini, Claude o Copilot. Si solo tienes uno en el móvil, abre el otro en el navegador.</li>'
             '<li>Escribe en los dos exactamente la misma pregunta. Elige una de estas, o una tuya:<ul><li><q>Explícame en 5 frases cuándo y cómo se poda un olivo en Extremadura.</q></li><li><q>Dame 3 ideas para una merienda de la asociación con 30 personas y 60 euros.</q></li><li><q>¿Qué tengo que llevar para renovar el DNI?</q></li></ul></li>'
             '<li>Lee las dos respuestas y apunta, para cada una: ¿cuál se entiende mejor?, ¿alguna dice un dato que la otra no dice o que contradice?, ¿te dice de dónde lo saca?, ¿te pide algún dato tuyo?</li>'
             '<li>Si no coinciden en algún dato (una fecha, un precio, un documento), búscalo en una web oficial. ¿Cuál acertó?</li>'
             '<li>Por último, pregúntale a una de ellas lo mismo otra vez. ¿Te contesta igual?</li></ol>'
             '<p>No hace falta crearte cuenta en todas: usa las que ya tengas. No pongas tu nombre completo, tu DNI ni datos de nadie.</p>'
             '<p>Si no quieres usar ninguna IA todavía, haz la comparación con personas: hazle la misma pregunta a dos personas de tu entorno y compara sus respuestas con las mismas cuatro preguntas. Verás que pasa lo mismo.</p>',
             '<h3>Tarea del módulo · 15 minutos</h3>'
             '<ol><li>Abre dos chats de IA. Por ejemplo: ChatGPT y Gemini.</li>'
             '<li>Escribe lo mismo en los dos: <q>Dame 3 ideas para una merienda con 30 personas.</q></li>'
             '<li>Lee las dos respuestas.</li>'
             '<li>Piensa: ¿cuál se entiende mejor?</li>'
             '<li>Piensa: ¿dicen cosas diferentes?</li></ol>'
             '<p>No pongas tu nombre ni tu DNI.</p>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Para elegir, hazte tres preguntas: <b>¿qué necesito?</b> (escribir, buscar algo de hoy, una imagen), <b>¿qué tengo ya?</b> (el móvil Android trae Gemini; el ordenador con Windows, Copilot) y <b>¿qué hace con mis datos?</b></p>'
             '<ul><li><b>En el trabajo:</b> como Pilar, usa la que tengas a mano para redactar avisos y correos, dale tú los datos (horarios, precios, fechas) y, si es algo delicado, pásalo por una segunda IA o por un compañero.</li>'
             '<li><b>En casa:</b> si un chat te dice algo sobre salud, dinero o un trámite, que no sea la última palabra. Compara con otro y, sobre todo, con la web oficial o con una persona experta.</li>'
             '<li><b>En el pueblo o la asociación:</b> no hace falta que todo el mundo use la misma. Lo que sí conviene es acordar una norma: los datos de los socios no se meten en ningún chat.</li></ul>',
             '<ul><li><b>En el trabajo:</b> usa el chat que tengas. Tú le das las horas y los precios.</li>'
             '<li><b>En casa:</b> en salud y dinero, pregunta también a una persona.</li>'
             '<li><b>En el pueblo:</b> no pongas en el chat los datos de los socios.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Enséñale a alguien de tu entorno las dos respuestas que conseguiste en la tarea, sin decirle cuál es de cada IA. ¿Cuál elegiría? ¿Por qué? Después cuéntale el truco de esta lección: <b>no busques la mejor IA, busca la mejor respuesta, y compara cuando importa</b>.</p>'
             '<p>Si quieres, mándanos por WhatsApp tu comparación y la comentamos.</p>',
             '<p>Enseña a una persona tus dos respuestas.</p><ul><li>Pregúntale cuál le gusta más.</li><li>Cuéntale que es bueno comparar.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'asistentes-de-chat-explica', 'titulo': 'Explícaselo a…', 'tema': 'cómo elegir un chat de IA',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Cuáles hay', 'lf': 'Hay varios chats…', 'ph': 'ChatGPT, Gemini, Claude y Copilot, y todos tienen versión gratis'},
                    {'l': 'Cómo elegir', 'lf': 'Para elegir…', 'ph': 'según para qué lo quieras: escribir, buscar algo de hoy o hacer un dibujo'},
                    {'l': 'Un truco', 'lf': 'Un truco', 'ph': 'si es importante, pregúntale lo mismo a dos y compara'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('¿Cuál es la mejor forma de elegir un chat de IA?',
                 [('Según para qué lo quiero, lo que ya tengo y qué hace con mis datos', True, False),
                  ('El que más anuncios tenga en la tele', False, False),
                  ('Siempre el más caro, porque no se equivoca', False, True),
                  ('El que use más gente del pueblo', False, True)],
                 'Para lo de todos los días se parecen mucho. Elige según lo que necesitas (texto, imágenes, algo de hoy), lo que ya tienes en el móvil o el ordenador y cómo trata tus datos.',
                 'Elige según para qué lo quieres.'),
                ('Haces la misma pregunta a dos IA y te dan dos fechas distintas. ¿Qué haces?',
                 [('Lo compruebo en una web oficial o con una persona que lo sepa', True, False),
                  ('Me quedo con la que suene más segura', False, False),
                  ('Hago la media de las dos fechas', False, True),
                  ('Le pregunto a una tercera IA y voto por mayoría', False, True)],
                 'Que no coincidan es una señal de alarma. Las dos pueden sonar seguras y estar mal. Busca la fuente original.',
                 'Lo compruebas en una web oficial.'),
                ('¿Cuál de estas frases es verdad?',
                 [('Claude no crea fotos ni dibujos, y ChatGPT, Gemini y Copilot sí', True, False),
                  ('Los cuatro chats son de la misma empresa', False, False),
                  ('Solo funcionan si pagas', False, True),
                  ('Nunca se equivocan si les preguntas dos veces', False, True)],
                 'Son de empresas distintas (OpenAI, Anthropic, Google y Microsoft), todos tienen versión gratis y todos se pueden equivocar. En imágenes sí hay diferencia: Claude no las crea.',
                 'Claude no hace dibujos. Los otros tres, sí.'),
            ]),
            ('texto',
             '<p><label for="reflexion-3-1"><b>Tu reflexión en una línea:</b> después de comparar dos IA, ¿qué te ha sorprendido?</label></p>'
             '<p><textarea id="reflexion-3-1" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-3-1-f"><b>Escribe una frase:</b> ¿qué chat de IA vas a usar tú?</label></p>'
             '<p><textarea id="reflexion-3-1-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('ia-que-conversa', 'IA que conversa'), ('que-es-un-prompt', 'Qué es un «prompt»')],
}
