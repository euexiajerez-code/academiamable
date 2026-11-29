# Lección 3.4 · ¿Gratis o de pago?
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Datos comprobados el 29/11/2026 en las webs oficiales y prensa: planes baratos de unos 5 a 10 € al
# mes (Google AI Plus 4,99 €, ChatGPT Go), planes completos de unos 20 a 23 € (ChatGPT Plus, Google
# AI Pro 21,99 €, Claude Pro 20 $ en EE. UU.), planes profesionales desde unos 100 €; anuncios en
# ChatGPT gratis y Go en España desde agosto de 2026. Cambian a menudo: no se ponen cifras exactas.

LECCION = {
    'id': 'gratis-o-de-pago',
    'modulo': 3,
    'num': '3.4',
    'titulo': '¿Gratis o de pago?',
    'minutos': 25,
    'descripcion': 'IA gratis o de pago: qué te da cada versión, qué das a cambio con tus datos, cuándo compensa pagar y cómo evitar suscripciones que se renuevan solas. Lección 3.4 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Sergio tiene 34 años y es electricista autónomo en Higuera de Vargas. Usa un chat de IA gratis para preparar presupuestos y contestar correos, y le va bien. Pero un día le sale un aviso: «Has alcanzado el límite. Vuelve más tarde o mejora tu plan». Y justo tenía que mandar un presupuesto a una casa rural de Zafra.</p>'
             '<p>Esa misma semana, revisando el banco, ve un cargo de casi 23 euros que no reconoce. Tira del hilo: es una IA de pago que su hija adolescente activó en su móvil «para probar una semana gratis»… y que se renovó sola. «Pues mira, ya puestos, ¿me compensa pagar a mí?», se pregunta.</p>'
             '<p>En esta lección vas a ver qué te da la versión gratis, qué cambia si pagas, qué das a cambio cuando no pagas y cómo no llevarte sustos con las suscripciones.</p>',
             '<p>Sergio es electricista.</p>'
             '<p>Usa un chat de IA gratis para su trabajo.</p>'
             '<p>Un día el chat le dice: «Has llegado al límite».</p>'
             '<p>Después ve un cobro de 23 euros en el banco.</p>'
             '<p>Su hija probó una IA gratis una semana. Luego se pagó sola.</p>'
             '<p>En esta lección vas a ver si te compensa pagar.</p>'),
        ]),
        ('Descubre', [
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Todos los chats de IA grandes tienen una versión <b>gratis</b> que sirve para casi todo lo de este curso. Tiene un [[límite de uso|Cuántos mensajes, imágenes o minutos de voz puedes usar en un tiempo. Cuando llegas, tienes que esperar o pagar.]]: cuando lo pasas, te toca esperar unas horas o cambiar a otra IA. Algunas funciones (vídeo, investigar a fondo, documentos muy largos) son limitadas o solo de pago.</p>'
             '<p>Pero gratis no quiere decir que no des nada. Lo que das es, sobre todo, <b>información</b>: en muchos chats, lo que escribes puede usarse para [[entrenar|Usar tus conversaciones como ejemplos para mejorar la IA. Suele poder desactivarse en los ajustes.]] la IA si no cambias un ajuste, y en algunos la versión gratis tiene anuncios (en ChatGPT, en España, desde agosto de 2026), que pueden tener en cuenta de qué estás hablando. No es ningún escándalo, pero tienes que saberlo para decidir qué le cuentas.</p>'
             '<p>Las versiones de <b>pago</b> van por [[suscripción|Pagas una cantidad cada mes o cada año, y se cobra sola hasta que la cancelas.]]. Hay planes baratos de unos 5 a 10 euros al mes, planes completos de unos 20 a 23 euros al mes y planes profesionales de 100 euros o más. Los precios y lo que incluye cada uno cambian a menudo: míralos siempre en la web oficial antes de pagar.</p>',
             '<h3>La idea clave</h3>'
             '<p>Los chats de IA tienen una versión gratis.</p>'
             '<p>La versión gratis tiene un límite. Si llegas, esperas.</p>'
             '<p>Lo gratis también tiene un precio: tus datos.</p>'
             '<p>Lo que escribes puede servir para mejorar la IA.</p>'
             '<p>Las versiones de pago se pagan cada mes.</p>'
             '<p>Se cobran solas hasta que las cancelas.</p>'),
            ('dos',
             '<h3>Lo que te da pagar</h3><ul class="lista-ok"><li>Más uso: más mensajes, más imágenes, más voz antes de llegar al límite.</li><li>Funciones extra: vídeo, investigar a fondo, documentos más largos.</li><li>En algunos planes, sin anuncios.</li><li>A veces, almacenamiento en la nube incluido (como en los planes de Google o Microsoft).</li></ul>'
             '<h3>Lo que pagar NO te da</h3><ul><li>Que no se equivoque: la de pago también se inventa cosas.</li><li>Privacidad automática: en muchos planes personales el ajuste de entrenar con tus datos es el mismo que en el gratis. Revísalo.</li><li>Que te sirva más si solo la usas de vez en cuando.</li><li>Que no tengas que comprobar lo importante.</li></ul>',
             '<h3>Si pagas</h3><ul class="lista-ok"><li>Puedes usarla más.</li><li>Tiene cosas extra.</li></ul>'
             '<h3>Aunque pagues</h3><ul><li>La IA se sigue equivocando.</li><li>Revisa qué hace con tus datos.</li></ul>'),
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'gratis-o-de-pago-mitos', 'titulo': 'Gratis y de pago: ¿verdad o mito?',
                'intro': '<p>Sobre lo que cuesta la IA se oyen muchas cosas. Separa lo que es verdad de lo que es mito antes de sacar la tarjeta.</p>',
                'intro_f': '<p>Lee cada frase. ¿Es verdad o es un mito?</p>',
                'cartas': [
                    {'t': 'Si pago, la IA ya no se equivoca.', 'tf': 'Si pagas, la IA no se equivoca.', 'v': False, 'f': True,
                     'x': 'Pagar te da más uso y funciones, no la verdad. Lo importante se comprueba igual.', 'xf': 'Es un mito. También se equivoca.'},
                    {'t': 'Una «prueba gratis» suele convertirse en pago si no la cancelas a tiempo.', 'tf': 'La prueba gratis luego se paga sola.', 'v': True, 'f': True,
                     'x': 'Te piden la tarjeta al empezar y cobran el primer mes cuando acaba la prueba. Apunta la fecha en el calendario.', 'xf': 'Es verdad. Apunta el día para cancelarla.'},
                    {'t': 'Lo gratis no me cuesta nada de nada.', 'tf': 'Lo gratis no cuesta nada.', 'v': False, 'f': True,
                     'x': 'No pagas con dinero, pero sí con información: tus conversaciones pueden servir para entrenar la IA y, en algunos, para enseñarte anuncios.', 'xf': 'Es un mito. Das tus datos.'},
                    {'t': 'Si borro la aplicación del móvil, se cancela la suscripción.', 'tf': 'Si borras la aplicación, dejas de pagar.', 'v': False, 'f': True,
                     'x': 'Borrar la aplicación no cancela nada: se sigue cobrando. Hay que cancelarla donde la contrataste (la web, Google Play o la App Store).', 'xf': 'Es un mito. Tienes que cancelarla.'},
                    {'t': 'En muchos chats puedo desactivar que usen mis conversaciones para entrenar la IA.', 'v': True, 'f': True,
                     'x': 'Busca en los ajustes algo como «Controles de datos», «Mejorar el modelo» o «Actividad». Lo vas a buscar en la tarea.', 'xf': 'Es verdad. Está en los ajustes.'},
                    {'t': 'El precio puede cambiar según pagues en la web o desde la tienda de aplicaciones.', 'v': True,
                     'x': 'Pasa a menudo: compara antes. Y donde pagues, ahí tendrás que cancelar.'},
                    {'t': 'Para hacer este curso necesito una IA de pago.', 'v': False,
                     'x': 'No. Todas las tareas se hacen con versiones gratis. Si llegas al límite, espera o usa otra.'},
                    {'t': 'En las tiendas de aplicaciones hay apps que imitan a las conocidas para cobrarte.', 'v': True,
                     'x': 'Mira bien quién la ha hecho (OpenAI, Google, Anthropic o Microsoft) antes de instalar, o entra desde la web oficial.'},
                ]}),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'gratis-o-de-pago-compensa', 'titulo': '¿Te basta lo gratis?',
                'intro': '<p>Ayuda a Sergio y a sus vecinos a decidir. Para cada uso: ¿basta con lo gratis, puede compensar pagar, o es algo que no le darías a ninguna IA, pagues o no? La primera ya está hecha.</p>',
                'intro_f': '<p>¿Basta con lo gratis? ¿O compensa pagar? ¿O no se lo das a ninguna IA?</p>',
                'categorias': [
                    {'id': 'gratis', 't': 'Basta lo gratis', 'tf': 'Basta lo gratis', 'd': 'Uso de vez en cuando', 'p': 'Si llegas al límite, espera unas horas o usa otra IA gratis.'},
                    {'id': 'pagar', 't': 'Puede compensar pagar', 'tf': 'Puede compensar pagar', 'd': 'Uso diario o de trabajo', 'p': 'Prueba un mes, apunta la fecha de renovación y mira si de verdad la usas.'},
                    {'id': 'ninguna', 't': 'A ninguna IA', 'tf': 'A ninguna IA', 'd': 'Ni gratis ni de pago', 'p': 'DNI, claves, datos de salud o de otras personas: ni gratis ni pagando.'}],
                'items': [
                    {'t': 'Escribir la felicitación de cumpleaños de tu madre una vez al año', 'tf': 'Una felicitación de cumpleaños', 'c': 'gratis', 'f': True,
                     'x': 'Es un uso de vez en cuando: te sobra con lo gratis.', 'xf': 'Basta lo gratis.'},
                    {'t': 'Sergio prepara cada día presupuestos y correos y siempre llega al límite', 'tf': 'Usarla todos los días para el trabajo', 'c': 'pagar', 'f': True,
                     'x': 'Si la usas a diario para trabajar y el límite te frena, puede compensar. Prueba un mes y haz cuentas del tiempo que te ahorra.', 'xf': 'Puede compensar pagar.'},
                    {'t': 'Pegar en el chat el DNI y la cuenta del banco de un cliente', 'tf': 'Poner el DNI de un cliente', 'c': 'ninguna', 'f': True,
                     'x': 'Datos de otra persona: ni gratis ni de pago. Para el presupuesto, pon «[cliente]» y rellénalo tú después.', 'xf': 'A ninguna IA.'},
                    {'t': 'Resumir la carta del ayuntamiento que te llega de vez en cuando', 'tf': 'Resumir una carta', 'c': 'gratis', 'f': True,
                     'x': 'Lo gratis lo hace de sobra. Quita tu nombre y tu dirección antes.', 'xf': 'Basta lo gratis.'},
                    {'t': 'Hacer un vídeo con IA para el anuncio de la casa rural', 'tf': 'Hacer vídeos con IA', 'c': ['pagar', 'gratis'], 'f': True,
                     'x': 'El vídeo casi siempre es de pago o con muy pocos usos gratis. Si es algo puntual, mira antes si alguna te da un vídeo gratis.', 'xf': 'Suele haber que pagar.'},
                    {'t': 'Contarle al chat el informe médico completo de tu padre', 'c': 'ninguna',
                     'x': 'Los datos de salud son de lo más delicado. Si no entiendes una palabra, copia solo esa palabra, sin nombres.'},
                    {'t': 'Una asociación que hace carteles y avisos todas las semanas', 'c': ['gratis', 'pagar'],
                     'x': 'Muchas veces basta con lo gratis repartiendo entre dos IA. Si se queda corto, hay planes para entidades: antes, compara precios y mirad qué datos se guardan.'},
                    {'t': 'Preguntar qué plantar en el huerto en primavera', 'c': 'gratis',
                     'x': 'Uso de casa y de vez en cuando: lo gratis va sobrado.'},
                    {'t': 'Las contraseñas de la web de la tienda, para que la IA «te ayude a recordarlas»', 'c': 'ninguna',
                     'x': 'Las claves no se dan nunca a ninguna IA. Usa el gestor de contraseñas del móvil.'},
                    {'t': 'Una traductora que trabaja ocho horas al día con documentos largos', 'c': 'pagar',
                     'x': 'Uso profesional, diario y con documentos largos: ahí el plan de pago suele compensar. Y que revise el ajuste de privacidad.'}],
                'reto': {'t': 'Ahora tú: ¿para qué usas o usarías la IA? ¿Te bastaría lo gratis?', 'tf': '¿Te basta lo gratis a ti?', 'ph': 'por ejemplo, dos o tres veces por semana para mensajes: me basta'}}),
            ('lab', {
                'tipo': 'detective', 'id': 'gratis-o-de-pago-revisa', 'titulo': 'Revisa tus suscripciones y tus datos', 'meta': 4,
                'intro': '<p>Haz de detective en tu propio móvil, como Sergio con el banco. Marca cada cosa que revises. Si no sabes cómo, abre «¿Cómo comprobarlo?». Con 4 tienes la revisión hecha. Se guarda en este móvil.</p>',
                'intro_f': '<p>Revisa tu móvil. Marca lo que mires. Tienes que mirar 4 cosas.</p>',
                'sitios': [
                    {'id': 'play', 't': 'Las suscripciones de Google Play (Android)', 'tf': 'Pagos de tu móvil Android', 'd': 'Lo que pagas cada mes desde el móvil.', 'df': 'Mira qué pagas cada mes.', 'f': True,
                     'pasos': ['Abre la aplicación Google Play Store.', 'Toca tu foto o tu inicial, arriba a la derecha.', 'Entra en «Pagos y suscripciones» y luego en «Suscripciones».', 'Si hay algo que no usas, cancélalo ahí mismo.'],
                     'pasosf': ['Abre Google Play.', 'Toca tu foto, arriba.', 'Toca «Pagos y suscripciones».', 'Mira lo que pagas.']},
                    {'id': 'apple', 't': 'Las suscripciones del iPhone', 'tf': 'Pagos de tu iPhone', 'd': 'Lo que pagas desde la App Store.', 'df': 'Mira qué pagas cada mes.', 'f': True,
                     'pasos': ['Abre «Ajustes».', 'Toca tu nombre, arriba del todo.', 'Toca «Suscripciones».', 'Si hay algo que no usas, cancélalo ahí mismo.'],
                     'pasosf': ['Abre Ajustes.', 'Toca tu nombre.', 'Toca «Suscripciones».']},
                    {'id': 'banco', 't': 'El extracto del banco', 'tf': 'Los cobros del banco', 'd': 'Cobros pequeños que se repiten cada mes.', 'df': 'Busca cobros de cada mes.', 'f': True,
                     'pasos': ['Abre la aplicación de tu banco o mira el extracto en papel.', 'Busca cobros que se repitan cada mes o cada año.', 'Fíjate en nombres como OpenAI, Google, Apple, Microsoft o Anthropic.', 'Si no reconoces uno, llama a tu banco.'],
                     'pasosf': ['Mira los cobros del banco.', 'Busca cobros que se repiten.', 'Si no sabes qué es, llama al banco.']},
                    {'id': 'entrenar', 't': 'El ajuste de «mejorar el modelo» de tu chat de IA', 'tf': 'El ajuste de tus datos en el chat', 'd': 'Si tus conversaciones sirven para entrenar la IA.', 'df': 'Si tus chats sirven para la IA.', 'f': True,
                     'pasos': ['Abre tu chat de IA y entra en «Ajustes» o en tu perfil.', 'Busca algo como «Controles de datos», «Privacidad», «Mejorar el modelo» o «Actividad».', 'Lee qué dice y decide si lo quieres activado o no.'],
                     'pasosf': ['Abre tu chat de IA.', 'Toca «Ajustes».', 'Busca «Privacidad» o «Datos».']},
                    {'id': 'historial', 't': 'Las conversaciones antiguas', 'd': 'Chats viejos donde quizá pusiste algún dato.', 'df': 'Tus chats antiguos.',
                     'pasos': ['Abre tu chat de IA y mira la lista de conversaciones.', 'Si en alguna pusiste un dato personal, bórrala.', 'En los ajustes suele haber una opción para borrar todo el historial.']},
                    {'id': 'calendario', 't': 'Un recordatorio antes de que acabe una prueba gratis', 'd': 'Para cancelar antes de que te cobren.', 'df': 'Para no pagar sin querer.',
                     'pasos': ['Si has empezado una prueba gratis, mira qué día acaba.', 'Ponte una alarma o un recordatorio dos días antes.', 'Ese día decide: si no la usas, cancélala.']},
                    {'id': 'familia', 't': 'Las compras desde el móvil de los hijos', 'd': 'Que no puedan pagar sin tu permiso.', 'df': 'Que tus hijos no paguen sin permiso.',
                     'pasos': ['En Android, en Google Play, busca en Ajustes la opción de pedir autenticación para las compras.', 'En el iPhone, usa «En familia» y activa «Solicitar la compra».', 'Así cada pago pasa por ti.']},
                ]}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<ol><li>Haz la revisión del laboratorio de arriba: al menos las suscripciones de tu móvil y el ajuste de «mejorar el modelo» de tu chat de IA.</li>'
             '<li>Abre la página de precios de una IA que uses (búscala en su web oficial). Apunta qué incluye su versión gratis y cuánto cuesta el plan más barato. ¿Te cambiaría algo pagar?</li>'
             '<li>Compara: hazle a tu chat gratis y a otro chat gratis la misma pregunta: <q>¿Qué cambia entre tu versión gratis y la de pago? Respóndeme en 4 puntos.</q> ¿Te dicen lo mismo que la web? (Así haces también la tarea del módulo, y verás que a veces se equivocan hablando de sí mismas.)</li>'
             '<li>Decide con esta regla: <b>si no llegas al límite casi nunca, no pagues</b>. Si llegas cada día y es para trabajar, prueba un mes y ponte un recordatorio.</li></ol>'
             '<p>No hace falta contratar nada para hacer esta tarea. Si pruebas un plan, no metas la tarjeta en una web que no sea la oficial.</p>'
             '<p>Si no quieres usar ninguna IA todavía, haz solo la revisión del banco y de las suscripciones del móvil: es útil para todo, no solo para la IA.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Mira lo que pagas cada mes en tu móvil.</li>'
             '<li>Mira los cobros de tu banco.</li>'
             '<li>Abre tu chat de IA. Busca «Privacidad» en los ajustes.</li>'
             '<li>Piensa: ¿te basta lo gratis?</li></ol>'
             '<p>Si no sabes, pide ayuda a alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>La pregunta no es «¿gratis o de pago?», sino «¿cuánto la uso y qué le cuento?».</p>'
             '<ul><li><b>En el trabajo:</b> si la usas a diario y el límite te frena, como a Sergio, un plan de pago puede salir a cuenta. Haz números: ¿cuántas horas te ahorra al mes? Y revisa el ajuste de datos, pagues o no, porque ahí van cosas de tus clientes.</li>'
             '<li><b>En casa:</b> lo gratis sobra para casi todo. Revisa cada pocos meses las suscripciones del móvil y del banco, y activa que las compras de los hijos pasen por ti.</li>'
             '<li><b>En el pueblo o la asociación:</b> antes de pagar nada, probad con lo gratis repartiendo entre dos IA. Si pagáis, que sea a nombre de la asociación, con factura, y que quede claro quién la cancela si deja de hacer falta.</li></ul>',
             '<ul><li><b>En el trabajo:</b> si la usas mucho, puede compensar pagar.</li>'
             '<li><b>En casa:</b> lo gratis casi siempre basta. Revisa tus cobros.</li>'
             '<li><b>En el pueblo:</b> primero probad lo gratis.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Seguro que alguien de tu entorno paga alguna suscripción que ya no usa. Enséñale a mirar las suscripciones del móvil y el ajuste de datos de su chat de IA. Y cuéntale la regla de esta lección: <b>pagar te da más uso, no más verdad</b>.</p>'
             '<p>Sergio, por cierto, canceló la suscripción de su hija, siguió con lo gratis y se apuntó en el calendario mirar el límite durante un mes antes de decidir.</p>'
             '<p>Si quieres, mándanos por WhatsApp qué has descubierto en tu revisión.</p>',
             '<p>Enseña a una persona a mirar lo que paga cada mes.</p><ul><li>Cuéntale que lo gratis casi siempre basta.</li><li>Cuéntale que, si pagas, la IA también se equivoca.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'gratis-o-de-pago-explica', 'titulo': 'Explícaselo a…', 'tema': 'si compensa pagar por una IA',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Qué da lo gratis', 'lf': 'Lo gratis…', 'ph': 'sirve para casi todo, con un límite de uso'},
                    {'l': 'Qué das a cambio', 'lf': 'A cambio…', 'ph': 'tus conversaciones pueden servir para entrenar la IA, si no lo desactivas'},
                    {'l': 'Un cuidado con las suscripciones', 'lf': 'Un cuidado', 'ph': 'se renuevan solas: apunta la fecha y cancela donde la contrataste'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('¿Qué das a cambio, muchas veces, cuando usas una IA gratis?',
                 [('Información: lo que escribes puede servir para entrenarla y, en algunas, para enseñarte anuncios', True, False),
                  ('Nada de nada: lo gratis es gratis', False, False),
                  ('Un trozo de la memoria del móvil para siempre', False, True),
                  ('Tienes que dejarle tu DNI', False, True)],
                 'No pagas con dinero, pero sí con información. Revisa el ajuste de entrenamiento y no le cuentes datos personales.',
                 'Das tus datos.'),
                ('Tu hija activó una prueba gratis de una IA en tu móvil y ahora te cobran cada mes. ¿Qué haces?',
                 [('La cancelo donde se contrató (Google Play, App Store o la web) y activo que las compras pasen por mí', True, False),
                  ('Borro la aplicación y ya está', False, False),
                  ('Espero, que seguro que deja de cobrar sola', False, True),
                  ('Cambio el PIN de la tarjeta', False, True)],
                 'Borrar la aplicación no cancela nada. Se cancela donde se pagó, y conviene activar que cada compra pida tu permiso.',
                 'La cancelas en Google Play o en la App Store.'),
                ('¿Cuándo puede compensar pagar una IA?',
                 [('Cuando la uso a diario, sobre todo para trabajar, y el límite gratis se me queda corto', True, False),
                  ('Siempre, porque la de pago no se equivoca', False, False),
                  ('Nunca, la de pago es un timo', False, True),
                  ('Cuando quiero que me guarde las contraseñas', False, True)],
                 'Si la usas poco, lo gratis te sobra. Si la usas mucho y el límite te frena, prueba un mes. Lo que no cambia: hay que comprobar y cuidar los datos.',
                 'Si la usas mucho para trabajar.'),
            ]),
            ('texto',
             '<p><label for="reflexion-3-4"><b>Tu reflexión en una línea:</b> con lo que has visto, ¿te basta lo gratis? ¿Qué has encontrado en tu revisión?</label></p>'
             '<p><textarea id="reflexion-3-4" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-3-4-f"><b>Escribe una frase:</b> ¿te basta la IA gratis?</label></p>'
             '<p><textarea id="reflexion-3-4-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('datos-y-privacidad', 'Datos personales y privacidad'), ('asistentes-de-chat', 'ChatGPT, Claude, Gemini y Copilot')],
}
