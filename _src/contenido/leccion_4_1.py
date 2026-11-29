# Lección 4.1 · Qué es un «prompt»
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].

LECCION = {
    'id': 'que-es-un-prompt',
    'modulo': 4,
    'num': '4.1',
    'titulo': 'Qué es un «prompt»',
    'minutos': 25,
    'descripcion': 'Qué es un prompt, por qué la IA a veces contesta cualquier cosa y qué tiene que saber para ayudarte de verdad. Lección 4.1 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Julián tiene 58 años y una panadería en Valencia del Mombuey, a un paso de Portugal. Los domingos hace pan de leña y roscas, y quiere que se entere todo el pueblo… y los de Barrancos, que también vienen a comprar.</p>'
             '<p>Su vecina Sole le ha enseñado un chat de IA en el móvil. Julián escribe, con dos dedos: <q>Haz un cartel de pan.</q> En un segundo le sale esto: «ARTISAN BAKERY · Pan recién horneado con amor · Croissants 1,20 € · Baguettes 0,90 €». Julián se queda mirando el móvil: «Pero si yo no hago cruasanes. Y esos precios, ¿de dónde los ha sacado?».</p>'
             '<p>Sole se ríe: «Es que no le has contado nada, Julián. No sabe que eres tú, ni que es en el pueblo, ni lo del pan de leña. Ha puesto lo que pondría cualquier panadería del mundo». En esta lección vas a ver qué es eso que le escribimos a la IA, el «prompt», y por qué a veces contesta cualquier cosa.</p>',
             '<p>Julián tiene 58 años.</p>'
             '<p>Tiene una panadería en Valencia del Mombuey.</p>'
             '<p>Los domingos hace pan de leña.</p>'
             '<p>Julián le escribe a la IA: <q>Haz un cartel de pan.</q></p>'
             '<p>La IA hace un cartel con palabras en inglés. Pone cruasanes y precios inventados.</p>'
             '<p>Julián no hace cruasanes.</p>'
             '<p>Su vecina Sole le dice: «La IA no sabe nada de ti. Tienes que contárselo».</p>'
             '<p>En esta lección vas a ver qué le escribes a la IA y por qué importa.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'que-es-un-prompt-sabe', 'titulo': '¿Qué sabe la IA de Julián?',
                'intro': '<p>Julián solo escribió <q>Haz un cartel de pan.</q> Con esas cinco palabras, ¿qué sabe la IA y qué se tiene que imaginar? Coloca cada dato en su sitio. Ojo: hay datos que no hace falta darle nunca.</p>',
                'intro_f': '<p>Julián escribió: <q>Haz un cartel de pan.</q></p><p>¿Qué sabe la IA? ¿Qué se imagina? ¿Qué no le das nunca?</p>',
                'categorias': [
                    {'id': 'sabe', 't': 'Lo sabe', 'd': 'Está en lo que escribió', 'p': 'Solo lo que le escribes o le dices.'},
                    {'id': 'imagina', 't': 'Se lo imagina', 'd': 'No lo dijo: lo rellena con lo más típico', 'p': 'Si importa, díselo tú: si no, se lo imagina.'},
                    {'id': 'nunca', 't': 'No se lo des nunca', 'd': 'No le hace falta para ayudarte', 'p': 'DNI, cuentas, claves y datos de otras personas, fuera.'}],
                'items': [
                    {'t': 'Que quiere un cartel', 'c': 'sabe', 'f': True,
                     'x': 'Lo dijo: «haz un cartel». Es lo único claro de su mensaje, junto con que va de pan.',
                     'xf': 'Lo sabe. Julián escribió «cartel».'},
                    {'t': 'Que el cartel va de pan', 'c': 'sabe', 'f': True,
                     'x': 'También lo dijo. El resto lo tiene que adivinar.',
                     'xf': 'Lo sabe. Julián escribió «pan».'},
                    {'t': 'Los precios del pan', 'tf': 'Los precios', 'c': 'imagina', 'f': True,
                     'x': 'No los dio, así que se los inventó: por eso salieron cruasanes a 1,20 €. Cuando no sepas un dato o prefieras ponerlo tú, pídele que deje un hueco: [precio].',
                     'xf': 'Se los imagina. Por eso salieron precios inventados.'},
                    {'t': 'Que los domingos hace pan de leña', 'tf': 'Que hay pan de leña los domingos', 'c': 'imagina', 'f': True,
                     'x': 'Es lo más importante del cartel y Julián no lo dijo. La IA no lee la mente: lo que no le cuentas, no existe para ella.',
                     'xf': 'No lo sabe. Julián no lo escribió.'},
                    {'t': 'El DNI de Julián', 'tf': 'El DNI', 'c': 'nunca', 'f': True,
                     'x': 'Para un cartel no hace ninguna falta. Tu DNI, tus cuentas y tus claves no se le dan a una IA nunca.',
                     'xf': 'Nunca. Tu DNI no se lo das a la IA.'},
                    {'t': 'Que la panadería está en Valencia del Mombuey, junto a Portugal', 'c': 'imagina',
                     'x': 'No lo sabe. Si se lo cuentas, a lo mejor te propone el cartel también en portugués para los vecinos de Barrancos.'},
                    {'t': 'Si el cartel va en la puerta o en WhatsApp', 'c': 'imagina',
                     'x': 'No es lo mismo un cartel para la puerta (pocas palabras y grandes) que un mensaje para el móvil. Si no se lo dices, elige ella.'},
                    {'t': 'Que muchos clientes son mayores', 'c': 'imagina',
                     'x': 'Saber para quién es cambia mucho la respuesta: frases más cortas, letra más grande, nada de palabras raras.'},
                    {'t': 'Que Julián no quiere palabras en inglés', 'c': 'imagina',
                     'x': 'Como no lo dijo, la IA puso «artisan bakery», que suena a ciudad. Lo que no quieres también se le dice.'},
                    {'t': 'El nombre de la panadería', 'c': 'imagina',
                     'x': 'No lo dijo. Si la IA pone uno, se lo ha inventado. El nombre de tu negocio sí se lo puedes dar: es público, como el que está en tu puerta.'},
                    {'t': 'La clave de la tarjeta con la que cobra', 'c': 'nunca',
                     'x': 'Ninguna IA necesita tus claves. Si alguna vez te las pide, desconfía y cierra.'},
                    {'t': 'El teléfono del móvil de su hija', 'c': 'nunca',
                     'x': 'Los datos de otras personas no son tuyos para darlos. Si el cartel lleva un teléfono para encargos, escribe [teléfono] y lo pones tú al final.'}],
                'reto': {'t': 'Ahora tú: ¿qué dato de tu negocio, tu casa o tu asociación tendría que saber la IA para ayudarte?', 'tf': '¿Qué tiene que saber la IA de ti?', 'ph': 'por ejemplo, que la peluquería cierra los lunes'}}),
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Un [[prompt|Lo que le escribes o le dices a una IA para pedirle algo. Es una palabra inglesa: en español sería «petición» o «indicación».]] es lo que le escribes (o le dices con la voz) a una IA para pedirle algo. La palabra viene del inglés, pero no tiene misterio: es tu mensaje. «Haz un cartel de pan» es un prompt. Y también lo es un párrafo entero contándole tu negocio, tus clientes y lo que necesitas.</p>'
             '<p>Recuerda lo que viste en la lección 1.1: la IA calcula qué palabras encajan mejor detrás de las tuyas. Si le das muy poco, rellena los huecos con lo más típico, lo que pondría «cualquier panadería del mundo». Por eso a veces contesta cualquier cosa: no es que no te entienda, es que tiene que imaginarse casi todo. La respuesta sale [[genérica|Que vale para cualquiera y no tiene nada tuyo: ni tu pueblo, ni tu negocio, ni tu forma de hablar.]], y a veces con datos inventados.</p>'
             '<p>La solución no es buscar palabras mágicas ni escribir en inglés. Es darle [[contexto|Lo que rodea a tu petición: quién eres, para qué lo quieres, para quién es, qué está pasando.]]: lo que le contarías a una persona que te va a ayudar y que no te conoce de nada. Y algo muy importante: no existe el prompt perfecto. Un prompt es el principio de una conversación. Si la respuesta no te convence, se lo dices y lo cambia. Lo verás en la lección 4.3.</p>',
             '<h3>La idea clave</h3>'
             '<p>Le escribes algo a la IA. Eso se llama «prompt».</p>'
             '<p>Es lo que le escribes a la IA. O lo que le dices con la voz.</p>'
             '<p>La IA solo sabe lo que tú le cuentas.</p>'
             '<p>Si le cuentas poco, se imagina el resto.</p>'
             '<p>Por eso a veces contesta cualquier cosa.</p>'
             '<p>Cuéntale lo importante. Como a una persona que no te conoce.</p>'
             '<p>Si no te gusta la respuesta, se lo dices. Y la IA la cambia.</p>'),
            ('dos',
             '<h3>Un prompt con poco</h3><ul><li><q>Haz un cartel de pan.</q></li><li>La IA no sabe quién eres, ni dónde, ni para quién.</li><li>Rellena con lo típico: cruasanes, «artisan bakery», precios inventados.</li><li>Te sirve para cualquier panadería… menos para la tuya.</li></ul>'
             '<h3>Un prompt con contexto</h3><ul class="lista-ok"><li><q>Tengo una panadería en Valencia del Mombuey. Escribe el texto de un cartel para la puerta para avisar de que los domingos hay pan de leña y roscas. En 4 líneas, en español y en portugués. Sin palabras en inglés y sin precios.</q></li><li>La IA sabe quién eres, qué quieres y cómo lo quieres.</li><li>No tiene que inventarse nada.</li><li>Te sale algo tuyo, que puedes colgar después de revisarlo.</li></ul>',
             '<h3>Con poco</h3><ul><li><q>Haz un cartel de pan.</q></li><li>La IA no sabe nada de ti.</li><li>Se inventa cosas.</li></ul>'
             '<h3>Con lo importante</h3><ul class="lista-ok"><li><q>Tengo una panadería. Haz un cartel para la puerta. Los domingos hay pan de leña. Sin precios.</q></li><li>La IA sabe lo que quieres.</li><li>No se inventa cosas.</li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'evaluador-prompts', 'id': 'que-es-un-prompt-evaluador', 'titulo': 'Arregla el prompt de Julián', 'modo': 'corto',
                'inicial': 'Haz un cartel de pan.',
                'intro': '<p>Este es el prompt de Julián. Fíjate en que solo se enciende un ingrediente: «Qué quieres». Añádele lo que le faltaba (que es una panadería de pueblo, que es para anunciar el pan de leña del domingo, que va en la puerta, que no quiere precios inventados…) y mira cómo sube la puntuación. Escríbelo con tus palabras o toca «Añadir».</p>'
                         '<p>Haz una prueba más: escribe un teléfono inventado, como si fuera el de encargos. Verás que el evaluador te avisa. En un cartel de verdad, pon <q>[teléfono]</q> y escríbelo tú al final: la IA no lo necesita.</p>',
                'intro_f': '<p>Esto es lo que escribió Julián. Le faltan cosas.</p><p>Añade lo que falta. Toca «Añadir» si quieres ayuda.</p>'}),
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'que-es-un-prompt-mitos', 'titulo': 'Lo que se dice de los prompts',
                'intro': '<p>Sobre los prompts se oye de todo: que hay que saber trucos, que hay que escribirlos en inglés, que si sale mal es que la IA no vale… ¿Qué hay de verdad? Una carta cada vez.</p>',
                'intro_f': '<p>Lee cada frase. ¿Es verdad o es mentira?</p>',
                'etiquetas': {'si': 'Verdad', 'no': 'Mito', 'fsi': 'es verdad', 'fno': 'es mentira'},
                'cartas': [
                    {'t': 'Un prompt es lo que le escribes o le dices a una IA para pedirle algo.', 'tf': 'Un prompt es lo que le escribes a la IA.', 'v': True, 'f': True,
                     'x': 'Así de sencillo. Un mensaje corto o uno largo: los dos son prompts.',
                     'xf': 'Es verdad. Es lo que le escribes a la IA.'},
                    {'t': 'Para que la IA te entienda hay que escribirle en inglés o con palabras técnicas.', 'tf': 'Hay que escribirle en inglés.', 'v': False, 'f': True,
                     'x': 'Los chats de IA entienden muy bien el español, también el de tu pueblo. Escríbele como hablas.',
                     'xf': 'Es mentira. Escríbele en español, como tú hablas.'},
                    {'t': 'Si no le dices algo importante, la IA se lo imagina.', 'tf': 'Si no le cuentas algo, la IA se lo imagina.', 'v': True, 'f': True,
                     'x': 'Rellena los huecos con lo más típico. Por eso a Julián le salieron cruasanes y precios inventados.',
                     'xf': 'Es verdad. Por eso se inventa cosas.'},
                    {'t': 'Un chat de IA sabe quién eres, dónde vives y cómo es tu negocio.', 'tf': 'La IA sabe quién eres.', 'v': False, 'f': True,
                     'x': 'En una conversación nueva no sabe de ti más de lo que le cuentas. Algunas aplicaciones guardan cosas de chats anteriores si tienes activada la memoria, pero aun así, lo importante cuéntaselo.',
                     'xf': 'Es mentira. La IA solo sabe lo que le cuentas.'},
                    {'t': 'Si la primera respuesta es mala, es que la IA no sirve para eso.', 'tf': 'Si la primera respuesta es mala, la IA no sirve.', 'v': False, 'f': True,
                     'x': 'Casi nunca sale bien a la primera, ni con personas. Le dices qué cambiar y lo cambia. Eso es conversar con la IA, y lo practicarás en la lección 4.3.',
                     'xf': 'Es mentira. Le dices qué cambiar. Y la IA lo cambia.'},
                    {'t': 'Cuanto más largo es el prompt, mejor es siempre la respuesta.', 'v': False,
                     'x': 'Lo que importa es que esté lo necesario: quién eres, qué quieres, para qué y cómo. Un texto larguísimo y liado también confunde.'},
                    {'t': 'También le puedes hablar con la voz o enseñarle una foto y preguntarle por ella.', 'v': True,
                     'x': 'Muchos chats tienen un botón de micrófono y otro para subir fotos. Lo que dices o la foto que subes también es parte del prompt. Cuidado con lo que sale en la foto.'},
                    {'t': 'Si escribes el mismo prompt dos veces, te sale exactamente la misma respuesta.', 'v': False,
                     'x': 'Normalmente cambia un poco cada vez, porque la IA elige entre varias palabras probables. Por eso puedes pedirle «dame otra versión».'},
                    {'t': 'Para que te ayude con el cartel de tu negocio tienes que darle tu DNI y tu teléfono.', 'v': False,
                     'x': 'No le hacen ninguna falta. Si el cartel lleva un teléfono, pon [teléfono] y escríbelo tú al final.'},
                ]}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<p>Vas a ver con tus ojos la diferencia entre pedir con poco y pedir con contexto:</p>'
             '<ol><li>Abre un chat de IA gratis: ChatGPT, Gemini, Claude o Copilot. No hace falta pagar nada.</li>'
             '<li>Escribe algo muy corto sobre tu negocio, tu casa o tu asociación, como Julián: <q>Haz un cartel de fruta</q>, <q>Escribe un aviso para los socios</q> o <q>Haz un mensaje de la peluquería</q>. Lee la respuesta y subraya mentalmente todo lo que se ha inventado.</li>'
             '<li>Abre una conversación nueva (busca el botón «Nuevo chat» o el lápiz) y pide lo mismo, pero contándole lo que le contarías a una persona: quién eres, para qué es, dónde va a ir y qué no quieres. Por ejemplo: <q>Tengo una frutería en el pueblo. Escribe el texto de un cartel para la puerta para avisar de que el jueves llegan las cerezas del Jerte. En 3 líneas. No pongas precios.</q></li>'
             '<li>Compara las dos respuestas. ¿Cuál podrías colgar mañana? ¿Qué datos tendrías que revisar en las dos?</li></ol>'
             '<p>No pongas tu teléfono, tu dirección ni tu DNI: para practicar no hacen falta. Donde iría un dato, escribe [teléfono] o [dirección] y lo rellenas tú.</p>'
             '<p>Si no quieres usar ninguna IA todavía, haz el paso 3 en papel: escribe lo que le pedirías y dáselo a alguien de tu casa. Pídele que haga el cartel solo con lo que pone en tu papel. Verás qué tiene que imaginarse.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Abre un chat de IA gratis. Por ejemplo: ChatGPT o Gemini.</li>'
             '<li>Escribe algo corto. Por ejemplo: <q>Haz un cartel de fruta.</q></li>'
             '<li>Lee lo que contesta. ¿Qué se ha inventado?</li>'
             '<li>Abre un chat nuevo.</li>'
             '<li>Ahora cuéntale más: <q>Tengo una frutería. Haz un cartel para la puerta. El jueves llegan las cerezas. Sin precios.</q></li>'
             '<li>Compara las dos respuestas.</li></ol>'
             '<p>No escribas tu teléfono ni tu DNI.</p>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Saber qué es un prompt te cambia la forma de pedir, en cualquier sitio:</p>'
             '<ul><li><b>En el trabajo:</b> antes de pedirle un cartel, un aviso o una oferta, piensa qué le contarías a un empleado nuevo que no conoce tu negocio. Eso mismo es lo que necesita la IA. Los precios, los horarios y los teléfonos, mejor ponlos tú.</li>'
             '<li><b>En casa:</b> si le pides una receta, dile qué tienes en la nevera, para cuántos es y si alguien no puede comer algo. Si le preguntas por una carta del ayuntamiento, copia solo el párrafo que no entiendes, sin tu nombre ni tu dirección.</li>'
             '<li><b>En el pueblo o la asociación:</b> la IA no sabe cuándo son las fiestas, cómo se llama vuestra asociación ni que la mitad de los socios no usan el correo. Cuéntaselo y te ahorrará el trabajo de rehacerlo todo.</li></ul>',
             '<ul><li><b>En el trabajo:</b> cuéntale a la IA lo que le contarías a un empleado nuevo.</li>'
             '<li><b>En casa:</b> para una receta, dile qué tienes en la nevera.</li>'
             '<li><b>En el pueblo:</b> la IA no conoce tu pueblo. Tú le cuentas lo importante.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Enséñale a alguien de tu entorno las dos respuestas de la tarea: la del prompt corto y la del prompt con contexto. Pregúntale cuál colgaría. Y cuéntale el truco de Sole: <b>la IA solo sabe lo que tú le cuentas</b>.</p>'
             '<p>Si quieres, mándanos por WhatsApp tus dos prompts, el corto y el largo, y te decimos qué le añadiríamos.</p>',
             '<p>Enseña a una persona tus dos respuestas.</p><ul><li>Cuéntale que la IA solo sabe lo que le escribes.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'que-es-un-prompt-explica', 'titulo': 'Explícaselo a…', 'tema': 'qué es un prompt',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Qué es un prompt, en una frase', 'lf': 'Lo que le escribes a la IA es…', 'ph': 'lo que le escribes o le dices a la IA para pedirle algo'},
                    {'l': 'Por qué a veces contesta cualquier cosa', 'lf': 'A veces contesta cualquier cosa porque…', 'ph': 'porque si no le cuentas lo importante, se lo imagina'},
                    {'l': 'Un consejo', 'lf': 'Un consejo', 'ph': 'cuéntale lo que le contarías a alguien que no te conoce, pero sin tu DNI ni tus claves'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('¿Qué es un «prompt»?',
                 [('Lo que le escribes o le dices a una IA para pedirle algo', True, False),
                  ('Un programa especial que hay que instalar en el móvil', False, False),
                  ('Una contraseña para entrar en la IA', False, True),
                  ('La respuesta que te da la IA', False, True)],
                 'Es tu mensaje a la IA: lo que escribes o dices para pedirle algo. Puede ser una frase o un párrafo.',
                 'Es lo que le escribes a la IA.'),
                ('Julián escribió «Haz un cartel de pan» y le salieron cruasanes y precios inventados. ¿Por qué?',
                 [('Porque le contó tan poco que la IA rellenó los huecos con lo más típico', True, False),
                  ('Porque la IA no entiende el español', False, False),
                  ('Porque la IA quería engañarle', False, True),
                  ('Porque los chats gratis siempre contestan mal', False, True)],
                 'La IA no sabía nada de su panadería, así que puso lo que pondría cualquier panadería. Con más contexto, no tiene que imaginar.',
                 'Julián le contó muy poco. La IA se imaginó el resto.'),
                ('¿Qué NO hace falta darle nunca a una IA para que te haga un cartel?',
                 [('Tu DNI, tus claves o los números de tu cuenta', True, False),
                  ('Para qué es el cartel y dónde lo vas a poner', False, False),
                  ('Qué tipo de negocio tienes', False, True),
                  ('Si lo quieres corto o largo', False, True)],
                 'El contexto de tu negocio ayuda mucho; tus datos personales, nada. Si el cartel lleva un teléfono, pon [teléfono] y escríbelo tú.',
                 'Tu DNI y tus claves no se los das nunca.'),
            ]),
            ('texto',
             '<p><label for="reflexion-4-1"><b>Tu reflexión en una línea:</b> piensa en algo que le pedirías a una IA esta semana. ¿Qué tendría que saber de ti para no contestarte «cualquier cosa»?</label></p>'
             '<p><textarea id="reflexion-4-1" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-4-1-f"><b>Escribe una frase:</b> ¿qué le contarías a la IA de ti?</label></p>'
             '<p><textarea id="reflexion-4-1-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('ia-que-conversa', 'IA que conversa'), ('la-formula', 'La fórmula: quién eres, qué quieres, cómo lo quieres')],
}
