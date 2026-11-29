# Lección 6.4 · Tu plan personal (cierre del curso y proyecto final)
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].

# Constructor del proyecto final: un problema real de cualquier ámbito (cada chip enciende su ingrediente).
PASOS_PLAN = [
    {'k': 'rol', 't': '¿Quién eres?', 'tf': '¿Quién eres?', 'chips': [
        {'t': 'Soy una madre con tres hijos y poco tiempo', 'f': True},
        {'t': 'Tengo una tienda pequeña en el pueblo', 'f': True},
        {'t': 'Soy una persona jubilada que vive sola'},
        {'t': 'Soy voluntario en una asociación del pueblo'}]},
    {'k': 'tarea', 't': '¿Qué problema quieres resolver?', 'tf': '¿Qué quieres?', 'chips': [
        {'t': 'Hazme un menú de cenas para la semana con su lista de la compra', 'f': True},
        {'t': 'Escribe un mensaje para mis clientes', 'f': True},
        {'t': 'Explícame con palabras sencillas este papel que te pego'},
        {'t': 'Ayúdame a organizar las tareas de la semana'}]},
    {'k': 'contexto', 't': '¿Para qué es?', 'tf': '¿Para qué es?', 'chips': [
        {'t': 'para que no tenga que pensar cada noche qué hacer de cena', 'f': True},
        {'t': 'para avisar del horario de Navidad', 'f': True},
        {'t': 'para saber qué tengo que hacer y en qué plazo'},
        {'t': 'para repartir el trabajo entre los voluntarios'}]},
    {'k': 'formato', 't': '¿Cómo lo quieres?', 'tf': '¿Cómo de largo?', 'chips': [
        {'t': 'En una tabla con el día y la cena', 'f': True},
        {'t': 'En menos de 50 palabras, para WhatsApp', 'f': True},
        {'t': 'En 5 pasos numerados'},
        {'t': 'En una lista corta por días'}]},
    {'k': 'tono', 't': '¿Con qué tono?', 'tf': '¿Cómo tiene que sonar?', 'chips': [
        {'t': 'Con palabras sencillas', 'f': True},
        {'t': 'Con un tono cercano y alegre', 'f': True},
        {'t': 'En lectura fácil, con frases cortas'},
        {'t': 'Con un tono práctico y tranquilo'}]},
    {'k': 'limites', 't': '¿Qué no quieres?', 'tf': '¿Qué no quieres?', 'chips': [
        {'t': 'Solo con cosas que se compran en el pueblo', 'f': True},
        {'t': 'No te inventes fechas ni precios', 'f': True},
        {'t': 'Si te falta un dato, pregúntame'},
        {'t': 'No pongas platos de más de media hora'}]},
]

LECCION = {
    'id': 'tu-plan',
    'modulo': 6,
    'num': '6.4',
    'titulo': 'Tu plan personal',
    'minutos': 30,
    'descripcion': 'Proyecto final: elige un problema real tuyo, resuélvelo con una IA gratis, revisa el resultado y cuéntalo en un minuto. Tu plan para seguir usando la IA con cabeza. Lección 6.4 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Yolanda tiene 44 años y es cocinera en el comedor escolar de Segura de León. Ha hecho el curso entero en el móvil, a ratos, entre turno y turno. Sabe ya qué es la IA y qué no es, distingue un chat de una IA que crea imágenes, se ha aprendido la fórmula para pedir bien y tiene su lista de lo que no comparte nunca. Pero el domingo por la tarde, con el móvil en la mano, se pregunta: «Vale, ¿y ahora qué hago con todo esto?».</p>'
             '<p>Su hermana se lo pone fácil: «¿Qué es lo que más te agobia de la semana?». Yolanda no lo duda: «Pensar qué hago de cena todos los días. Después de cocinar para ochenta niños, llego a casa y no se me ocurre nada. Y acabo yendo a la tienda tres veces». Ahí tiene su proyecto.</p>'
             '<p>En esta última lección vas a hacer lo mismo que Yolanda: elegir un problema real tuyo, resolverlo con una IA gratis, revisarlo con cabeza y contarlo en un minuto. Es el [[proyecto final|La tarea con la que terminas el curso: usar lo aprendido para resolver algo de tu vida y contarlo.]] del curso.</p>',
             '<p>Yolanda tiene 44 años.</p>'
             '<p>Es cocinera en un colegio de Segura de León.</p>'
             '<p>Ha terminado el curso.</p>'
             '<p>Yolanda se pregunta: «¿Y ahora qué hago?».</p>'
             '<p>A Yolanda le cuesta pensar las cenas de la semana.</p>'
             '<p>Eso va a ser su proyecto final.</p>'
             '<p>En esta lección tú también eliges un problema de tu vida.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'tu-plan-mitos', 'titulo': 'Repaso final: ¿verdad o mito?',
                'intro': '<p>Antes de tu proyecto, un repaso de todo el curso en diez cartas. Si dudas en alguna, la explicación te recuerda de qué lección venía.</p>',
                'intro_f': '<p>Un repaso de todo el curso. Lee cada frase. ¿Es verdad o es un mito?</p>',
                'cartas': [
                    {'t': 'Una IA calcula qué palabras encajan mejor; no piensa ni siente como tú.', 'v': True, 'f': True,
                     'x': 'Verdad (módulo 1). Por eso escribe tan bien y, a veces, se inventa cosas con mucha seguridad.',
                     'xf': 'Verdad. La IA calcula palabras. No piensa.'},
                    {'t': 'Todas las IA son ChatGPT.', 'v': False, 'f': True,
                     'x': 'Mito (módulo 2). Hay IA que conversan, que crean imágenes y voz, que reconocen y clasifican, y asistentes que hacen tareas.',
                     'xf': 'Mito. Hay muchos tipos de IA.'},
                    {'t': 'Para hacer este curso y las tareas no hace falta pagar ninguna IA.', 'v': True, 'f': True,
                     'x': 'Verdad (módulo 3). Las versiones gratis de los chats de IA sirven para todo lo que has hecho en el curso.',
                     'xf': 'Verdad. Las IA gratis sirven.'},
                    {'t': 'Si le dices a la IA quién eres, qué quieres y cómo lo quieres, te contesta mejor.', 'v': True, 'f': True,
                     'x': 'Verdad (módulo 4). Es la fórmula: cuanto menos tenga que adivinar, menos se inventa.',
                     'xf': 'Verdad. Si pides bien, contesta mejor.'},
                    {'t': 'Si la IA lo dice muy segura, es que es verdad.', 'v': False, 'f': True,
                     'x': 'Mito (módulo 5). Suena igual de segura cuando acierta que cuando se inventa algo. Fechas, precios, leyes y webs, compruébalos.',
                     'xf': 'Mito. La IA también se equivoca.'},
                    {'t': 'Para que la IA te explique una carta, tienes que darle tu DNI.', 'v': False, 'f': True,
                     'x': 'Mito (lección 6.2). Tapa tu nombre, tu DNI y tu dirección, o copia solo el párrafo que no entiendes.',
                     'xf': 'Mito. No des tu DNI.'},
                    {'t': 'Si la primera respuesta no te sirve, puedes corregirla y volver a preguntar.', 'v': True,
                     'x': 'Verdad (módulo 4). Una conversación con la IA se va afinando: «más corto», «sin palabras difíciles», «no te inventes la hora».'},
                    {'t': 'Un vídeo que parece real siempre es real.', 'v': False,
                     'x': 'Mito (módulo 5). Hoy se pueden hacer vídeos y voces falsas muy creíbles. Antes de reenviar, busca la fuente.'},
                    {'t': 'La IA puede hacer el trámite del ayuntamiento por ti.', 'v': False,
                     'x': 'Mito (lección 6.2). La IA te ayuda a entender y a preparar; el trámite lo haces tú por la sede electrónica o en la ventanilla.'},
                    {'t': 'Un aviso es de lectura fácil cuando lo entienden las personas que lo van a leer.', 'v': True,
                     'x': 'Verdad (lección 6.3). La IA ayuda a simplificar, pero lo comprueban las personas.'}]}),
            ('info',
             '<h3>La idea clave</h3>'
             '<p>La IA no se aprende leyendo sobre ella: se aprende usándola para algo tuyo. Por eso el curso termina con un proyecto, no con un examen. El truco está en elegir bien el problema. Un buen problema para empezar tiene cinco cosas:</p>'
             '<ul><li><b>Es real:</b> te pasa a ti, esta semana.</li><li><b>Es pequeño:</b> se resuelve en una tarde, no en un año.</li><li><b>Lo puedes comprobar:</b> sabes si la respuesta está bien o mal.</li><li><b>No necesita datos delicados:</b> ni salud, ni cuentas, ni DNI, ni datos de otras personas.</li><li><b>Te ahorra algo:</b> tiempo, viajes, agobio o dinero.</li></ul>'
             '<p>Lo que te llevas del curso no es una herramienta, que cambian cada año, sino un [[hábito|Algo que haces tantas veces que al final te sale solo.]]: pedir bien, revisar siempre y quedarte tú con las decisiones importantes. Si usas la IA una vez a la semana para algo pequeño, dentro de un mes la usarás sin pensarlo.</p>',
             '<h3>La idea clave</h3>'
             '<p>Para aprender, usa la IA para algo tuyo.</p>'
             '<p>Elige un problema bueno:</p>'
             '<ul><li>Que te pase a ti.</li><li>Que sea pequeño.</li><li>Que puedas ver si está bien.</li><li>Que no necesite tus datos.</li><li>Que te ahorre tiempo.</li></ul>'
             '<p>Pide bien. Revisa siempre. Las decisiones importantes son tuyas.</p>'),
            ('dos',
             '<h3>Buen proyecto para empezar</h3><ul class="lista-ok"><li>Las cenas de la semana y la lista de la compra.</li><li>El aviso de horario de Navidad de tu tienda.</li><li>Entender una carta (tapando tus datos).</li><li>El cartel de la merienda de tu asociación.</li><li>Preparar una entrevista de trabajo.</li></ul>'
             '<h3>Mejor no, o mejor más pequeño</h3><ul><li>«Que la IA me organice la vida»: demasiado grande. Elige un trozo.</li><li>Decisiones de salud o de dinero: esas, con tu médica, tu banco o tu gestoría.</li><li>Cualquier cosa que necesite datos de otras personas.</li><li>Algo que no puedas comprobar.</li></ul>',
             '<h3>Buen proyecto</h3><ul class="lista-ok"><li>Las cenas de la semana.</li><li>Un aviso para tu tienda.</li><li>Entender una carta.</li></ul>'
             '<h3>Mejor no</h3><ul><li>Cosas muy grandes.</li><li>Cosas de salud o de dinero.</li><li>Cosas con datos de otras personas.</li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'tu-plan-problema', 'titulo': '¿Es un buen problema para tu proyecto?',
                'intro': '<p>Estos son problemas típicos del día a día. Coloca cada uno: es un buen proyecto para empezar, conviene hacerlo más pequeño, o no es para la IA. Al final, escribe el tuyo y mira qué significa el grupo que eliges.</p>',
                'intro_f': '<p>¿Es un buen problema para la IA? Coloca cada uno. Al final, escribe el tuyo.</p>',
                'categorias': [
                    {'id': 'si', 't': 'Buen proyecto', 'd': 'Real, pequeño y lo compruebas tú', 'p': '¡Adelante! Monta tu prompt abajo, pruébalo y revisa el resultado.'},
                    {'id': 'trocea', 't': 'Hazlo más pequeño', 'd': 'Demasiado grande o poco concreto', 'p': 'Quédate con un trozo que puedas hacer esta semana. Por ejemplo, en vez de «aprender inglés», «diez frases para atender a un cliente».'},
                    {'id': 'no', 't': 'No es para la IA', 'd': 'Datos delicados o decisiones tuyas', 'p': 'Esto lo decides tú, con quien sepa (médica, banco, gestoría). Busca otro problema para tu proyecto.'}],
                'items': [
                    {'t': 'Pensar las cenas de la semana y la lista de la compra', 'tf': 'Pensar las cenas de la semana', 'c': 'si', 'f': True,
                     'x': 'Real, pequeño y fácil de comprobar: si el menú no te gusta, lo cambias. Es el proyecto de Yolanda.',
                     'xf': 'Buen proyecto. Es pequeño y lo compruebas tú.'},
                    {'t': 'Que la IA me organice la vida', 'tf': 'Organizar toda mi vida', 'c': 'trocea', 'f': True,
                     'x': 'Demasiado grande. Elige un trozo: «organizar las tareas de casa del sábado» sí se puede.',
                     'xf': 'Muy grande. Elige una parte pequeña.'},
                    {'t': 'Que la IA me diga si dejo de tomar una medicina', 'tf': 'Dejar una medicina', 'c': 'no', 'f': True,
                     'x': 'La salud se decide con tu médica o tu farmacéutico, nunca con un chat.',
                     'xf': 'No es para la IA. Habla con tu médica.'},
                    {'t': 'Escribir el aviso del horario de Navidad de mi tienda', 'tf': 'Un aviso para mi tienda', 'c': 'si', 'f': True,
                     'x': 'Perfecto para empezar: corto, real y lo compruebas de un vistazo. Las horas, tú.',
                     'xf': 'Buen proyecto. Las horas las pones tú.'},
                    {'t': 'Pasarle a la IA la lista de mis alumnos con sus notas para que me haga los informes', 'tf': 'Dar a la IA datos de otras personas', 'c': 'no', 'f': True,
                     'x': 'Son datos de otras personas, y además menores. No se pegan en un chat de IA. Podrías pedirle una plantilla de informe vacía, sin nombres.',
                     'xf': 'No. Son datos de otras personas.'},
                    {'t': 'Entender la carta del ayuntamiento, tapando antes mis datos', 'tf': 'Entender una carta', 'c': 'si', 'f': True,
                     'x': 'Buen proyecto, si tapas tu nombre, tu DNI y tu dirección, y el trámite lo haces tú.',
                     'xf': 'Buen proyecto. Antes tapa tus datos.'},
                    {'t': 'Aprender inglés', 'c': 'trocea',
                     'x': 'Muy grande para un proyecto. Hazlo más pequeño: «diez frases en inglés para atender a turistas en el bar».'},
                    {'t': 'Que la IA me haga la declaración de la renta', 'c': ['no', 'trocea'],
                     'x': 'La declaración se hace en la web oficial de Hacienda o con tu gestoría, y lleva datos de dinero. La IA, como mucho, te explica una palabra del borrador.'},
                    {'t': 'Preparar cinco preguntas para una entrevista de trabajo', 'c': 'si',
                     'x': 'Real y concreto. Lo que cuentes de ti, con verdad.'},
                    {'t': 'Montar la web de mi negocio entera', 'c': 'trocea',
                     'x': 'Para empezar, demasiado. Un trozo: «el texto de quiénes somos para la web», en 80 palabras.'},
                    {'t': 'El texto del cartel de la merienda de la asociación', 'c': 'si',
                     'x': 'Muy buen proyecto. Fecha, hora y lugar los pones tú, y pide a alguien que lo lea antes de colgarlo.'},
                    {'t': 'Decidir si invierto mis ahorros en algo que vi en un vídeo', 'c': 'no',
                     'x': 'Las decisiones de dinero, con calma y con tu banco o una persona de confianza. Y cuidado: muchos vídeos de inversiones milagrosas son estafas.'}],
                'reto': {'t': 'Ahora tú: escribe el problema que vas a resolver en tu proyecto final.', 'tf': 'Escribe tu problema.', 'ph': 'por ejemplo, contestar los mensajes de mis clientes los lunes'}}),
            ('lab', {
                'tipo': 'constructor-prompts', 'id': 'tu-plan-constructor', 'titulo': 'Monta el prompt de tu proyecto', 'pasos': PASOS_PLAN,
                'intro': '<p>Ya tienes tu problema. Ahora pídeselo bien a la IA, con la fórmula del módulo 4. Elige una opción en cada paso o, mejor todavía, escribe la tuya con «Otro…»: es tu problema, cuéntalo con tus palabras. Después, llévalo al evaluador de abajo.</p>',
                'intro_f': '<p>Elige una opción en cada paso. O escribe la tuya. El mensaje para la IA se escribe solo.</p>'}),
            ('lab', {
                'tipo': 'evaluador-prompts', 'id': 'tu-plan-evaluador', 'titulo': 'Evaluador de tu prompt', 'modo': 'corto',
                'inicial': 'Hazme un menú.',
                'intro': '<p>Así empezó Yolanda: «Hazme un menú». Mejora el tuyo hasta que la IA no tenga que adivinar nada. Si el evaluador te avisa de un dato personal, quítalo.</p>',
                'intro_f': '<p>Escribe tu mensaje para la IA. Mira la nota. Añade lo que falta.</p>'}),
            ('tarea',
             '<h3>Proyecto final · 20 minutos</h3>'
             '<ol><li><b>Elige.</b> Escribe en una frase tu problema real, pequeño y sin datos delicados. El de Yolanda: <q>No sé qué hacer de cena y voy tres veces a la tienda.</q></li>'
             '<li><b>Pide.</b> Abre un chat de IA gratis (ChatGPT, Gemini, Claude o Copilot) y pega el prompt que has montado arriba.</li>'
             '<li><b>Corrige.</b> Si algo no te sirve, repregunta: <q>Quita el pescado, que a los niños no les gusta</q>, <q>más corto</q>, <q>sin palabras difíciles</q>. Dos o tres vueltas es lo normal.</li>'
             '<li><b>Revisa.</b> Comprueba lo importante tú: fechas, horas, precios, cuentas, direcciones web. ¿Hay algo que la IA se haya inventado?</li>'
             '<li><b>Úsalo.</b> Lleva el resultado a tu vida esta misma semana: haz la compra con esa lista, cuelga el aviso, lleva la nota al trámite.</li>'
             '<li><b>Cuéntalo.</b> En el paso «Comparte» vas a contarlo en un minuto.</li></ol>'
             '<p>Yolanda le pidió el menú a la IA, le quitó dos platos que en su casa no se comen, comprobó que todo se encontraba en la tienda del pueblo y el lunes hizo una sola compra. «Me he ahorrado dos viajes y el agobio de las ocho de la tarde», cuenta.</p>'
             '<p>Si no quieres usar ninguna IA todavía, haz el proyecto con alguien que sí la use: tú eliges el problema y revisas el resultado. Eso también es usarla con cabeza.</p>',
             '<h3>Proyecto final · 20 minutos</h3>'
             '<ol><li><b>Elige</b> un problema pequeño de tu vida.</li>'
             '<li><b>Pide</b> ayuda a una IA gratis. Usa el mensaje de arriba.</li>'
             '<li><b>Corrige</b> lo que no te sirva.</li>'
             '<li><b>Revisa</b> las fechas, las horas y los precios.</li>'
             '<li><b>Úsalo</b> esta semana.</li>'
             '<li><b>Cuéntalo</b> en un minuto.</li></ol>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Tu proyecto final junta los seis módulos del curso. Repásalo como una lista de comprobación:</p>'
             '<ul><li><b>Módulo 1, qué es la IA:</b> sabes que calcula, no piensa. Por eso revisas.</li>'
             '<li><b>Módulo 2, tipos de IA:</b> para tu problema, ¿te hace falta una IA que conversa, una que crea imágenes o una que reconoce?</li>'
             '<li><b>Módulo 3, las más usadas:</b> con la versión gratis de un chat de IA tienes de sobra. Si te atascas, prueba la misma pregunta en otra.</li>'
             '<li><b>Módulo 4, pedir bien:</b> quién eres, qué quieres, para qué, cómo, con qué tono y qué no quieres. Y repreguntar.</li>'
             '<li><b>Módulo 5, con cabeza:</b> comprueba los datos, no compartas lo delicado, respeta el trabajo de otros y no reenvíes sin mirar.</li>'
             '<li><b>Módulo 6, en tu vida:</b> en el trabajo (6.1), en casa (6.2) y en el pueblo (6.3), la IA prepara y tú decides.</li></ul>',
             '<ul><li><b>Módulo 1:</b> la IA calcula. No piensa.</li>'
             '<li><b>Módulo 2:</b> hay muchos tipos de IA.</li>'
             '<li><b>Módulo 3:</b> la IA gratis te sirve.</li>'
             '<li><b>Módulo 4:</b> pide bien.</li>'
             '<li><b>Módulo 5:</b> revisa y cuida tus datos.</li>'
             '<li><b>Módulo 6:</b> la IA ayuda. Tú decides.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>La última tarea del curso: <b>cuéntalo en un minuto</b>. Un minuto da para cinco o seis frases dichas con calma. Cuenta qué problema tenías, qué le pediste a la IA y qué revisaste tú. Puedes mandarlo como audio de WhatsApp a alguien de tu familia, contarlo en la próxima reunión de tu asociación o escribirlo aquí abajo.</p>'
             '<p>Si quieres, mándanos tu minuto por WhatsApp: nos encanta saber qué problemas reales resolvéis, y con vuestro permiso alguno puede servir de ejemplo a otros alumnos (sin nombres ni datos).</p>',
             '<p>Cuenta tu proyecto en 1 minuto.</p><ul><li>Qué problema tenías.</li><li>Qué le pediste a la IA.</li><li>Qué revisaste tú.</li></ul><p>Puedes mandar un audio por WhatsApp.</p>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'tu-plan-explica', 'titulo': 'Cuéntalo en 1 minuto', 'tema': 'cómo resolver un problema real con la IA',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con lo que te ha pasado en tu proyecto. Léelo en voz alta: si te dura un minuto o menos, perfecto. Después, mándalo por WhatsApp (o grábalo como audio) o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe qué has hecho. Léelo en voz alta. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Tu problema y lo que le pediste a la IA', 'lf': 'Mi problema era…', 'ph': 'no sabía qué hacer de cena y le pedí un menú de la semana con la lista de la compra'},
                    {'l': 'Qué salió y cómo lo usaste', 'lf': 'La IA me dio…', 'ph': 'cinco cenas y una lista, y el lunes hice una sola compra'},
                    {'l': 'Qué revisaste tú', 'lf': 'Yo revisé…', 'ph': 'quité dos platos que no comemos y comprobé que todo estaba en la tienda del pueblo'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('¿Cuál de estos es mejor problema para tu proyecto final?',
                 [('Escribir el aviso de horario de Navidad de mi tienda', True, False),
                  ('Que la IA me organice la vida entera', False, False),
                  ('Que la IA decida si cambio de medicación', False, True),
                  ('Pasarle a la IA los datos de mis vecinos', False, True)],
                 'Un buen proyecto es real, pequeño, se puede comprobar y no necesita datos delicados. El aviso de la tienda lo cumple todo.',
                 'El aviso de la tienda. Es pequeño y real.'),
                ('La IA te da el resultado de tu proyecto. ¿Qué haces antes de usarlo?',
                 [('Reviso fechas, horas, precios y cuentas, y quito lo que se haya inventado', True, False),
                  ('Lo uso tal cual: para eso es la IA', False, False),
                  ('Se lo reenvío a todos mis contactos', False, True),
                  ('Le pido que lo firme por mí', False, True)],
                 'La IA prepara y tú decides. Lo importante lo compruebas siempre, como has hecho en todo el curso.',
                 'Lo reviso antes de usarlo.'),
                ('¿Qué es lo más importante que te llevas del curso?',
                 [('El hábito de pedir bien, revisar siempre y quedarme yo con las decisiones', True, False),
                  ('Saberme de memoria el nombre de todas las IA', False, False),
                  ('Que la IA lo hace todo sola', False, True),
                  ('Que hay que pagar para usar la IA', False, True)],
                 'Las herramientas cambian cada año. Lo que vale es la costumbre: pedir bien, revisar y decidir tú.',
                 'Pedir bien, revisar y decidir tú.'),
            ]),
            ('texto',
             '<p><label for="reflexion-6-4"><b>Tu compromiso:</b> Esta semana voy a usar la IA para…</label></p>'
             '<p><textarea id="reflexion-6-4" rows="3" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)" placeholder="…contestar los mensajes de mis clientes del lunes, y voy a revisar yo las horas"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio. Cópialo en las notas del móvil o apúntalo en un papel en la nevera: así lo cumples.</p>'
             '<p>Has llegado al final de «IA sin miedo». Cuando termines todas las lecciones podrás descargar tu certificado, y si te quedas con ganas, el siguiente paso en la Academia será el curso «Crear con IA» (imágenes, vídeo, voz y contenido para redes), que será de pago.</p>',
             '<p><label for="reflexion-6-4-f"><b>Tu compromiso:</b> Esta semana voy a usar la IA para…</label></p>'
             '<p><textarea id="reflexion-6-4-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p>Apúntalo en un papel. Así no se te olvida.</p>'
             '<p>Has terminado el curso. Al final tendrás un certificado.</p>'
             '<p>Después puedes hacer otro curso: «Crear con IA». Ese curso será de pago.</p>'),
        ]),
    ],
    'conecta': [('en-el-trabajo', 'En el trabajo y el negocio'), ('corregir-y-repreguntar', 'Corregir y repreguntar')],
}
