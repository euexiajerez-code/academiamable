# Lección 4.2 · La fórmula: quién eres, qué quieres, cómo lo quieres
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Los 6 ingredientes son los del evaluador (reglas_prompts.py): Quién eres, Qué quieres, Para qué,
# Formato, Tono y Límites o ejemplo. Cada chip del constructor de abajo enciende su ingrediente.

from reglas_prompts import GALERIA

# Constructor propio de esta lección: para la tarea del módulo (un cartel o un mensaje para tu
# negocio o tu asociación). 'f': True = sale en Fácil.
CONSTRUCTOR_M4 = [
    {'k': 'rol', 't': '¿Quién eres?', 'tf': '¿Quién eres?', 'chips': [
        {'t': 'Tengo una frutería en Zafra', 'f': True},
        {'t': 'Soy de la junta de una asociación del pueblo', 'f': True},
        {'t': 'Tengo un taller en el pueblo'},
        {'t': 'Somos un club deportivo de la comarca'}]},
    {'k': 'tarea', 't': '¿Qué quieres que haga?', 'tf': '¿Qué quieres?', 'chips': [
        {'t': 'Escribe un mensaje de WhatsApp para mis clientes', 'f': True},
        {'t': 'Haz el texto de un cartel', 'f': True},
        {'t': 'Dame tres ideas de titular para un cartel'},
        {'t': 'Escribe una publicación para Facebook'}]},
    {'k': 'contexto', 't': '¿Para qué es?', 'tf': '¿Para qué es?', 'chips': [
        {'t': 'para avisar de que llevamos la compra a casa los martes y los jueves', 'f': True},
        {'t': 'para invitar a los vecinos a la fiesta de la asociación', 'f': True},
        {'t': 'para pedir voluntarios para la carrera solidaria'},
        {'t': 'para anunciar que abrimos también los sábados por la tarde'}]},
    {'k': 'formato', 't': '¿Cómo lo quieres?', 'tf': '¿Cómo de largo?', 'chips': [
        {'t': 'En menos de 60 palabras, para WhatsApp', 'f': True},
        {'t': 'En 4 líneas cortas, para el escaparate', 'f': True},
        {'t': 'Con un titular grande y 3 datos debajo'},
        {'t': 'En dos versiones: una corta y otra más larga'}]},
    {'k': 'tono', 't': '¿Con qué tono?', 'tf': '¿Cómo tiene que sonar?', 'chips': [
        {'t': 'Con un tono cercano y alegre', 'f': True},
        {'t': 'De usted y con respeto, que muchos son mayores', 'f': True},
        {'t': 'En lectura fácil, con frases cortas'},
        {'t': 'Con gracia, pero sin pasarse'}]},
    {'k': 'limites', 't': '¿Qué no quieres?', 'tf': '¿Qué no quieres?', 'chips': [
        {'t': 'No te inventes precios ni fechas: pon [precio] y [fecha]', 'f': True},
        {'t': 'No pongas mi teléfono: lo añado yo', 'f': True},
        {'t': 'Sin palabras en inglés'},
        {'t': 'Si te falta un dato, pregúntame'}]},
]

LECCION = {
    'id': 'la-formula',
    'modulo': 4,
    'num': '4.2',
    'titulo': 'La fórmula: quién eres, qué quieres, cómo lo quieres',
    'minutos': 30,
    'descripcion': 'Los 6 ingredientes de un buen prompt para conseguir con IA un cartel o un mensaje para tu negocio o tu asociación. Lección 4.2 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Inés tiene 44 años y una frutería en Zafra, cerca de la plaza Grande. Desde este mes lleva la compra a casa los martes y los jueves, porque muchas de sus clientas son mayores y no pueden cargar con las bolsas. Quiere avisarlas por WhatsApp y poner un cartel en el escaparate.</p>'
             '<p>Le escribe a un chat de IA: <q>Escribe un mensaje para la frutería.</q> Y le sale esto: «¡Descubre la frescura! 🍎🍌 En Frutas del Sol te ofrecemos los mejores productos de temporada con un 20 % de descuento. ¡Te esperamos!». Ni se llama Frutas del Sol, ni hace descuentos, ni dice una palabra del reparto. Inés lo borra con un resoplido.</p>'
             '<p>Su hija Alba, que estudia en el instituto, le dice: «Mamá, es como cuando encargas un ramo en la floristería: dices para quién es, para qué es, cuánto te quieres gastar y qué flores no quieres. Pues con la IA, igual». En esta lección vas a aprender esa fórmula, en seis ingredientes, y vas a conseguir tu propio cartel o mensaje.</p>',
             '<p>Inés tiene 44 años.</p>'
             '<p>Tiene una frutería en Zafra.</p>'
             '<p>Ahora lleva la compra a casa de sus clientas mayores.</p>'
             '<p>Quiere avisarlas por WhatsApp.</p>'
             '<p>Le escribe a la IA: <q>Escribe un mensaje para la frutería.</q></p>'
             '<p>La IA se inventa el nombre de la tienda y unos descuentos. No habla del reparto.</p>'
             '<p>Su hija Alba le dice: «Dile quién eres, qué quieres y cómo lo quieres».</p>'
             '<p>En esta lección vas a aprender a pedir bien. Y vas a hacer un cartel o un mensaje.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'la-formula-ingredientes', 'titulo': '¿Qué ingrediente es?',
                'intro': '<p>Este es el segundo intento de Inés, partido en trozos. Cada trozo es un ingrediente de un buen prompt. ¿Sabes cuál es cada uno? Colócalos: el primero ya está hecho. Después te explicamos la fórmula entera.</p>',
                'intro_f': '<p>Inés escribe otra vez a la IA. Ahora le cuenta más cosas.</p><p>Cada trozo es una pieza. ¿Qué pieza es?</p>',
                'categorias': [
                    {'id': 'rol', 't': 'Quién eres', 'd': 'Tu papel: tu negocio, tu cargo', 'p': 'Empieza diciendo quién eres.'},
                    {'id': 'tarea', 't': 'Qué quieres', 'd': 'La tarea, con un verbo', 'p': 'Un verbo claro: escribe, haz, resume.'},
                    {'id': 'contexto', 't': 'Para qué', 'd': 'Para qué es y qué pasa', 'p': 'Cuenta para qué y para quién es.'},
                    {'id': 'formato', 't': 'Formato', 'd': 'Largo, forma y dónde va', 'p': 'Di cuánto y dónde: WhatsApp, cartel, 3 líneas.'},
                    {'id': 'tono', 't': 'Tono', 'd': 'Cómo tiene que sonar', 'p': 'Cercano, serio, de usted, en lectura fácil.'},
                    {'id': 'limites', 't': 'Límites o ejemplo', 'd': 'Lo que no quieres, o un modelo', 'p': 'Lo que no quieres, o un ejemplo de lo que sí.'}],
                'items': [
                    {'t': 'Tengo una frutería en Zafra.', 'c': 'rol', 'f': True,
                     'x': 'Es quién eres. Así la IA sabe que habla una tendera de pueblo, no una cadena de supermercados.',
                     'xf': 'Es quién eres.'},
                    {'t': 'Escribe un mensaje para mis clientas.', 'c': 'tarea', 'f': True,
                     'x': 'Es la tarea: lo que quieres que haga, con un verbo claro («escribe»). Es el ingrediente más importante.',
                     'xf': 'Es qué quieres. Empieza con «escribe».'},
                    {'t': 'Es para avisar de que ahora llevamos la compra a casa los martes y los jueves.', 'tf': 'Es para avisar de que llevamos la compra a casa.', 'c': 'contexto', 'f': True,
                     'x': 'Es el para qué. Sin esto, la IA no sabía de qué iba el mensaje y se inventó unas ofertas.',
                     'xf': 'Es para qué lo quieres.'},
                    {'t': 'En menos de 60 palabras, para WhatsApp.', 'tf': 'Corto, para WhatsApp.', 'c': 'formato', 'f': True,
                     'x': 'Es el formato: cuánto tiene que ocupar y dónde va a ir. No es lo mismo un WhatsApp que un cartel o una carta.',
                     'xf': 'Es cómo lo quieres: corto y para WhatsApp.'},
                    {'t': 'De usted y con respeto, que muchas son mayores.', 'tf': 'De usted, que son mayores.', 'c': 'tono', 'f': True,
                     'x': 'Es el tono: cómo tiene que sonar. Para una clienta de ochenta años, «¡Descubre la frescura!» no pega.',
                     'xf': 'Es cómo tiene que sonar.'},
                    {'t': 'No te inventes precios ni descuentos.', 'tf': 'No te inventes precios.', 'c': 'limites', 'f': True,
                     'x': 'Es un límite: lo que no quieres. Así no vuelve a salir el «20 % de descuento».',
                     'xf': 'Es lo que no quieres.'},
                    {'t': 'Soy la vocal de la asociación de comerciantes.', 'c': 'rol',
                     'x': 'También es quién eres. Si el mensaje es de la asociación, dilo: cambia mucho el tono y lo que se puede prometer.'},
                    {'t': 'Haz el texto de un cartel para el escaparate.', 'c': ['tarea', 'formato'],
                     'x': 'Sobre todo es la tarea («haz el texto de un cartel»). Y de paso dice dónde va, que es formato. Un trozo puede llevar dos ingredientes.'},
                    {'t': 'Lo necesito porque muchas clientas no tienen coche y les cuesta cargar con las bolsas.', 'c': 'contexto',
                     'x': 'Es contexto: lo que está pasando. Con esto, la IA entiende por qué el reparto importa y lo cuenta mejor.'},
                    {'t': 'En tres líneas, que se lean desde la acera.', 'c': 'formato',
                     'x': 'Es formato: cuánto ocupa y cómo se va a ver. Para un cartel, cuanto menos texto, mejor.'},
                    {'t': 'En lectura fácil, con frases cortas.', 'c': 'tono',
                     'x': 'Es el tono y el público: así lo entiende todo el mundo, también quien lee con dificultad.'},
                    {'t': 'Te pongo un ejemplo de cómo hablo con ellas: «Buenos días, Encarna, ya tengo las cerezas del Jerte».', 'c': 'limites',
                     'x': 'Es un ejemplo, y un ejemplo vale más que mil explicaciones: la IA imita tu forma de hablar.'},
                    {'t': 'Sin emojis.', 'c': 'limites',
                     'x': 'Es un límite. A algunas personas los dibujitos les ayudan; a otras les estorban. Tú decides.'}],
                'reto': {'t': 'Ahora tú: escribe un trozo de prompt de tu negocio o tu asociación y di qué ingrediente es.', 'tf': 'Escribe quién eres tú.', 'ph': 'por ejemplo, soy la presidenta del AMPA del colegio'}}),
            ('info',
             '<h3>La idea clave: los 6 ingredientes</h3>'
             '<p>Un buen prompt se parece a un buen encargo. No hace falta que lleve todo, pero cuantos más [[ingredientes|Cada una de las partes de un buen prompt: quién eres, qué quieres, para qué, formato, tono y límites o ejemplo.]] tenga, menos tiene que imaginarse la IA:</p>'
             '<ol><li><b>Quién eres.</b> Tu [[rol|El papel desde el que hablas: dueña de una frutería, secretario de una asociación, madre de un alumno…]]: <q>Tengo una frutería en Zafra</q>, <q>Soy el tesorero de la peña</q>. La IA cambia su forma de contestar si sabe desde dónde le hablas.</li>'
             '<li><b>Qué quieres.</b> La tarea, con un verbo claro: escribe, resume, haz, explica, traduce, dame ideas. Es el más importante: sin él, la IA no sabe qué hacer.</li>'
             '<li><b>Para qué.</b> El contexto: para qué es, para quién, qué está pasando. <q>Es para avisar de que llevamos la compra a casa.</q></li>'
             '<li><b>Formato.</b> La forma y el tamaño: <q>en menos de 60 palabras</q>, <q>en 3 puntos</q>, <q>para WhatsApp</q>, <q>para un cartel</q>, <q>en una tabla</q>.</li>'
             '<li><b>Tono.</b> Cómo tiene que sonar y para quién: <q>cercano</q>, <q>formal</q>, <q>de usted</q>, <q>en lectura fácil</q>, <q>para personas mayores</q>.</li>'
             '<li><b>Límites o ejemplo.</b> Lo que no quieres (<q>no te inventes precios</q>, <q>sin palabras en inglés</q>) o un ejemplo de lo que sí. Así no se inventa cosas ni se va por las ramas.</li></ol>'
             '<p>Un truco para acordarte: <b>quién eres, qué quieres, cómo lo quieres</b>. Los tres primeros ingredientes son el «quién» y el «qué»; los tres últimos, el «cómo». Y otro: cuando no sepas un dato o prefieras ponerlo tú, pídele un hueco entre corchetes, como [precio], [fecha] o [teléfono]. Tus datos personales no tienen que pasar nunca por la IA.</p>',
             '<h3>La idea clave: 6 piezas</h3>'
             '<p>Lo que le escribes a la IA tiene 6 piezas:</p>'
             '<ol><li><b>Quién eres.</b> Por ejemplo: <q>Tengo una frutería.</q></li>'
             '<li><b>Qué quieres.</b> Por ejemplo: <q>Escribe un mensaje.</q></li>'
             '<li><b>Para qué.</b> Por ejemplo: <q>Para avisar del reparto.</q></li>'
             '<li><b>Cómo lo quieres.</b> Por ejemplo: <q>Corto, para WhatsApp.</q></li>'
             '<li><b>Cómo suena.</b> Por ejemplo: <q>De usted.</q></li>'
             '<li><b>Qué no quieres.</b> Por ejemplo: <q>No te inventes precios.</q></li></ol>'
             '<p>No hacen falta las 6 siempre.</p>'
             '<p>Lo más importante es decir qué quieres.</p>'
             '<p>No le des tu teléfono. Escribe [teléfono] y lo pones tú después.</p>'),
            ('dos',
             '<h3>Los que no pueden faltar</h3><ul class="lista-ok"><li><b>Qué quieres:</b> sin tarea, la IA va a ciegas.</li><li><b>Para qué:</b> sin contexto, rellena con lo típico.</li><li>Con estos dos ya sale algo útil la mayoría de las veces.</li><li>Ejemplo: <q>Escribe un mensaje para avisar a mis clientas de que llevamos la compra a casa.</q></li></ul>'
             '<h3>Los que lo dejan a tu medida</h3><ul class="lista-ok"><li><b>Quién eres:</b> para que hable como tu negocio o tu asociación.</li><li><b>Formato:</b> para que te quepa en un WhatsApp o en un cartel.</li><li><b>Tono:</b> para que suene como tú y lo entiendan tus clientes.</li><li><b>Límites o ejemplo:</b> para que no se invente nada ni meta lo que no quieres.</li></ul>',
             '<h3>Lo más importante</h3><ul class="lista-ok"><li>Qué quieres.</li><li>Para qué lo quieres.</li></ul>'
             '<h3>Para que quede mejor</h3><ul class="lista-ok"><li>Quién eres.</li><li>Cómo lo quieres.</li><li>Cómo suena.</li><li>Qué no quieres.</li></ul>'),
            ('info',
             '<h3>La plantilla para copiar</h3>'
             '<p>Si te quedas en blanco, rellena esta plantilla con lo tuyo:</p>'
             '<p><q>Soy… / Tengo… (quién eres). Escribe… / Haz… (qué quieres) para… (para qué). En… palabras, para… (formato). Con un tono… (tono). No… (límites).</q></p>'
             '<p>El segundo intento de Inés quedó así: <q>Tengo una frutería en Zafra. Escribe un mensaje para mis clientas de WhatsApp para avisar de que ahora llevamos la compra a casa los martes y los jueves. En menos de 60 palabras. De usted y con un tono cercano, que muchas son mayores. No te inventes precios ni descuentos, y no pongas emojis.</q> La respuesta ya la podía mandar… después de leerla con calma, claro.</p>',
             '<h3>Una plantilla</h3>'
             '<p>Copia esto y rellena los huecos:</p>'
             '<p><q>Soy… Escribe… Es para… Corto, para… Con un tono… No…</q></p>'
             '<p>Inés escribió: <q>Tengo una frutería. Escribe un mensaje para mis clientas. Es para avisar de que llevamos la compra a casa. Corto. De usted. No te inventes precios.</q></p>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'evaluador-prompts', 'id': 'la-formula-evaluador', 'titulo': 'Evaluador de prompts: el mensaje de Inés', 'galeria': GALERIA,
                'inicial': 'Escribe un mensaje para la frutería.',
                'intro': '<p>Este es el primer intento de Inés: solo enciende «Qué quieres». Complétalo con los otros cinco ingredientes, con tus palabras o con «Añadir», hasta pasar de 70. Después borra y prueba con un mensaje o un cartel tuyo.</p>'
                         '<p>Dos avisos. El primero: el evaluador solo busca ingredientes, no lee como una persona. Un prompt de 100 puntos no es «el prompt perfecto»: es un buen principio, y lo normal es que luego corrijas la respuesta. El segundo: si escribes un teléfono, un DNI o una cuenta, te avisará. Haz la prueba y fíjate en el aviso: eso es lo que no hay que escribir nunca.</p>',
                'intro_f': '<p>Esto es lo que escribió Inés al principio. Le faltan piezas.</p><p>Añade las piezas que faltan. Toca «Añadir» si quieres ayuda.</p>'}),
            ('lab', {
                'tipo': 'constructor-prompts', 'id': 'la-formula-constructor', 'titulo': 'Monta tu cartel o tu mensaje', 'pasos': CONSTRUCTOR_M4,
                'intro': '<p>Ahora, a por lo tuyo. Elige una opción en cada paso, o toca «Otro…» y escribe la tuya con los datos de tu negocio o tu asociación. El prompt se monta solo. Llévalo al evaluador de arriba para ver qué le falta, o cópialo directamente para la tarea.</p>',
                'intro_f': '<p>Elige una pieza en cada paso. Lo que le escribes a la IA se monta solo. Después, cópialo.</p>'}),
            ('tarea',
             '<h3>Tarea del módulo · 15 minutos: tu cartel o tu mensaje</h3>'
             '<p>Esta es la tarea del módulo 4: conseguir con IA un cartel o un mensaje de verdad para tu negocio o tu asociación. Elige algo que necesites de verdad esta semana o este mes: el horario de verano, una oferta, la reunión de la asociación, la fiesta del barrio, una actividad del club.</p>'
             '<ol><li>Monta tu prompt con los 6 ingredientes, en el constructor de arriba o a mano con la plantilla. Donde vaya un dato que prefieres poner tú, escribe un hueco: [fecha], [hora], [precio], [teléfono].</li>'
             '<li>Abre un chat de IA gratis (ChatGPT, Gemini, Claude o Copilot), pega tu prompt y envíalo.</li>'
             '<li>Lee la respuesta despacio. Marca lo que te sirve, lo que sobra y lo que se ha inventado.</li>'
             '<li><b>Si es un mensaje:</b> cópialo en WhatsApp, pero no lo mandes todavía. <b>Si es un cartel:</b> lleva el texto a una herramienta gratis de diseño, como Canva, o a un documento de Word o de Google Docs con letra grande. Si quieres un dibujo de fondo, pídeselo a una IA que crea imágenes (Copilot o Gemini lo hacen gratis), pero <b>sin texto dentro</b>: ya viste en la lección 2.2 que con las letras se equivocan. El texto lo pones tú encima.</li>'
             '<li>Guarda tu prompt y la primera respuesta: en la lección 4.3 vas a corregirla y a dejarla lista para usar.</li></ol>'
             '<p>Antes de mandar o colgar nada, rellena tú los huecos y comprueba fechas, horas y precios. Tu teléfono o la cuenta del banco de la asociación los escribes tú al final, nunca en el chat.</p>'
             '<p>Si no quieres usar ninguna IA todavía, escribe tu prompt en papel con los 6 ingredientes y pídele a alguien que haga el mensaje solo con lo que pone tu papel. Si le falta algo, es que a tu prompt también.</p>',
             '<h3>Tarea del módulo · 15 minutos</h3>'
             '<p>Vas a hacer un cartel o un mensaje para tu negocio o tu asociación.</p>'
             '<ol><li>Piensa qué necesitas. Por ejemplo: un aviso de horario.</li>'
             '<li>Monta lo que le escribes a la IA con las 6 piezas.</li>'
             '<li>Abre un chat de IA gratis. Pega lo que has escrito.</li>'
             '<li>Lee la respuesta. ¿Qué te sirve? ¿Qué se ha inventado?</li>'
             '<li>Guarda la respuesta. En la lección 4.3 la vas a mejorar.</li></ol>'
             '<p>No escribas tu teléfono ni tu DNI. Escribe [teléfono] y lo pones tú después.</p>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>La fórmula sirve para todo lo que le pidas a una IA, no solo para carteles:</p>'
             '<ul><li><b>En el trabajo:</b> guarda en las notas del móvil los prompts que te han funcionado, con huecos. El de la oferta de la semana, el del aviso de vacaciones, el de responder a una reseña. La próxima vez solo cambias los datos.</li>'
             '<li><b>En casa:</b> <q>Soy una madre con dos hijos de 8 y 11 años. Hazme un menú de cenas para la semana, sin pescado, en una tabla, con recetas sencillas de menos de 30 minutos.</q> Mismos ingredientes, otra vida.</li>'
             '<li><b>En el pueblo o la asociación:</b> para la convocatoria de la asamblea, el aviso de la excursión o el cartel de la fiesta, el «quién eres» es la asociación y el tono suele ser «sencillo, para todo el mundo». Si el texto es oficial, que lo revise la junta antes de mandarlo.</li></ul>',
             '<ul><li><b>En el trabajo:</b> guarda lo que le escribes a la IA cuando sale bien. Lo usas otra vez.</li>'
             '<li><b>En casa:</b> pide un menú. Di cuántos sois y qué no coméis.</li>'
             '<li><b>En el pueblo:</b> pide avisos para la asociación. La junta los revisa.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Enséñale a alguien de tu entorno tu prompt de la tarea y la respuesta que te ha dado la IA. Pregúntale: <b>¿qué ingrediente le añadirías?</b> A veces otra persona ve enseguida lo que a ti se te ha olvidado contar.</p>'
             '<p>Si quieres, mándanos por WhatsApp tu cartel o tu mensaje (sin datos personales) y lo comentamos.</p>',
             '<p>Enseña a una persona lo que le escribiste a la IA.</p><ul><li>Pregúntale qué le falta.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'la-formula-explica', 'titulo': 'Explícaselo a…', 'tema': 'cómo pedirle bien las cosas a una IA',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'La fórmula, en una frase', 'lf': 'Para pedir bien a la IA, dile…', 'ph': 'quién eres, qué quieres y cómo lo quieres'},
                    {'l': 'El ingrediente que más te ha ayudado', 'lf': 'Lo que más me ayuda es…', 'ph': 'decirle para qué es, porque así no se inventa cosas'},
                    {'l': 'Un cuidado', 'lf': 'Un cuidado', 'ph': 'los precios, las fechas y el teléfono los pones tú'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('¿Cuál es el ingrediente más importante de un prompt?',
                 [('Qué quieres que haga, con un verbo claro', True, False),
                  ('Que sea muy largo', False, False),
                  ('Que tenga palabras en inglés', False, True),
                  ('Que empiece con «por favor»', False, True)],
                 'Sin tarea, la IA no sabe qué hacer. Por eso el evaluador no pasa de 40 si no dices qué quieres.',
                 'Lo más importante es decir qué quieres.'),
                ('Inés escribe: «En menos de 60 palabras, para WhatsApp». ¿Qué ingrediente es?',
                 [('Formato: cuánto ocupa y dónde va', True, False),
                  ('Quién eres', False, False),
                  ('Tono', False, True),
                  ('Ninguno, eso no hace falta', False, True)],
                 'Es el formato. Le dice a la IA el tamaño y el sitio, para que no te escriba una carta cuando querías un mensaje.',
                 'Es cómo lo quieres: corto y para WhatsApp.'),
                ('En el cartel va el teléfono para encargos. ¿Qué haces?',
                 [('Le pido a la IA que ponga [teléfono] y lo escribo yo al final', True, False),
                  ('Le doy mi teléfono y mi DNI para que el cartel sea más oficial', False, False),
                  ('Le doy el número de la cuenta del banco por si alguien quiere pagar', False, True),
                  ('No pongo ningún teléfono nunca en ningún cartel', False, True)],
                 'El teléfono de tu negocio puede ir en el cartel, pero no hace falta que pase por la IA: pide un hueco y lo pones tú. DNI y cuentas, nunca.',
                 'Pide un hueco: [teléfono]. Tú lo escribes después.'),
            ]),
            ('texto',
             '<p><label for="reflexion-4-2"><b>Tu reflexión en una línea:</b> ¿qué ingrediente te olvidabas antes de esta lección, y qué cambia cuando lo pones?</label></p>'
             '<p><textarea id="reflexion-4-2" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-4-2-f"><b>Escribe una frase:</b> ¿qué cartel o qué mensaje quieres hacer con la IA?</label></p>'
             '<p><textarea id="reflexion-4-2-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('corregir-y-repreguntar', 'Corregir y repreguntar'), ('en-el-trabajo', 'En el trabajo y el negocio')],
}
