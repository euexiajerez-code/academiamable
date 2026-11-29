# Lección 6.1 · En el trabajo y el negocio
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].

# Constructor con casos de trabajo (cada chip enciende su ingrediente en el evaluador).
PASOS_TRABAJO = [
    {'k': 'rol', 't': '¿Quién eres?', 'tf': '¿Quién eres?', 'chips': [
        {'t': 'Soy un fontanero autónomo de Zafra', 'f': True},
        {'t': 'Tengo una peluquería en el pueblo', 'f': True},
        {'t': 'Llevo una quesería familiar con tres empleados'},
        {'t': 'Trabajo en la oficina de una cooperativa de aceite'}]},
    {'k': 'tarea', 't': '¿Qué quieres que haga?', 'tf': '¿Qué quieres?', 'chips': [
        {'t': 'Escribe una respuesta a una reseña de Google', 'f': True},
        {'t': 'Hazme un plan de trabajo para la semana', 'f': True},
        {'t': 'Explícame en palabras sencillas este texto que te pego'},
        {'t': 'Prepárame una plantilla de presupuesto'}]},
    {'k': 'contexto', 't': '¿Para qué es?', 'tf': '¿Para qué es?', 'chips': [
        {'t': 'para contestar a un cliente que se ha quejado del retraso', 'f': True},
        {'t': 'para organizar los avisos de la próxima semana', 'f': True},
        {'t': 'para explicar a mis clientes qué es la aerotermia'},
        {'t': 'para anunciar en Facebook que abrimos los sábados por la mañana'}]},
    {'k': 'formato', 't': '¿Cómo lo quieres?', 'tf': '¿Cómo de largo?', 'chips': [
        {'t': 'En menos de 80 palabras', 'f': True},
        {'t': 'En una tabla con día, tarea y lugar', 'f': True},
        {'t': 'En 3 puntos cortos'},
        {'t': 'Corto, para WhatsApp'}]},
    {'k': 'tono', 't': '¿Con qué tono?', 'tf': '¿Cómo tiene que sonar?', 'chips': [
        {'t': 'Con un tono profesional y cercano', 'f': True},
        {'t': 'Con un tono amable y de usted', 'f': True},
        {'t': 'Con palabras sencillas, para clientes mayores'},
        {'t': 'Con un tono tranquilo, sin ponerte a la defensiva'}]},
    {'k': 'limites', 't': '¿Qué no quieres?', 'tf': '¿Qué no quieres?', 'chips': [
        {'t': 'No te inventes precios: pon [precio]', 'f': True},
        {'t': 'No prometas fechas que no te he dado', 'f': True},
        {'t': 'No pongas nombres ni datos de clientes'},
        {'t': 'Si te falta un dato, pregúntame'}]},
]

# Galería «Antes y después» del evaluador, con casos de trabajo.
GALERIA_TRABAJO = [
    {'t': 'La reseña de Agustín', 'tf': 'Una reseña',
     'antes': 'Escribe algo para esta reseña.',
     'despues': 'Soy un fontanero autónomo de Zafra. Escribe una respuesta a una reseña de Google para contestar a un cliente que se quejó porque llegamos tarde a una avería. En menos de 70 palabras. Con un tono profesional y cercano, sin ponerte a la defensiva. No prometas descuentos ni pongas el nombre del cliente.'},
    {'t': 'La quesería de Chari', 'tf': 'Una quesería',
     'antes': 'Ideas para vender más queso.',
     'despues': 'Llevo una quesería familiar en Segura de León. Dame 5 ideas para vender más queso en Navidad a clientes de fuera del pueblo. En una lista corta, con una frase por idea. Con un tono práctico y sencillo. Solo ideas que se puedan hacer con poco dinero y sin contratar a nadie.'},
    {'t': 'La peluquería de Puri', 'tf': 'Una peluquería',
     'antes': 'Haz un mensaje de horario.',
     'despues': 'Tengo una peluquería en el pueblo. Escribe un mensaje para mis clientas para avisar del horario de Navidad. En menos de 50 palabras, para WhatsApp. Con un tono cariñoso y de tú. No te inventes las horas: pon [hora] y las relleno yo.'},
]

LECCION = {
    'id': 'en-el-trabajo',
    'modulo': 6,
    'num': '6.1',
    'titulo': 'En el trabajo y el negocio',
    'minutos': 25,
    'descripcion': 'Cómo usar la IA gratis en tu trabajo o tu pequeño negocio: reseñas, presupuestos, avisos y organización, y qué decisiones no dejarle nunca. Lección 6.1 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Agustín tiene 49 años y es fontanero autónomo en Zafra. Trabaja con un empleado, Kike, y entre los dos llevan averías, calderas, aire acondicionado y alguna instalación de aerotermia. Lo que peor lleva no es el trabajo: son los papeles. Por la noche, ya en casa, le toca contestar mensajes, hacer presupuestos, organizar la semana y, desde hace poco, responder a las [[reseñas|Opiniones que dejan los clientes sobre un negocio en internet, por ejemplo en Google, con estrellas y un comentario.]] de Google.</p>'
             '<p>La última le ha sentado fatal: «Llegaron dos horas tarde y nadie avisó. Dos estrellas». Agustín ha escrito tres respuestas y las ha borrado todas: o le salen secas, o le salen enfadadas. Su hija le dice: «Papá, ¿por qué no le pides ayuda a la IA? Has hecho el curso». Él duda: «¿Y si pone tonterías en nombre de mi empresa?».</p>'
             '<p>Llevas cinco módulos aprendiendo qué es la IA, qué tipos hay, cómo pedirle bien las cosas y cómo usarla con cabeza. En este último módulo toca lo más importante: usarla en tu vida. Empezamos por el trabajo.</p>',
             '<p>Agustín tiene 49 años.</p>'
             '<p>Es fontanero en Zafra.</p>'
             '<p>Le cuesta mucho hacer los papeles del trabajo.</p>'
             '<p>Un cliente se ha quejado en internet. Agustín no sabe qué contestar.</p>'
             '<p>Su hija le dice: «Pide ayuda a la IA».</p>'
             '<p>En esta lección vas a ver cómo te ayuda la IA en el trabajo.</p>'),
        ]),
        ('Descubre', [
            ('info',
             '<h3>La idea clave</h3>'
             '<p>En un negocio pequeño, la IA es como un ayudante de oficina que no se cansa: escribe borradores, ordena, resume y explica. Donde más tiempo ahorra es en las tareas de papeles que se repiten: contestar a clientes, preparar avisos, ordenar la semana o entender un texto difícil. A eso se le puede sacar partido aunque seas autónomo o una [[pyme|Pequeña y mediana empresa: un negocio con pocas personas trabajando, como un taller, una tienda o una quesería.]] de tres personas.</p>'
             '<p>Pero hay tres cosas que la IA no sabe de tu negocio: tus precios, tus plazos y tus clientes. Si no se los das, se los inventa. Y hay otras que no le corresponden: firmar el certificado de una instalación, decidir un precio o tratar con un cliente enfadado cara a cara. Ahí estás tú.</p>'
             '<p>Una buena costumbre: guarda los prompts que te funcionan como [[plantillas|Textos que ya tienes preparados y que solo tienes que cambiar un poco cada vez que los usas.]]. Si un día la IA te escribió un buen aviso de vacaciones, el año que viene solo cambias las fechas.</p>',
             '<h3>La idea clave</h3>'
             '<p>La IA te ayuda con los papeles del trabajo.</p>'
             '<p>Escribe mensajes, avisos y listas.</p>'
             '<p>La IA no sabe tus precios. No sabe tus horarios.</p>'
             '<p>Si no se los dices, se los inventa.</p>'
             '<p>Tú decides los precios. Tú hablas con los clientes.</p>'),
            ('lab', {
                'tipo': 'clasifica', 'id': 'en-el-trabajo-quien', 'titulo': '¿Qué le dejo a la IA en mi negocio?',
                'intro': '<p>¿Te acuerdas de la escala de la lección 2.4? Ahora, con tareas de un negocio de verdad. Coloca cada una: se la dejas a la IA, la haces con ayuda de la IA o la haces tú siempre. En algunas vale más de una respuesta: te contamos el matiz.</p>',
                'intro_f': '<p>¿Quién hace cada tarea del trabajo? ¿La IA, tú con ayuda de la IA, o siempre tú?</p>',
                'categorias': [
                    {'id': 'ia', 't': 'Le dejo a la IA', 'd': 'Tareas sencillas que compruebas al momento', 'p': 'Que sea sencillo, que lo compruebes enseguida y que, si falla, no pase nada grave.'},
                    {'id': 'ayuda', 't': 'Con ayuda de la IA', 'd': 'La IA hace el borrador, tú revisas', 'p': 'La IA prepara y tú revisas antes de enviarlo: en un negocio, esto es lo más habitual.'},
                    {'id': 'yo', 't': 'Siempre yo', 'd': 'Dinero, firmas, personas', 'p': 'Precios, firmas, contratos y decisiones sobre personas: siempre tú.'}],
                'items': [
                    {'t': 'Contestar a una reseña de dos estrellas en Google', 'tf': 'Contestar a un cliente enfadado en internet', 'c': 'ayuda', 'f': True,
                     'x': 'La IA te ayuda a que la respuesta suene tranquila y educada. Pero tú la lees, quitas lo que no es verdad y la publicas tú: va en nombre de tu negocio.',
                     'xf': 'Con ayuda. La IA escribe y tú revisas.'},
                    {'t': 'Decidir el precio de una instalación', 'tf': 'Poner el precio de un trabajo', 'c': 'yo', 'f': True,
                     'x': 'La IA no conoce tus costes, tu zona ni a tu cliente. Puede ayudarte a ordenar la plantilla del presupuesto, pero el precio lo pones tú. Y las cuentas, con calculadora.',
                     'xf': 'Tú. La IA no sabe tus precios.'},
                    {'t': 'Pasar a limpio tus notas de una reunión con un proveedor', 'tf': 'Pasar a limpio unas notas', 'c': ['ia', 'ayuda'], 'f': True,
                     'x': 'Ordenar notas es perfecto para la IA. Si hay cifras o fechas, compruébalas con tus notas originales.',
                     'xf': 'La IA. Mira bien las fechas y los números.'},
                    {'t': 'Firmar el certificado de una instalación de gas', 'tf': 'Firmar un papel del trabajo', 'c': 'yo', 'f': True,
                     'x': 'Lo que se firma lo revisa y lo firma una persona con su responsabilidad. La IA te puede explicar una palabra del impreso, nada más.',
                     'xf': 'Tú. Lo que se firma, lo firmas tú.'},
                    {'t': 'Escribir el aviso de vacaciones para la puerta', 'tf': 'Escribir el aviso de vacaciones', 'c': ['ia', 'ayuda'], 'f': True,
                     'x': 'Es un texto corto y lo compruebas de un vistazo. Eso sí: las fechas las pones tú, o te las inventa.',
                     'xf': 'La IA. Las fechas las pones tú.'},
                    {'t': 'Despedir a un trabajador o cambiarle el horario', 'tf': 'Decidir sobre un trabajador', 'c': 'yo', 'f': True,
                     'x': 'Las decisiones sobre personas, siempre tú, y con tu gestoría o tu asesoría laboral. Y no le pases a una IA datos de tus trabajadores.',
                     'xf': 'Tú. Las decisiones sobre personas son tuyas.'},
                    {'t': 'Hacer una lista de ideas para las redes sociales del mes', 'c': ['ia', 'ayuda'],
                     'x': 'Para tener ideas, la IA es estupenda. Elige tú las que encajan con tu negocio y con cómo hablas tú.'},
                    {'t': 'Explicar a un cliente, en palabras sencillas, qué mantenimiento necesita su caldera', 'c': 'ayuda',
                     'x': 'La IA te ayuda a explicarlo sin tecnicismos. Revisa que lo que dice es correcto: de tu oficio sabes tú más.'},
                    {'t': 'Pegar en la IA la lista de clientes con teléfonos y direcciones', 'c': 'yo',
                     'x': 'Los datos de tus clientes no se pegan en un chat de IA. Si necesitas ayuda con la lista, quita antes nombres, teléfonos y direcciones.'},
                    {'t': 'Traducir al portugués un mensaje para un cliente de Portugal', 'c': 'ayuda',
                     'x': 'La IA traduce muy bien, pero si el mensaje es importante (un presupuesto, una garantía), que lo lea alguien que hable portugués.'},
                    {'t': 'Ordenar las averías de la semana por pueblos para ahorrar viajes', 'c': ['ayuda', 'ia'],
                     'x': 'La IA te propone un orden en un momento. Tú sabes qué cliente tiene más urgencia: retócalo.'},
                    {'t': 'Contestar sola, sin que tú mires, los WhatsApp de los clientes', 'c': 'yo',
                     'x': 'Dejar que una IA hable sola con tus clientes es arriesgado: puede prometer cosas que no puedes cumplir. Si usas respuestas automáticas, que sean avisos sencillos que hayas escrito tú.'}],
                'reto': {'t': 'Ahora tú: escribe una tarea de tu trabajo que te quite tiempo.', 'tf': 'Escribe una tarea de tu trabajo.', 'ph': 'por ejemplo, contestar los correos de los proveedores'}}),
            ('dos',
             '<h3>Donde la IA te ahorra tiempo</h3><ul class="lista-ok"><li>Borradores de mensajes, avisos y correos.</li><li>Respuestas educadas a reseñas y quejas.</li><li>Ordenar la semana, las notas o una lista de tareas.</li><li>Explicar con palabras sencillas algo técnico de tu oficio.</li><li>Ideas para redes sociales, ofertas o el escaparate.</li></ul>'
             '<h3>Donde mandas tú</h3><ul><li>Precios, descuentos y cuentas.</li><li>Lo que se firma: contratos, certificados, facturas.</li><li>Las decisiones sobre tus trabajadores.</li><li>Los datos de tus clientes: no se pegan en un chat de IA.</li><li>Lo que se publica en nombre de tu negocio: lo lees antes.</li></ul>',
             '<h3>La IA te ayuda</h3><ul class="lista-ok"><li>Escribe mensajes y avisos.</li><li>Contesta quejas con educación.</li><li>Ordena tu semana.</li></ul>'
             '<h3>Tú decides</h3><ul><li>Los precios.</li><li>Lo que se firma.</li><li>Los datos de los clientes no se los das a la IA.</li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'constructor-prompts', 'id': 'en-el-trabajo-constructor', 'titulo': 'Monta un prompt para tu negocio', 'pasos': PASOS_TRABAJO,
                'intro': '<p>Agustín quiere contestar a la reseña sin enfadarse. Monta su prompt, o el de tu propio trabajo: elige una opción en cada paso o escribe la tuya con «Otro…». Después, llévalo al evaluador de abajo y mira qué le falta.</p>',
                'intro_f': '<p>Elige una opción en cada paso. El mensaje para la IA se escribe solo. Después, cópialo.</p>'}),
            ('lab', {
                'tipo': 'evaluador-prompts', 'id': 'en-el-trabajo-evaluador', 'titulo': 'Evaluador de prompts de trabajo',
                'inicial': 'Escribe una respuesta a esta reseña.', 'galeria': GALERIA_TRABAJO,
                'intro': '<p>Este es el primer intento de Agustín: «Escribe una respuesta a esta reseña». Mejóralo con los ingredientes que has aprendido (quién eres, qué quieres, para qué, cómo lo quieres, el tono y lo que no quieres) y mira cómo sube la puntuación. Abajo tienes tres casos de negocios de la comarca, antes y después.</p>',
                'intro_f': '<p>Escribe un mensaje para la IA. Mira la nota. Añade lo que falta.</p>'}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<ol><li>Piensa en una tarea de tu trabajo que se repita cada semana y que te dé pereza: un mensaje a clientes, un aviso, ordenar los pedidos, contestar una queja.</li>'
             '<li>Abre un chat de IA gratis (ChatGPT, Gemini, Claude o Copilot) y pega el prompt que has montado arriba, cambiando lo que haga falta para tu caso.</li>'
             '<li>Lee la respuesta con lupa: ¿hay algún precio, fecha o promesa que tú no le hayas dado? Si lo hay, pídele: <q>Quita todo lo que yo no te he dicho y pon [revisar] donde falte un dato.</q></li>'
             '<li>Si te gusta, guarda el prompt en las notas del móvil con un nombre («Respuesta a reseñas», «Aviso de vacaciones»). Es tu primera plantilla.</li></ol>'
             '<p>Para practicar, no pegues nombres, teléfonos, direcciones ni facturas de clientes. Si quieres trabajar con un texto real, cambia los nombres por [cliente] y quita los números.</p>'
             '<p>Si no trabajas ahora mismo, hazlo con un trabajo que hayas tenido o con el negocio de alguien de tu familia.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Piensa en una tarea de tu trabajo que te cuesta.</li>'
             '<li>Abre un chat de IA gratis.</li>'
             '<li>Pega el mensaje que has hecho arriba.</li>'
             '<li>Lee la respuesta. Mira si hay precios o fechas que tú no has dicho.</li>'
             '<li>Si te gusta, guarda el mensaje en el móvil.</li></ol>'
             '<p>No escribas nombres ni teléfonos de clientes.</p>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Lo que has aprendido en el curso se junta aquí:</p>'
             '<ul><li><b>La fórmula (módulo 4):</b> en el trabajo se nota más que en ningún sitio. «Soy un fontanero autónomo» y «no te inventes precios» cambian la respuesta por completo.</li>'
             '<li><b>Asistentes y agentes (lección 2.4):</b> si algún día usas una IA que contesta o envía cosas sola en nombre de tu negocio, que te lo enseñe antes. Nunca le des permiso para pagar ni para firmar.</li>'
             '<li><b>Errores y datos (módulo 5):</b> revisa cifras, fechas y promesas, y deja fuera los datos de tus clientes y trabajadores.</li></ul>'
             '<p>Y en las otras partes de tu vida: <b>en casa</b>, la misma IA te ayuda con los recibos y las cartas (lección 6.2); <b>en el pueblo o la asociación</b>, con los carteles y las actas (lección 6.3).</p>',
             '<ul><li><b>Pide bien:</b> di quién eres y qué no quieres.</li>'
             '<li><b>Revisa:</b> mira los precios y las fechas.</li>'
             '<li><b>Tus datos:</b> no des los datos de tus clientes.</li>'
             '<li><b>En casa y en el pueblo</b> también te ayuda. Lo ves en las lecciones 6.2 y 6.3.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Seguro que conoces a alguien con un negocio o un trabajo lleno de papeles: tu cuñada con la tienda, el del taller, la vecina que lleva la contabilidad de la cooperativa. Cuéntale una tarea concreta en la que la IA le puede ahorrar tiempo, y una que no debería dejarle nunca.</p>'
             '<p>Si quieres, mándanos por WhatsApp qué tarea de tu trabajo le has dejado a la IA y cómo te ha ido.</p>',
             '<p>Cuéntale a una persona que trabaja:</p><ul><li>Una cosa en la que la IA le ayuda.</li><li>Una cosa que tiene que hacer siempre ella.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'en-el-trabajo-explica', 'titulo': 'Explícaselo a…', 'tema': 'cómo usar la IA en el trabajo',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Para qué te sirve, en una frase', 'lf': 'La IA me ayuda a…', 'ph': 'hacer borradores de mensajes y avisos en un momento'},
                    {'l': 'Un ejemplo de tu trabajo', 'lf': 'Un ejemplo', 'ph': 'contestar con educación a un cliente que se ha quejado'},
                    {'l': 'Lo que haces siempre tú', 'lf': 'Siempre yo', 'ph': 'poner los precios y no darle nunca los datos de los clientes'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('Agustín le pide a la IA un presupuesto y le sale un precio. ¿Qué hace?',
                 [('Lo revisa: el precio lo decide él y las cuentas las comprueba', True, False),
                  ('Lo manda tal cual: la IA sabe más de precios', False, False),
                  ('Le sube un 10 % por si acaso', False, True),
                  ('Le pide a la IA que lo firme por él', False, True)],
                 'La IA no conoce tus costes ni tu zona, y se puede equivocar con las cuentas. Te ayuda con la plantilla; el precio lo pones tú.',
                 'El precio lo decide Agustín. La IA no sabe sus precios.'),
                ('¿Cuál de estas tareas es buena para hacer con ayuda de la IA?',
                 [('Escribir el borrador de una respuesta a una queja y revisarlo antes de publicarlo', True, False),
                  ('Decidir si contratas a una persona', False, False),
                  ('Firmar un contrato con un proveedor', False, True),
                  ('Pagar las facturas del mes', False, True)],
                 'Los borradores de textos son lo que mejor hace la IA. Las decisiones, las firmas y los pagos son cosa tuya.',
                 'La IA escribe el borrador. Tú lo revisas.'),
                ('¿Qué no deberías pegar nunca en un chat de IA?',
                 [('La lista de tus clientes con sus teléfonos y direcciones', True, False),
                  ('El horario de tu negocio', False, False),
                  ('Una pregunta sobre cómo escribir un aviso', False, True),
                  ('El nombre de tu pueblo', False, True)],
                 'Los datos personales de tus clientes y trabajadores no se comparten. Si necesitas ayuda con un texto, cambia los nombres por [cliente] y quita los números.',
                 'No des los datos de tus clientes a la IA.'),
            ]),
            ('texto',
             '<p><label for="reflexion-6-1"><b>Tu reflexión en una línea:</b> ¿qué tarea de tu trabajo vas a probar a hacer con ayuda de la IA, y qué vas a revisar siempre tú?</label></p>'
             '<p><textarea id="reflexion-6-1" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-6-1-f"><b>Escribe una frase:</b> ¿en qué te puede ayudar la IA en tu trabajo?</label></p>'
             '<p><textarea id="reflexion-6-1-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('la-formula', 'La fórmula: quién eres, qué quieres, cómo lo quieres'), ('asistentes-y-agentes', 'Asistentes y agentes')],
}
