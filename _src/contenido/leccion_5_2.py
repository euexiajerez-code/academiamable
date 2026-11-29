# Lección 5.2 · Datos personales y privacidad
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Fuentes comprobadas a 29/11/2026: RGPD (Reglamento (UE) 2016/679) y Ley Orgánica 3/2018 (LOPDGDD);
# AEPD, decálogo «Cuidado con lo que le confIAs» (27/01/2026) y guía sobre uso de imágenes de terceros
# en sistemas de IA (actualizada en enero de 2026); AEPD, Canal prioritario; INCIBE, 017 (8:00-23:00,
# todos los días; WhatsApp 900 116 117; Telegram @INCIBE017; asesora, no recoge denuncias).
# Derecho a la propia imagen: Ley Orgánica 1/1982; en julio de 2026 el Gobierno remitió al Congreso un
# proyecto de ley orgánica que la sustituiría (no consta aprobado a esta fecha).

LECCION = {
    'id': 'datos-y-privacidad',
    'modulo': 5,
    'num': '5.2',
    'titulo': 'Datos personales y privacidad',
    'minutos': 25,
    'descripcion': 'Qué datos personales no debes contarle nunca a una IA, cómo pedirle ayuda sin dar tus datos ni los de otros y qué derechos tienes. Lección 5.2 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Marisa tiene 44 años y es auxiliar de ayuda a domicilio en Salvaleón. Cada mañana va a casa de Rosario, una vecina de 86 años que vive sola. Esta semana a Rosario le han dado el informe del hospital y un papel con cinco medicinas nuevas, y está hecha un lío.</p>'
             '<p>Marisa piensa: «Le hago una foto al informe, se lo paso a la IA y que me haga un horario de pastillas bien clarito». Ya tiene el móvil en la mano cuando se fija en lo que sale en la foto: el nombre completo de Rosario, su DNI, su dirección, su número de la Seguridad Social y todo lo que le pasa de salud. Y no es suyo: es de Rosario.</p>'
             '<p>Marisa no quiere dejar de usar la IA, que le ahorra mucho tiempo. Quiere saber cómo pedirle ayuda sin regalar los datos de nadie. Eso es lo que vas a aprender en esta lección.</p>',
             '<p>Marisa tiene 44 años.</p>'
             '<p>Cuida a Rosario, una vecina mayor de Salvaleón.</p>'
             '<p>Rosario tiene un informe del hospital y medicinas nuevas.</p>'
             '<p>Marisa quiere hacer una foto al informe y pasársela a la IA.</p>'
             '<p>Pero en el informe salen el nombre, el DNI y la salud de Rosario.</p>'
             '<p>En esta lección vas a aprender qué datos no se le dan a una IA.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'datos-y-privacidad-contar', 'titulo': '¿Se lo cuentas a la IA?',
                'intro': '<p>Antes de escribirle algo a una IA, piensa en el tablón de anuncios del ayuntamiento: lo que no pondrías ahí, no lo escribas en un chat. Coloca cada cosa: se puede contar, se puede contar pero quitando antes nombres y números, o no se cuenta nunca. El primero lo tienes resuelto.</p>',
                'intro_f': '<p>¿Qué le puedes contar a una IA? Pon cada cosa en su grupo: se puede contar, solo sin nombres, o nunca.</p>',
                'categorias': [
                    {'id': 'si', 't': 'Se puede contar', 'd': 'No dice quién eres', 'p': 'Adelante: no hay nada que te identifique a ti ni a nadie.'},
                    {'id': 'sin', 't': 'Solo sin nombres', 'd': 'Quita antes nombres y números, o invéntalos', 'p': 'Cuéntalo como un caso inventado: «una señora de 86 años», no «Rosario, de la calle tal».'},
                    {'id': 'nunca', 't': 'Nunca se cuenta', 'd': 'Claves, números y datos de otros', 'p': 'Esto no lo necesita ninguna IA. Si alguien te lo pide, desconfía.'}],
                'items': [
                    {'t': 'La contraseña o la clave de tu banco', 'tf': 'La clave del banco', 'c': 'nunca', 'f': True,
                     'x': 'Una clave no se le da a nadie: ni a una IA, ni a quien te llame diciendo que es del banco. Ninguna IA la necesita para ayudarte.',
                     'xf': 'Nunca. Tu clave no se la das a nadie.'},
                    {'t': 'Que tienes un bar y quieres un cartel de tapas', 'tf': 'Que quieres un cartel para tu bar', 'c': 'si', 'f': True,
                     'x': 'Es lo que la IA necesita saber para ayudarte, y no dice nada privado de ti.',
                     'xf': 'Sí. No dice nada privado.'},
                    {'t': 'El número de tu DNI', 'tf': 'Tu DNI', 'c': 'nunca', 'f': True,
                     'x': 'Con tu DNI y poco más alguien podría hacerse pasar por ti. Para pedirle que te ayude con un formulario, escribe [DNI] en su lugar.',
                     'xf': 'Nunca. Escribe [DNI] en su lugar.'},
                    {'t': 'El informe médico de Rosario, con su nombre', 'tf': 'El informe médico de una vecina', 'c': ['sin', 'nunca'], 'f': True,
                     'x': 'Los datos de salud están especialmente protegidos, y además son de otra persona. Como mucho, copia solo la frase que no entiendes, sin nombre ni números. Y las dudas de medicinas, a su médico o a la farmacia.',
                     'xf': 'Solo sin nombre. Las medicinas, con el médico.'},
                    {'t': 'El PIN de la tarjeta o el código que te llega por SMS', 'tf': 'El PIN o el código del SMS', 'c': 'nunca', 'f': True,
                     'x': 'El código del SMS sirve para confirmar pagos. Quien lo tenga puede sacar dinero en tu nombre. Ni a una IA, ni a nadie.',
                     'xf': 'Nunca. Con ese código te pueden robar.'},
                    {'t': 'Una receta de migas para ocho personas', 'tf': 'Una receta de migas', 'c': 'si', 'f': True,
                     'x': 'Nada privado: pregunta lo que quieras.',
                     'xf': 'Sí. Es una receta.'},
                    {'t': 'Tu número de cuenta (IBAN)', 'c': 'nunca',
                     'x': 'No lo necesita para explicarte una carta del banco. Si te ayuda con un recibo, escribe [mi cuenta] en su lugar.'},
                    {'t': 'Una foto de los niños de la clase de tu hijo', 'c': 'nunca',
                     'x': 'Son imágenes de otras personas, y además menores. La Agencia Española de Protección de Datos pide no usar imágenes de otros para crear contenido con IA, y menos de menores.'},
                    {'t': 'Un problema con un vecino, contado sin nombres ni calle', 'c': ['si', 'sin'],
                     'x': 'Si ya lo cuentas sin nombres, se puede. Es justo lo que recomienda la AEPD: describir un caso ficticio para no dar detalles que permitan identificar a nadie.'},
                    {'t': 'Tu dirección y a qué horas no hay nadie en casa', 'c': 'nunca',
                     'x': 'Juntos, esos dos datos son una invitación. No los escribas en ningún chat ni red social.'},
                    {'t': 'Una carta del banco, después de tapar tu nombre y tus números', 'c': ['sin', 'si'],
                     'x': 'Bien hecho: así puedes pedir que te la explique. Antes de mandar la foto, comprueba que no se ve nada en la esquina ni al pie.'},
                    {'t': 'La lista de socios de la asociación con nombres y teléfonos', 'c': 'nunca',
                     'x': 'Son datos de otras personas que te confiaron a la asociación para otra cosa. Para ordenar listas, quita antes los datos o usa las herramientas que tu entidad haya aprobado.'},
                    {'t': 'Cómo te sientes estos días, para que te ayude a ordenar las ideas', 'c': ['sin', 'si'],
                     'x': 'Puedes pedirle ideas generales, sin datos que te identifiquen. Pero si lo estás pasando mal, habla con una persona: tu médico o alguien de confianza. La AEPD también lo recomienda.'},
                ],
                'reto': {'t': 'Ahora tú: escribe algo que te gustaría preguntarle a una IA y piensa en qué grupo va.', 'tf': '¿Qué le quieres preguntar a la IA?', 'ph': 'por ejemplo, qué significa una palabra de la carta de la luz'}}),
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Un [[dato personal|Cualquier información sobre una persona que permite saber quién es: su nombre, su cara, su DNI, su dirección, su voz…]] es cualquier información que permite saber quién es una persona: el nombre, el DNI, la dirección, el teléfono, una foto de su cara, su voz. Hay algunos más delicados todavía, como los de salud, que la ley protege de forma especial.</p>'
             '<p>Cuando escribes en un chat de IA, lo que escribes viaja a los ordenadores de la empresa que lo hace. Según la herramienta y tus ajustes, se puede guardar en tu historial, pueden leerlo personas que revisan el servicio y puede usarse para [[entrenar|Enseñar a la IA con ejemplos para que aprenda. A veces, con las conversaciones de la gente.]] a la IA. Por eso la regla es sencilla: <b>pide ayuda con el caso, no con los datos</b>. «Una señora de 86 años toma estas medicinas», no «Rosario Pérez, DNI tal».</p>'
             '<p>En Europa te protege el [[RGPD|Reglamento General de Protección de Datos: la norma europea que dice cómo se pueden usar los datos de las personas.]], y en España, además, la Ley Orgánica 3/2018 de protección de datos. Te dan derechos: saber qué datos tiene de ti una empresa, corregirlos, pedir que los borre u oponerte a que los use. Quien vigila que se respeten es la Agencia Española de Protección de Datos (AEPD). Y tu imagen tiene su propia protección: nadie puede usar tu cara ni tu voz sin tu permiso, y tú tampoco las de otros.</p>',
             '<h3>La idea clave</h3>'
             '<p>Un dato personal dice quién eres.</p>'
             '<p>Por ejemplo: tu nombre, tu DNI, tu cara o tu teléfono.</p>'
             '<p>Lo que escribes en la IA va a una empresa. La empresa lo puede guardar.</p>'
             '<p>Cuenta el caso, sin nombres.</p>'
             '<p>Por ejemplo: «una señora de 86 años». No digas su nombre.</p>'
             '<p>Hay leyes que protegen tus datos.</p>'
             '<p>Nadie puede usar tu cara sin tu permiso. Tú tampoco la de otros.</p>'),
            ('dos',
             '<h3>Así sí</h3><ul class="lista-ok"><li>Cuenta el caso inventando o quitando los nombres.</li><li>Escribe [DNI], [cuenta] o [dirección] donde vaya el dato.</li><li>Tapa nombres y números antes de hacer la foto a una carta.</li><li>Mira en los ajustes del chat si puedes borrar el historial o pedir que no use tus conversaciones para entrenar.</li><li>En el trabajo, usa solo las herramientas que tu empresa o tu asociación permitan.</li></ul>'
             '<h3>Así no</h3><ul><li>Claves, PIN y códigos que te llegan por SMS.</li><li>DNI, número de cuenta, tarjeta o Seguridad Social.</li><li>Informes médicos con nombre, tuyos o de otros.</li><li>Fotos, audios o vídeos de otras personas sin su permiso, y menos de niños.</li><li>Listas de clientes, socios o usuarios.</li><li>Tu dirección junto a cuándo estás fuera.</li></ul>',
             '<h3>Así sí</h3><ul class="lista-ok"><li>Cuenta el caso sin nombres.</li><li>Escribe [DNI] en vez de tu DNI.</li><li>Tapa tu nombre en las cartas.</li></ul>'
             '<h3>Así no</h3><ul><li>Claves y PIN.</li><li>DNI y número de cuenta.</li><li>Informes médicos con nombre.</li><li>Fotos de otras personas.</li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'datos-y-privacidad-mitos', 'titulo': 'Mitos sobre tus datos y la IA',
                'intro': '<p>Sobre los datos se oyen muchas cosas, unas verdad y otras no. Ve carta a carta y di qué crees. Cuando dudes, dilo: las que fallas estando seguro son las que más enseñan.</p>',
                'intro_f': '<p>¿Verdad o mito? Lee cada carta y elige.</p>',
                'cartas': [
                    {'t': 'Lo que escribes en un chat de IA lo puede guardar la empresa que lo hace.', 'tf': 'La empresa de la IA puede guardar lo que escribes.', 'v': True, 'f': True,
                     'x': 'Depende de la herramienta y de tus ajustes, pero muchas guardan el historial y algunas lo usan para mejorar el servicio. Mira los ajustes de privacidad de la tuya.',
                     'xf': 'Verdad. Mira los ajustes de tu chat.'},
                    {'t': 'Si la IA es gratis, no pasa nada con mis datos.', 'tf': 'Si es gratis, mis datos no importan.', 'v': False, 'f': True,
                     'x': 'Gratis o de pago, lo que escribes sale de tu móvil. En muchos servicios gratis, tus datos y tus conversaciones son parte de cómo se paga el servicio.',
                     'xf': 'Mito. Gratis o no, cuida tus datos.'},
                    {'t': 'Una foto de la cara de una persona es un dato personal.', 'tf': 'Una foto de una cara es un dato personal.', 'v': True, 'f': True,
                     'x': 'Si se reconoce a la persona, sí. Y la voz también. Por eso subir la foto de otro a una IA ya es usar sus datos.',
                     'xf': 'Verdad. La cara dice quién eres.'},
                    {'t': 'Si una foto está en Facebook, puedo subirla a una IA y hacer con ella lo que quiera.', 'tf': 'Si una foto está en internet, puedo hacer lo que quiera con ella.', 'v': False, 'f': True,
                     'x': 'La AEPD lo deja claro: que alguien comparta una foto no es un permiso para meterla en una IA, transformarla o difundir lo que salga. Pide permiso.',
                     'xf': 'Mito. Tienes que pedir permiso.'},
                    {'t': 'Puedo pedirle a una empresa que me diga qué datos tiene de mí.', 'tf': 'Puedo preguntar a una empresa qué datos tiene de mí.', 'v': True, 'f': True,
                     'x': 'Es tu derecho de acceso. También puedes pedir que los corrija o que los borre. Si no te hace caso, puedes reclamar a la AEPD.',
                     'xf': 'Verdad. Es tu derecho.'},
                    {'t': 'Si por error he dado mi clave, ya no hay nada que hacer.', 'v': False,
                     'x': 'Sí hay: cámbiala cuanto antes, llama a tu banco por el teléfono de siempre y, si tienes dudas, llama al 017 de INCIBE, que es gratis y confidencial.'},
                    {'t': 'Puedo inventarme los nombres del caso para que la IA me ayude sin dar datos reales.', 'v': True,
                     'x': 'Es una de las recomendaciones de la AEPD: describe un caso ficticio. La IA te ayuda igual.'},
                    {'t': 'Con la ventana de incógnito del navegador, la empresa de la IA no ve lo que escribo.', 'v': False,
                     'x': 'El incógnito solo evita que se guarde el historial en tu móvil u ordenador. Lo que escribes llega igual a la empresa.'},
                    {'t': 'Los datos de salud tienen una protección especial en la ley.', 'v': True,
                     'x': 'El RGPD los pone entre los datos más delicados, junto a otros como la religión, las ideas políticas o la orientación sexual.'},
                    {'t': 'Mi banco me puede pedir la clave por WhatsApp si es urgente.', 'v': False,
                     'x': 'Ningún banco te pide la clave por mensaje ni por teléfono. Si te la piden, es una estafa: cuelga y llama tú a tu banco.'},
                ]}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<p>Esta es la segunda parte de la tarea del módulo 5: tu lista de lo que no compartir nunca.</p>'
             '<ol><li>Abre el chat de IA que uses (ChatGPT, Gemini, Claude o Copilot) y busca sus <b>Ajustes</b> o <b>Configuración</b>. Mira si hay algo sobre el historial, sobre «mejorar el modelo» o sobre conversaciones temporales. Cada herramienta lo llama de una forma; si no lo encuentras, pregúntale al propio chat: <q>¿Dónde puedo borrar mi historial y elegir que no uses mis conversaciones?</q></li>'
             '<li>Haz la prueba de Marisa con un caso inventado. Escribe: <q>Una señora de 86 años tiene que tomar una pastilla con el desayuno, otra a mediodía y otra antes de dormir. Hazme una tabla grande y clara para pegarla en la nevera.</q> Fíjate: no ha hecho falta ningún dato real.</li>'
             '<li>Ahora escribe en un papel o en las notas del móvil tu lista: <b>las 5 cosas que no le cuento nunca a una IA</b>. Puedes copiar ideas de esta lección, pero ponlas con tus palabras.</li>'
             '<li>Pégala donde la veas, o mándatela a ti mismo por WhatsApp.</li></ol>'
             '<p>Si no quieres usar ninguna IA todavía, haz solo los pasos 3 y 4: la lista sirve igual para el teléfono, el correo y las redes sociales.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Abre el chat de IA. Busca los <b>Ajustes</b>.</li>'
             '<li>Mira si puedes borrar lo que has escrito.</li>'
             '<li>Escribe en un papel 5 cosas que no le cuentas nunca a una IA.</li>'
             '<li>Por ejemplo: tu clave del banco.</li>'
             '<li>Pon el papel en un sitio donde lo veas.</li></ol>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
            ('info',
             '<h3>Si algo sale mal</h3>'
             '<ul><li><b>Has dado una clave o un código:</b> cámbialo enseguida y llama a tu banco o al servicio afectado por su teléfono de siempre.</li>'
             '<li><b>Dudas de seguridad o crees que te han engañado:</b> llama al <b>017</b>, la Línea de Ayuda en Ciberseguridad de INCIBE. Es gratis y confidencial, atiende todos los días de 8:00 a 23:00, y también por WhatsApp en el 900 116 117. Te asesora; para denunciar, ve a la Policía Nacional o a la Guardia Civil.</li>'
             '<li><b>Una empresa no te hace caso con tus datos:</b> puedes reclamar ante la AEPD, en aepd.es.</li>'
             '<li><b>Alguien ha publicado fotos o vídeos sexuales o violentos de una persona sin permiso:</b> la AEPD tiene un Canal prioritario para pedir que se retiren. Lo encuentras en su web.</li></ul>'
             '<p>Esto es información para orientarte, no asesoramiento legal. Para tu caso concreto, consulta la fuente oficial.</p>',
             '<h3>Si algo sale mal</h3>'
             '<ul><li>Has dado tu clave: cámbiala. Llama a tu banco.</li>'
             '<li>Tienes dudas: llama al <b>017</b>. Es gratis.</li>'
             '<li>Te han engañado: ve a la Policía o a la Guardia Civil.</li></ul>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Cuidar los datos no es dejar de usar la IA: es saber qué le das.</p>'
             '<ul><li><b>En el trabajo:</b> nada de listas de clientes, nóminas ni datos de usuarios en un chat gratis. Pregunta en tu empresa qué herramientas se pueden usar y con qué datos: seguir esas normas te ayuda a cumplir la ley de protección de datos.</li>'
             '<li><b>En casa:</b> para que te explique una carta del banco o de la luz, copia solo el párrafo que no entiendes o tapa tu nombre, tu dirección y tus números antes de hacer la foto.</li>'
             '<li><b>En el pueblo o la asociación:</b> para el cartel o el resumen de la actividad, la IA no necesita los nombres de nadie. Y si queréis publicar fotos de socios o de chavales, pedid antes el permiso por escrito.</li></ul>',
             '<ul><li><b>En el trabajo:</b> no pongas datos de clientes en la IA.</li>'
             '<li><b>En casa:</b> tapa tu nombre y tus números en las cartas.</li>'
             '<li><b>En el pueblo:</b> pide permiso antes de usar fotos de otros.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Las personas que más se aprovechan de los datos ajenos buscan a quien no sabe. Enséñale tu lista de «lo que no comparto nunca» a alguien de tu familia, sobre todo a los más mayores y a los más jóvenes, y pregúntale qué añadiría.</p>'
             '<p>Si quieres, mándanos por WhatsApp tu lista y te la comentamos.</p>',
             '<p>Enseña tu lista a una persona de tu familia.</p><ul><li>Pregúntale qué añadiría.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'datos-y-privacidad-explica', 'titulo': 'Explícaselo a…', 'tema': 'lo que no se le cuenta nunca a una IA',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tu lista. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe lo que no se cuenta nunca. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Lo primero que no se cuenta nunca', 'lf': 'Nunca cuento…', 'ph': 'las claves, el PIN y los códigos que llegan por SMS'},
                    {'l': 'Lo segundo', 'lf': 'Tampoco cuento…', 'ph': 'el DNI y el número de la cuenta del banco'},
                    {'l': 'Y un truco para pedir ayuda sin dar datos', 'ph': 'contar el caso sin nombres, como «una señora de 86 años»'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('¿Qué es un dato personal?',
                 [('Cualquier información que permite saber quién es una persona', True, False),
                  ('Solo el número del DNI', False, False),
                  ('Lo que guardas en un cajón con llave', False, True),
                  ('Solo lo que escribes a mano', False, True)],
                 'El nombre, la cara, la voz, la dirección, el teléfono, el DNI… Todo lo que permite saber quién eres es un dato personal.',
                 'Es lo que dice quién eres: tu nombre, tu cara, tu DNI.'),
                ('Quieres que la IA te explique el informe médico de tu madre. ¿Qué haces?',
                 [('Copio solo la frase que no entiendo, sin nombre ni números, y las dudas las consulto con su médico', True, False),
                  ('Le hago una foto entera al informe y se la mando tal cual', False, False),
                  ('Le doy también el DNI de mi madre para que lo entienda mejor', False, True),
                  ('Lo subo al grupo de la familia para que lo vean todos', False, True)],
                 'Los datos de salud son de los más delicados, y además son de otra persona. Pide ayuda con el texto, sin datos, y deja las decisiones de salud a su médico.',
                 'Copio solo la frase, sin el nombre. Las dudas, al médico.'),
                ('Te llega un mensaje: «Soy del banco, dime el código que te acaba de llegar por SMS». ¿Qué haces?',
                 [('No lo doy, cuelgo y llamo yo a mi banco al teléfono de siempre', True, False),
                  ('Se lo doy, porque dice que es del banco', False, False),
                  ('Le pregunto a una IA si se lo doy', False, True),
                  ('Se lo doy solo si me lo pide con educación', False, True)],
                 'Ningún banco te pide claves ni códigos por mensaje o por teléfono. Si tienes dudas, el 017 de INCIBE te asesora gratis.',
                 'No lo doy. Llamo yo a mi banco.'),
            ]),
            ('texto',
             '<p><label for="reflexion-5-2"><b>Tu reflexión en una línea:</b> ¿qué dato tuyo te costaría más recuperar si lo perdieras, y cómo lo vas a cuidar?</label></p>'
             '<p><textarea id="reflexion-5-2" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-5-2-f"><b>Escribe una frase:</b> ¿qué no le vas a contar nunca a una IA?</label></p>'
             '<p><textarea id="reflexion-5-2-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('en-casa-y-tramites', 'En casa y en trámites'), ('derechos-de-autor', 'Derechos de autor')],
}
