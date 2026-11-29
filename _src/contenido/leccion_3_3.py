# Lección 3.3 · Voz
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Datos comprobados el 29/11/2026: modo de voz limitado en ChatGPT gratis y Gemini Live incluido en
# el plan sin coste de Gemini; estafas con voz clonada documentadas por INCIBE (Línea de Ayuda en
# Ciberseguridad 017) y por la Policía, que recomienda una palabra clave familiar.

LECCION = {
    'id': 'voz',
    'modulo': 3,
    'num': '3.3',
    'titulo': 'Voz',
    'minutos': 25,
    'descripcion': 'La IA de voz: dictar, que el móvil te lea en voz alta, hablar con un chat de IA y cómo protegerte de la clonación de voz y las estafas por llamada. Lección 3.3 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Eusebio tiene 73 años y fue guarda forestal en la sierra de Jerez de los Caballeros toda su vida. Desde que tiene cataratas le cuesta leer la letra pequeña del móvil. Su nieta Alba le ha enseñado dos trucos: hablarle al teclado para escribir los mensajes y pedirle al móvil que le lea en voz alta las cartas del ayuntamiento. «Esto es una bendición», dice.</p>'
             '<p>Un martes por la mañana le llega un audio de WhatsApp desde un número desconocido. Es la voz de su nieto Álvaro, que estudia en Cáceres: «Abuelo, he tenido un golpe con el coche, estoy bien pero necesito 600 euros ya, no se lo digas a mamá, te paso un número de cuenta». La voz es la suya, hasta con su forma de decir «abuelo».</p>'
             '<p>Eusebio se queda frío. Pero algo no le cuadra: Álvaro nunca le pide nada, y menos a escondidas. En esta lección vas a ver todo lo bueno que hace la IA de voz… y cómo no caer en su lado oscuro.</p>',
             '<p>Eusebio tiene 73 años. No ve bien la letra pequeña.</p>'
             '<p>Su nieta le enseña a hablarle al móvil.</p>'
             '<p>El móvil escribe lo que él dice. Y le lee las cartas.</p>'
             '<p>Un día le llega un audio. Es la voz de su nieto.</p>'
             '<p>El nieto le pide 600 euros. Pero algo no le cuadra.</p>'
             '<p>En esta lección vas a ver lo bueno y lo malo de la IA de voz.</p>'),
        ]),
        ('Descubre', [
            ('info',
             '<h3>La idea clave</h3>'
             '<p>La IA de voz hace cuatro cosas distintas, y conviene no mezclarlas:</p>'
             '<ul><li><b>Tu voz a texto</b>: el [[dictado|Hablas y el móvil escribe lo que dices.]] del teclado, la [[transcripción|Pasar a texto lo que se dice en un audio o una grabación.]] de los audios de WhatsApp o los subtítulos automáticos de un vídeo.</li>'
             '<li><b>Texto a voz</b>: el móvil o el ordenador te lee en voz alta un texto, una web o una carta. Es una gran ayuda si ves poco, si te cuesta leer o si vas conduciendo.</li>'
             '<li><b>Conversar con la voz</b>: casi todos los chats de IA tienen ya un botón para hablar y que te contesten hablando, como una llamada. En la versión gratis suele tener un límite.</li>'
             '<li><b>Imitar una voz</b>: es la [[clonación de voz|Usar IA para copiar la voz de una persona real con una grabación suya. Luego la máquina dice lo que quieras con esa voz.]]. Con una grabación corta de alguien, la IA puede decir cualquier cosa con su voz.</li></ul>'
             '<p>Las tres primeras son de lo más útil que hay para la vida diaria y la accesibilidad. La cuarta tiene usos buenos (por ejemplo, guardar tu voz si vas a perder el habla por una enfermedad), pero también la usan los estafadores para el [[vishing|Estafa por llamada o por audio: alguien se hace pasar por un familiar, el banco o una empresa para sacarte dinero o datos.]]: llamadas o audios con la voz de un familiar pidiendo dinero con prisas.</p>',
             '<h3>La idea clave</h3>'
             '<p>La IA de voz hace 4 cosas.</p>'
             '<p>1. Escribe lo que tú dices.</p>'
             '<p>2. Lee en voz alta un texto.</p>'
             '<p>3. Habla contigo, como en una llamada.</p>'
             '<p>4. Copia la voz de una persona.</p>'
             '<p>Las 3 primeras ayudan mucho.</p>'
             '<p>La cuarta la usan algunas personas para engañar.</p>'),
            ('lab', {
                'tipo': 'clasifica', 'id': 'voz-que-hace', 'titulo': '¿Qué hace la IA de voz aquí?',
                'intro': '<p>Coloca cada situación en su sitio: ¿la IA pasa tu voz a texto, lee un texto en voz alta, conversa contigo o imita la voz de alguien? La primera ya está hecha.</p>',
                'intro_f': '<p>¿Qué hace la IA en cada caso? ¿Escribe, lee, habla contigo o copia una voz?</p>',
                'categorias': [
                    {'id': 'dictar', 't': 'Tu voz a texto', 'tf': 'Escribe lo que dices', 'd': 'Dictado y transcripción', 'p': 'Léelo antes de enviar: a veces entiende una palabra por otra.'},
                    {'id': 'leer', 't': 'Texto a voz', 'tf': 'Lee en voz alta', 'd': 'Te lo lee en voz alta', 'p': 'Búscalo en los ajustes de accesibilidad del móvil.'},
                    {'id': 'hablar', 't': 'Conversa contigo', 'tf': 'Habla contigo', 'd': 'Un chat de IA con voz', 'p': 'Igual que por escrito: no le cuentes datos personales y comprueba lo importante.'},
                    {'id': 'imitar', 't': 'Imita una voz', 'tf': 'Copia una voz', 'd': 'Clonación de voz', 'p': 'Solo con la voz propia o con permiso. Ante una voz conocida pidiendo dinero, cuelga y llama tú.'}],
                'items': [
                    {'t': 'Eusebio le habla al teclado y el mensaje se escribe solo', 'tf': 'Hablas y el móvil escribe', 'c': 'dictar', 'f': True,
                     'x': 'El micrófono del teclado convierte tu voz en texto. Antes de enviar, léelo (o que te lo lea).', 'xf': 'Escribe lo que dices.'},
                    {'t': 'El móvil le lee en voz alta la carta del ayuntamiento', 'tf': 'El móvil te lee una carta', 'c': 'leer', 'f': True,
                     'x': 'Es texto a voz. Ayuda muchísimo si ves poco o te cuesta leer.', 'xf': 'Lee en voz alta.'},
                    {'t': 'Preguntarle en voz alta a un chat de IA qué hacer con los tomates de la huerta y que te conteste hablando', 'tf': 'Hablar con un chat de IA', 'c': 'hablar', 'f': True,
                     'x': 'Es un chat de IA con modo de voz: conversas como en una llamada.', 'xf': 'Habla contigo.'},
                    {'t': 'Un audio con la voz de su nieto que en realidad no grabó su nieto', 'tf': 'Un audio falso con la voz del nieto', 'c': 'imitar', 'f': True,
                     'x': 'Es una voz clonada. Con unos segundos de grabación de un vídeo o un audio, se puede imitar a cualquiera.', 'xf': 'Copia una voz. Puede ser una estafa.'},
                    {'t': 'Leer en texto un audio de cinco minutos de la vecina', 'tf': 'Leer un audio largo', 'c': 'dictar', 'f': True,
                     'x': 'WhatsApp puede transcribir los audios si lo activas en sus ajustes. Es tu voz (o la de otro) a texto.', 'xf': 'Pasa el audio a texto.'},
                    {'t': 'Los subtítulos que salen solos en un vídeo del móvil', 'c': 'dictar',
                     'x': 'El móvil escucha y escribe lo que se dice: voz a texto. Muy útil si oyes poco.'},
                    {'t': 'El bando del pueblo leído con una voz artificial en el altavoz', 'c': 'leer',
                     'x': 'Un texto convertido en voz. Si la voz imita a alguien real, debería ser con su permiso.'},
                    {'t': 'Practicar portugués hablando con un chat de IA antes de ir a Barrancos', 'c': 'hablar',
                     'x': 'Es uno de los mejores usos del modo de voz: practicar un idioma sin vergüenza.'},
                    {'t': 'Una persona con ELA guarda su voz para que el móvil hable por ella en el futuro', 'c': 'imitar',
                     'x': 'Es clonar una voz, pero la propia y para algo bueno: seguir hablando con su voz cuando la enfermedad avance.'},
                    {'t': 'Una llamada del «director de tu banco» con una voz perfecta pidiéndote un código', 'c': 'imitar',
                     'x': 'Puede ser una voz generada por IA. Tu banco nunca te pide códigos por teléfono. Cuelga y llama tú al número de tu tarjeta.'}],
                'reto': {'t': 'Ahora tú: ¿para qué te vendría bien a ti la IA de voz?', 'tf': '¿Para qué usarías tú la voz?', 'ph': 'por ejemplo, que el móvil me lea las recetas mientras cocino'}}),
            ('dos',
             '<h3>Lo bueno</h3><ul class="lista-ok"><li>Escribir sin teclear: mensajes, la lista de la compra, una nota.</li><li>Que te lean en voz alta cartas, webs o el periódico.</li><li>Leer en texto un audio largo que no puedes escuchar ahora.</li><li>Subtítulos automáticos si oyes poco.</li><li>Practicar un idioma o preguntar con las manos ocupadas.</li></ul>'
             '<h3>Lo que conviene cuidar</h3><ul><li>Una voz conocida ya no es prueba de nada: se puede imitar.</li><li>Si un audio o una llamada pide dinero, códigos o secreto, cuelga y llama tú al número de siempre.</li><li>Acordad en familia una palabra clave para las emergencias.</li><li>No clones la voz de nadie sin su permiso.</li><li>Ojo con lo que dices cerca de un asistente con el micrófono abierto.</li></ul>',
             '<h3>Lo bueno</h3><ul class="lista-ok"><li>Escribir hablando.</li><li>Que el móvil te lea.</li><li>Subtítulos si oyes poco.</li></ul>'
             '<h3>Ten cuidado</h3><ul><li>Una voz se puede copiar.</li><li>Si te piden dinero, cuelga y llama tú.</li><li>Ten una palabra clave con tu familia.</li></ul>'),
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'voz-clonada-mitos', 'titulo': 'Voces clonadas: ¿verdad o mito?',
                'intro': '<p>Con la clonación de voz hay mucho miedo y también mucha confianza de más. ¿Qué es verdad?</p>',
                'intro_f': '<p>Lee cada frase. ¿Es verdad o es un mito?</p>',
                'cartas': [
                    {'t': 'Si reconozco la voz de mi hijo, seguro que es él.', 'tf': 'Si conozco la voz, es mi hijo seguro.', 'v': False, 'f': True,
                     'x': 'Una voz se puede imitar con unos segundos de grabación sacada de un vídeo o un audio. Comprueba siempre llamando tú.', 'xf': 'Es un mito. La voz se puede copiar.'},
                    {'t': 'Una palabra clave que solo sepa la familia ayuda a descubrir una llamada falsa.', 'tf': 'Una palabra secreta de la familia ayuda.', 'v': True, 'f': True,
                     'x': 'Es un consejo de la Policía: si alguien dice ser tu familiar y no sabe la palabra, cuelga.', 'xf': 'Es verdad. Si no sabe la palabra, cuelga.'},
                    {'t': 'Lo más seguro es colgar y llamar yo al número de siempre.', 'v': True, 'f': True,
                     'x': 'Así hablas con la persona de verdad. Nunca devuelvas la llamada al número que te ha llamado.', 'xf': 'Es verdad. Llama tú al número de siempre.'},
                    {'t': 'Para clonar una voz hacen falta horas de grabación.', 'v': False, 'f': True,
                     'x': 'Hoy bastan unos segundos para una imitación que engaña por teléfono, sobre todo si la persona está nerviosa.', 'xf': 'Es un mito. Bastan unos segundos.'},
                    {'t': 'Las prisas y el «no se lo digas a nadie» son señales de estafa.', 'v': True,
                     'x': 'Quieren que no pienses ni preguntes. Una emergencia de verdad aguanta una llamada de comprobación.'},
                    {'t': 'Si me han estafado, ya no se puede hacer nada.', 'v': False,
                     'x': 'Llama enseguida a tu banco para intentar parar el pago, denuncia en la Policía o la Guardia Civil y pide ayuda gratis en el 017 de INCIBE.'},
                ]}),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'ensena-a-la-maquina', 'id': 'voz-llamadas', 'titulo': 'Enséñale a detectar llamadas y audios sospechosos',
                'intro': '<p>Estos son mensajes de llamadas y audios, ya pasados a texto. Etiquétalos como «sospechoso» o «de fiar» y mira qué aprende la máquina: en qué palabras se fija. Después, ponla a prueba con mensajes nuevos.</p>',
                'intro_f': '<p>Lee lo que dice cada llamada o audio. ¿Es sospechoso o es de fiar? La máquina aprende de ti.</p>',
                'clases': [{'id': 'sospechoso', 't': 'Sospechoso'}, {'id': 'fiar', 't': 'De fiar'}],
                'ejemplos': [
                    {'t': 'Abuelo, he tenido un accidente, necesito dinero urgente, no se lo digas a mamá.', 'c': 'sospechoso', 'f': True,
                     'x': 'pide dinero urgente y que guardes el secreto. Cuelga y llama tú a tu nieto.', 'xf': 'pide dinero urgente y secreto.'},
                    {'t': 'Abuelo, el domingo voy a comer a tu casa. ¿Hago yo el postre?', 'c': 'fiar', 'f': True,
                     'x': 'es un plan de familia, sin dinero ni prisas.', 'xf': 'es un plan de familia.'},
                    {'t': 'Le llamo de su banco. Hay un cargo raro. Dígame el código que le llega por SMS urgente.', 'c': 'sospechoso', 'f': True,
                     'x': 'tu banco nunca te pide códigos por teléfono. Cuelga y llama al número de tu tarjeta.', 'xf': 'pide un código del banco.'},
                    {'t': 'Le llamo del centro de salud para recordarle la cita del jueves. Si no puede venir, llame al centro.', 'c': 'fiar', 'f': True,
                     'x': 'te recuerda una cita y te dice que llames tú. No pide nada.', 'xf': 'recuerda una cita.'},
                    {'t': 'Mamá, este es mi número nuevo, hazme un bizum urgente que no puedo hablar.', 'c': 'sospechoso', 'f': True,
                     'x': 'número nuevo, dinero y prisas: las tres señales juntas.', 'xf': 'pide dinero con un número nuevo.'},
                    {'t': 'Mamá, ya he llegado a Cáceres. Te llamo luego cuando cene.', 'c': 'fiar', 'f': True,
                     'x': 'es un aviso normal. No pide nada.', 'xf': 'es un aviso normal.'},
                    {'t': 'Soy el técnico de la luz, necesito que me pase ahora los datos de su cuenta o le cortamos el suministro.', 'c': 'sospechoso',
                     'x': 'amenaza con cortarte algo para que des tus datos con prisas.'},
                    {'t': 'Vecino, te he dejado el pan en la puerta. Ya me lo pagas el sábado.', 'c': 'fiar',
                     'x': 'es un favor de vecino, sin enlaces, sin cuentas y sin prisas.'},
                ],
                'pruebas': [
                    {'t': 'Abuela, necesito dinero urgente, no se lo digas a nadie, te paso una cuenta.', 'c': 'sospechoso', 'f': True},
                    {'t': 'Abuelo, el domingo voy a tu casa con mamá.', 'c': 'fiar', 'f': True},
                    {'t': 'Le llamo de su banco, dígame el código urgente.', 'c': 'sospechoso', 'f': True},
                    {'t': 'Le recordamos su cita en el centro de salud el lunes.', 'c': 'fiar'},
                    {'t': 'Papá, número nuevo, bizum urgente, luego te explico.', 'c': 'sospechoso'},
                ]}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<ol><li><b>Dicta:</b> abre WhatsApp, toca el micrófono del teclado (no el de los audios) y di despacio: <q>Mañana compro el pan y la fruta, coma, y paso a por la abuela, punto.</q> ¿Lo ha escrito bien? ¿Ha puesto la coma y el punto?</li>'
             '<li><b>Que te lea:</b> busca en los ajustes del móvil la parte de <i>Accesibilidad</i> y mira si tiene una opción para leer la pantalla en voz alta (en Android suele llamarse «Seleccionar para pronunciar» o «Leer en voz alta»; en iPhone, «Contenido leído»). Actívala y pruébala con un mensaje.</li>'
             '<li><b>Conversa:</b> si tienes un chat de IA, toca el botón de voz o del micrófono y pregúntale en voz alta: <q>¿Qué puedo cocinar hoy con patatas, huevos y pimientos?</q> Escucha cómo contesta. Para comparar, como en la tarea del módulo, hazle la misma pregunta por voz a otra IA.</li>'
             '<li><b>Protégete:</b> habla hoy con tu familia y acordad una palabra clave para emergencias. Que no sea el nombre del perro ni algo que esté en vuestras redes.</li></ol>'
             '<p>No hace falta usar todas las herramientas: con el dictado y la palabra clave ya has hecho lo más importante.</p>'
             '<p>Si no quieres usar ninguna IA todavía, haz solo el punto 4: es el que más protege.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Abre WhatsApp.</li>'
             '<li>Toca el micrófono del teclado.</li>'
             '<li>Di: <q>Mañana compro el pan.</q></li>'
             '<li>Mira si lo ha escrito bien.</li>'
             '<li>Habla con tu familia. Elegid una palabra secreta para las emergencias.</li></ol>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>La voz es la forma más natural de usar la IA, sobre todo si leer o teclear te cuesta. Úsala mucho, y con una sola sospecha siempre encendida: <b>la voz ya no demuestra quién habla</b>.</p>'
             '<ul><li><b>En el trabajo:</b> dicta notas y presupuestos mientras conduces o con las manos ocupadas, y que el móvil te pase a texto los audios largos de clientes. Si alguien llama «de parte del jefe» pidiendo una transferencia urgente, compruébalo por otra vía.</li>'
             '<li><b>En casa:</b> como Eusebio, que el móvil te lea las cartas y los mensajes. Y tened la palabra clave familiar: es gratis y funciona.</li>'
             '<li><b>En el pueblo o la asociación:</b> los subtítulos automáticos y la lectura en voz alta hacen más accesibles las reuniones y los avisos. Si usáis una voz artificial para un anuncio, que no imite a nadie real sin su permiso.</li></ul>',
             '<ul><li><b>En el trabajo:</b> dicta notas con la voz.</li>'
             '<li><b>En casa:</b> el móvil te lee las cartas. Ten una palabra secreta con tu familia.</li>'
             '<li><b>En el pueblo:</b> los subtítulos ayudan a quien oye poco.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Esta lección es para compartirla de verdad: cuéntale a tus padres, a tus abuelos o a tus hijos lo de las voces clonadas y <b>acordad una palabra clave</b>. Y enséñale a alguien que ve poco o le cuesta leer cómo hacer que el móvil le lea en voz alta.</p>'
             '<p>Eusebio, por cierto, colgó, llamó a Álvaro a su número de siempre y su nieto estaba en clase, tan tranquilo.</p>'
             '<p>Si quieres, mándanos por WhatsApp qué truco de voz le has enseñado a alguien.</p>',
             '<p>Cuéntale a tu familia:</p><ul><li>Que las voces se pueden copiar.</li><li>Que si piden dinero, hay que colgar y llamar.</li></ul><p>Elegid una palabra secreta.</p>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'voz-explica', 'titulo': 'Explícaselo a…', 'tema': 'la IA de voz y las voces clonadas',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Lo bueno de la IA de voz', 'lf': 'La IA de voz…', 'ph': 'escribe lo que dices y te lee los mensajes en voz alta'},
                    {'l': 'El peligro', 'lf': 'Cuidado…', 'ph': 'puede copiar la voz de un familiar para pedirte dinero'},
                    {'l': 'Qué hacer', 'lf': 'Qué hacer', 'ph': 'colgar, llamar al número de siempre y tener una palabra clave'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('Te llega un audio con la voz de tu hija pidiéndote dinero urgente desde un número nuevo. ¿Qué haces?',
                 [('Cuelgo o no contesto, y la llamo yo a su número de siempre', True, False),
                  ('Le mando el dinero: es su voz, seguro que es ella', False, False),
                  ('Le pido el número de cuenta para ir más rápido', False, True),
                  ('Le contesto con un audio con mis datos del banco', False, True)],
                 'La voz se puede clonar con unos segundos de grabación. Prisas, dinero y número nuevo son las señales. Comprueba llamando tú.',
                 'Cuelgas y llamas tú a tu hija.'),
                ('¿Cuál de estas cosas es «texto a voz»?',
                 [('Que el móvil te lea en voz alta una carta', True, False),
                  ('Hablarle al teclado para escribir un mensaje', False, False),
                  ('Grabar un audio de WhatsApp', False, True),
                  ('Llamar por teléfono a un amigo', False, True)],
                 'Texto a voz es convertir lo escrito en voz hablada. Hablarle al teclado es lo contrario: voz a texto.',
                 'El móvil lee un texto en voz alta.'),
                ('¿Para qué sirve una palabra clave familiar?',
                 [('Para comprobar que quien llama pidiendo ayuda es de verdad tu familiar', True, False),
                  ('Para desbloquear el móvil', False, False),
                  ('Para que la IA aprenda tu voz', False, True),
                  ('Para entrar en la cuenta del banco', False, True)],
                 'Si alguien dice ser tu familiar en apuros y no sabe la palabra, es una estafa. Que no sea algo fácil de adivinar ni que esté en tus redes.',
                 'Para saber si es tu familiar de verdad.'),
            ]),
            ('texto',
             '<p><label for="reflexion-3-3"><b>Tu reflexión en una línea:</b> ¿para qué vas a usar la voz con el móvil, y con quién vas a acordar una palabra clave?</label></p>'
             '<p><textarea id="reflexion-3-3" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-3-3-f"><b>Escribe una frase:</b> ¿qué vas a hacer si te piden dinero por audio?</label></p>'
             '<p><textarea id="reflexion-3-3-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('ia-que-crea', 'IA que crea imágenes, vídeo y voz'), ('bulos-y-videos-falsos', 'Bulos y vídeos falsos')],
}
