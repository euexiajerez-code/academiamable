# Lección 5.4 · Bulos y vídeos falsos
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Fuentes comprobadas a 29/11/2026: Reglamento (UE) 2024/1689 de IA, art. 50 (etiquetado de
# ultrasuplantaciones desde el 2/08/2026; el Reglamento (UE) 2026/1744 da a los proveedores de sistemas
# generativos ya comercializados hasta el 2/12/2026 para el marcado legible por máquina);
# INCIBE, 017 (8:00-23:00, todos los días; WhatsApp 900 116 117); AEPD, «Los deepfakes no son una broma»
# (17/03/2026) y Canal prioritario; verificadores españoles miembros verificados de la European Fact-Checking
# Standards Network (EFCSN): EFE Verifica, Infoveritas, Maldita.es, Newtral y Verificat (en orden alfabético,
# sin preferencia).

LECCION = {
    'id': 'bulos-y-videos-falsos',
    'modulo': 5,
    'num': '5.4',
    'titulo': 'Bulos y vídeos falsos',
    'minutos': 25,
    'descripcion': 'Cómo reconocer bulos, vídeos falsos y voces clonadas con IA, cómo comprobar una noticia o una foto en dos minutos y qué hacer si te llega una. Lección 5.4 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Concha tiene 71 años, despachó cuarenta años en la tienda de ultramarinos de su familia y vive en Valle de Santa Ana. Es la reina del grupo de WhatsApp de las amigas del pueblo: si hay algo nuevo, ella lo sabe primero. Un martes por la mañana le llegan dos cosas.</p>'
             '<p>La primera, un vídeo en el que un presentador muy famoso de la tele cuenta que con 250 euros se pueden ganar 3.000 en un mes «con un sistema que los bancos no quieren que conozcas». La segunda, un mensaje con muchas mayúsculas: «¡¡URGENTE!! El Gobierno da una paga extra de 500 euros a los jubilados. Rellena tus datos aquí antes de que lo borren. ¡Pásalo!». Concha ya tiene el dedo encima del botón de reenviar.</p>'
             '<p>Pero algo le chirría: el presentador parpadea raro y la voz no va del todo con la boca. ¿Y si es mentira? ¿Y si hace caer a sus amigas? En esta lección vas a aprender a comprobarlo antes de compartir.</p>',
             '<p>Concha tiene 71 años. Vive en Valle de Santa Ana.</p>'
             '<p>Le llega un vídeo de un presentador famoso.</p>'
             '<p>El presentador dice que puedes ganar mucho dinero muy rápido.</p>'
             '<p>También le llega un mensaje: «Paga extra para jubilados. ¡Pásalo!».</p>'
             '<p>Concha quiere reenviarlo a sus amigas. Pero tiene dudas.</p>'
             '<p>En esta lección vas a aprender a saber si algo es falso.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'ensena-a-la-maquina', 'id': 'bulos-y-videos-falsos-maquina', 'titulo': 'Enséñale a oler un bulo',
                'intro': '<p>Los bulos se parecen mucho entre sí: prisas, mayúsculas, «compártelo», promesas de dinero y ninguna fuente que se pueda comprobar. Enséñale a la máquina con estos mensajes y mira en qué palabras se fija. Después, ponla a prueba con mensajes nuevos.</p>',
                'intro_f': '<p>Vas a enseñar a una máquina. Di si cada mensaje huele a bulo o parece fiable. Después, la máquina adivina mensajes nuevos.</p>',
                'clases': [{'id': 'bulo', 't': 'Huele a bulo'}, {'id': 'fiable', 't': 'Parece fiable'}],
                'ejemplos': [
                    {'t': '¡¡URGENTE!! Paga extra de 500 euros para jubilados. Rellena tus datos en el enlace y compártelo antes de que lo borren.', 'c': 'bulo', 'f': True,
                     'x': 'mete prisa, pide compartir y pide tus datos en un enlace. Las ayudas de verdad se anuncian en webs oficiales y no se piden por WhatsApp.',
                     'xf': 'mete prisa y pide tus datos. Es un bulo.'},
                    {'t': 'El ayuntamiento informa: el mercadillo del jueves se traslada a la plaza por obras. Más información en la web del ayuntamiento.', 'c': 'fiable', 'f': True,
                     'x': 'dice quién informa, no mete prisa y te dice dónde comprobarlo.',
                     'xf': 'dice quién lo informa y dónde mirarlo.'},
                    {'t': 'Vídeo de un famoso presentador: invierte 250 euros y gana 3.000 en un mes. Plazas limitadas, invierte ya.', 'c': 'bulo', 'f': True,
                     'x': 'nadie serio promete ganar tanto tan rápido. Las caras y las voces de famosos se falsifican con IA para estafas de inversión.',
                     'xf': 'promete mucho dinero rápido. Es mentira.'},
                    {'t': 'Tu centro de salud informa: la campaña de vacunación empieza el lunes. Pide cita en el teléfono de siempre o en la web oficial.', 'c': 'fiable', 'f': True,
                     'x': 'te manda a los canales de siempre, que puedes comprobar tú.',
                     'xf': 'te manda al teléfono de siempre.'},
                    {'t': 'Audio de un médico: el agua con limón cura el cáncer. Los medios no lo cuentan. ¡Compártelo con todos tus contactos!', 'c': 'bulo', 'f': True,
                     'x': 'promete una cura milagro, dice que «los medios no lo cuentan» y pide compartir. Para salud, tu médico.',
                     'xf': 'promete curar con limón. Es un bulo.'},
                    {'t': 'Según la web oficial de la Junta, el plazo para pedir la ayuda abre el día 3. Puedes consultarlo en su web o en tu ayuntamiento.', 'c': 'fiable', 'f': True,
                     'x': 'cita una fuente oficial que puedes comprobar tú mismo.',
                     'xf': 'dice que está en la web oficial.'},
                    {'t': 'Foto de hoy: la plaza del pueblo inundada. ¡Compártelo urgente, los medios no lo cuentan!', 'c': 'bulo',
                     'x': 'una foto sin fuente y con prisas puede ser de otro sitio o de otro año. Búscala con la búsqueda inversa de imágenes.'},
                    {'t': 'Noticia del periódico provincial, con el nombre de la periodista y la fecha. Lo informan también otros medios y la web oficial.', 'c': 'fiable',
                     'x': 'tiene autora, fecha y fuentes, y lo cuentan varios medios. Aun así, si es importante, compruébalo.'},
                ],
                'pruebas': [
                    {'t': 'URGENTE: paga extra para jubilados, rellena tus datos en el enlace y compártelo.', 'c': 'bulo', 'f': True},
                    {'t': 'El ayuntamiento informa del horario de la piscina. Más información en la web del ayuntamiento.', 'c': 'fiable', 'f': True},
                    {'t': 'Un famoso presentador te dice cómo ganar 3.000 euros. Invierte ya, plazas limitadas.', 'c': 'bulo', 'f': True},
                    {'t': 'Según la web oficial, la campaña empieza el lunes. Pide cita en el teléfono de siempre.', 'c': 'fiable'},
                    {'t': 'Los medios no lo cuentan: el limón lo cura todo. ¡Compártelo!', 'c': 'bulo'},
                ]}),
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Un [[bulo|Mentira que se difunde haciéndose pasar por noticia, casi siempre por WhatsApp o redes sociales.]] es una mentira disfrazada de noticia. Siempre ha habido, pero ahora la IA permite hacerlos mucho más creíbles: fotos de cosas que nunca pasaron, vídeos de famosos diciendo lo que nunca dijeron y audios con la voz de cualquiera. A estos vídeos y audios falsos se les llama [[deepfakes|Vídeos, fotos o audios falsos hechos con IA que imitan a una persona real. En español también se dice «ultrasuplantación».]]. Con unos segundos de tu voz sacados de un vídeo, se puede imitar y llamar a tu familia pidiendo dinero.</p>'
             '<p>Los bulos funcionan porque juegan con lo que sentimos: miedo, rabia, prisa o ganas de ayudar. Por eso, el primer truco no es tecnológico: <b>cuando algo te remueve mucho, para</b>. Antes de compartir, hazte cuatro preguntas: ¿quién lo dice?, ¿dónde más lo dicen?, ¿cuándo pasó? y ¿qué quiere que haga (pagar, dar datos, compartir)?</p>'
             '<p>La ley también ayuda. Desde agosto de 2026, el Reglamento europeo de IA obliga a etiquetar como artificiales los deepfakes y a que las herramientas de IA marquen lo que crean (a las que ya existían se les da de plazo hasta el 2 de diciembre de 2026). Algunas redes ya ponen avisos como «Hecho con IA». Pero ojo: quien quiere engañarte no lo etiqueta. <b>Que no lleve etiqueta no quiere decir que sea verdad.</b></p>',
             '<h3>La idea clave</h3>'
             '<p>Un bulo es una mentira que parece una noticia.</p>'
             '<p>La IA puede hacer fotos y vídeos falsos.</p>'
             '<p>También puede copiar la voz de una persona.</p>'
             '<p>Los bulos te asustan o te meten prisa.</p>'
             '<p>Antes de compartir, para y piensa.</p>'
             '<p>Pregúntate: ¿quién lo dice? ¿Lo dicen en otro sitio?</p>'
             '<p>Algunos vídeos de IA llevan un aviso. Los falsos, casi nunca.</p>'),
            ('dos',
             '<h3>Huele a bulo</h3><ul><li>Prisas, mayúsculas y «¡compártelo antes de que lo borren!».</li><li>«Los medios no lo cuentan» o «los bancos no quieren que lo sepas».</li><li>Dinero fácil, curas milagro o regalos por sorpresa.</li><li>Te pide datos, un pago o que pinches en un enlace.</li><li>No dice quién lo informa ni dónde comprobarlo.</li><li>En vídeos: boca que no va con la voz, parpadeos raros, cara que se emborrona al girarse, voz plana.</li></ul>'
             '<h3>Cómo comprobarlo</h3><ul class="lista-ok"><li><b>Fuente oficial:</b> busca la noticia en la web de quien supuestamente la dice (Gobierno, Junta, ayuntamiento, Seguridad Social, tu banco).</li><li><b>Otros medios:</b> si es verdad e importante, lo cuentan varios.</li><li><b>Búsqueda inversa de imágenes:</b> con Google Lens, Bing o TinEye, por ejemplo, ves dónde y cuándo salió antes esa foto.</li><li><b>Verificadores:</b> en España, EFE Verifica, Infoveritas, Maldita.es, Newtral o Verificat publican desmentidos; busca la frase del bulo y «bulo».</li><li><b>Llama tú:</b> si un audio de un familiar te pide dinero, cuelga y llámale a su número de siempre.</li></ul>',
             '<h3>Huele a bulo</h3><ul><li>Te mete prisa.</li><li>Dice «compártelo».</li><li>Promete dinero fácil.</li><li>Te pide tus datos.</li></ul>'
             '<h3>Cómo comprobarlo</h3><ul class="lista-ok"><li>Búscalo en la web oficial.</li><li>Mira si lo dicen otros periódicos.</li><li>Si un familiar te pide dinero, llámale tú.</li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'bulos-y-videos-falsos-sirve', 'titulo': '¿Sirve para saber si es un bulo?',
                'etiquetas': {'si': 'Sirve', 'no': 'No sirve', 'fsi': 'sirve', 'fno': 'no sirve'},
                'pregunta': '¿Te ayuda a saber si es un bulo o un vídeo falso?',
                'preguntaf': '¿Te ayuda a saber si es falso?',
                'intro': '<p>Hay formas de comprobar que funcionan y otras que solo nos dan tranquilidad. ¿Cuál es cuál? Ve carta a carta.</p>',
                'intro_f': '<p>¿Esto te ayuda a saber si algo es falso? Lee cada carta y elige.</p>',
                'cartas': [
                    {'t': 'Buscar la noticia en la web oficial de quien supuestamente la dice.', 'tf': 'Buscarlo en la web oficial.', 'v': True, 'f': True,
                     'x': 'Si el Gobierno diera una paga extra, estaría en su web oficial y en todos los periódicos, no solo en un WhatsApp.',
                     'xf': 'Sirve. Lo de verdad está en la web oficial.'},
                    {'t': 'Que te lo haya mandado alguien de confianza.', 'tf': 'Que te lo mande una amiga.', 'v': False, 'f': True,
                     'x': 'Tu amiga no miente: se lo ha creído. Los bulos viajan justo así, de persona de confianza en persona de confianza.',
                     'xf': 'No sirve. Tu amiga también se lo ha creído.'},
                    {'t': 'Hacer una búsqueda inversa de la foto para ver dónde salió antes.', 'tf': 'Buscar la foto en internet para ver de dónde es.', 'v': True, 'f': True,
                     'x': 'Muchas fotos de «hoy» son de otro año o de otro país. La búsqueda inversa te lo enseña en un minuto.',
                     'xf': 'Sirve. Así ves si la foto es antigua.'},
                    {'t': 'Que en el vídeo salgan la cara y la voz de alguien famoso.', 'tf': 'Que salga un famoso.', 'v': False, 'f': True,
                     'x': 'La cara y la voz de los famosos son de lo más fácil de imitar con IA, porque hay muchísimos vídeos suyos. Es justo el cebo de las estafas de inversión.',
                     'xf': 'No sirve. La IA imita a los famosos.'},
                    {'t': 'Si un audio de tu nieto te pide dinero, colgar y llamarle tú a su número de siempre.', 'tf': 'Llamar tú a tu nieto a su número de siempre.', 'v': True, 'f': True,
                     'x': 'Es la prueba más segura contra las voces clonadas. Algunas familias acuerdan además una palabra clave para estos casos.',
                     'xf': 'Sirve. Llama tú, a su número de siempre.'},
                    {'t': 'Que lo hayan compartido miles de personas.', 'v': False,
                     'x': 'Lo que más se comparte no es lo más verdadero: es lo que más remueve. Los bulos suelen correr más que las noticias.'},
                    {'t': 'Mirar si los verificadores profesionales ya lo han desmentido.', 'v': True,
                     'x': 'Busca en internet la frase principal del mensaje y la palabra «bulo». Si es un bulo conocido, lo encontrarás desmentido.'},
                    {'t': 'Que no lleve ninguna etiqueta de «Hecho con IA».', 'v': False,
                     'x': 'La ley obliga a etiquetar los deepfakes, pero quien quiere estafarte no la cumple. La falta de etiqueta no prueba nada.'},
                    {'t': 'Fijarte en si la boca va a destiempo de la voz o la cara se emborrona al girarse.', 'v': True,
                     'x': 'Es una pista útil, pero no una prueba: los vídeos falsos mejoran cada mes. Si hay pistas, comprueba en la fuente.'},
                    {'t': 'Preguntarle a un chat de IA si el vídeo es verdad.', 'v': False,
                     'x': 'Puede darte pistas, pero también se equivoca y a menudo no sabe lo que ha pasado hoy. No basta: busca la fuente oficial o un verificador.'},
                    {'t': 'Mirar la fecha de la noticia y la web donde sale.', 'v': True,
                     'x': 'Una noticia vieja reenviada como nueva es un bulo muy común. Y una web con un nombre parecido al de un periódico conocido, también.'},
                ]}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<ol><li>Busca en tus grupos de WhatsApp una foto o un mensaje que te haya llegado reenviado («Reenviado» o «Reenviado muchas veces» encima del mensaje).</li>'
             '<li>Si es una foto, haz una búsqueda inversa. En el móvil: guarda la foto, abre Google Lens (en la app de Google, el icono de la cámara) y elígela. En el ordenador también puedes usar la búsqueda visual de Bing o TinEye. ¿Sale en otras webs? ¿De qué fecha?</li>'
             '<li>Si es un texto, copia la frase principal y búscala en internet con la palabra <q>bulo</q>. ¿La han desmentido?</li>'
             '<li>Si dice que lo anuncia un organismo (el Gobierno, la Junta, la Seguridad Social), entra en su web oficial y búscalo allí.</li>'
             '<li>Por último, habla con tu familia y acordad una <b>palabra clave</b> que solo sepáis vosotros, para usarla si alguna vez alguien llama o manda un audio pidiendo dinero con prisas.</li></ol>'
             '<p>Si no encuentras nada sospechoso en tus grupos, ¡enhorabuena! Haz la tarea con el mensaje de la paga extra de Concha: búscalo y mira qué sale.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Busca un mensaje reenviado en tu WhatsApp.</li>'
             '<li>Copia la frase más importante.</li>'
             '<li>Búscala en internet con la palabra <q>bulo</q>.</li>'
             '<li>Habla con tu familia. Elegid una palabra secreta.</li>'
             '<li>Si alguien os pide dinero con prisas, preguntad la palabra.</li></ol>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
            ('info',
             '<h3>Si te ha llegado un bulo o un vídeo falso</h3>'
             '<ul><li><b>No lo reenvíes</b>, ni siquiera para preguntar «¿esto es verdad?»: así también corre. Si quieres avisar, manda el desmentido.</li>'
             '<li><b>Si has pinchado, has dado datos o has pagado:</b> llama a tu banco por su teléfono de siempre y al <b>017</b> de INCIBE, gratis y confidencial, todos los días de 8:00 a 23:00 (también por WhatsApp en el 900 116 117). Te orientan sobre qué hacer.</li>'
             '<li><b>Si es una estafa o un delito:</b> guarda capturas y denuncia en la Policía Nacional o en la Guardia Civil.</li>'
             '<li><b>Si es un vídeo o una foto sexual o violenta de una persona, también hecha con IA:</b> la AEPD tiene un Canal prioritario para pedir que se retire. Y denúncialo en la propia red social.</li></ul>'
             '<p>Esto es información para orientarte, no asesoramiento legal. Para tu caso concreto, consulta la fuente oficial.</p>',
             '<h3>Si te llega un bulo</h3>'
             '<ul><li>No lo reenvíes.</li>'
             '<li>Si has dado datos o dinero, llama a tu banco y al <b>017</b>. Es gratis.</li>'
             '<li>Si es una estafa, ve a la Policía o a la Guardia Civil.</li></ul>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Comprobar antes de compartir es lo mejor que puedes hacer por los tuyos:</p>'
             '<ul><li><b>En el trabajo:</b> desconfía de un correo, un audio o una videollamada «del jefe» o de un proveedor que pide un pago urgente o un cambio de cuenta. Confírmalo por otro canal, con el teléfono de siempre.</li>'
             '<li><b>En casa:</b> la palabra clave familiar y el «cuelgo y te llamo yo» te protegen de las voces clonadas. Y si te ofrecen invertir a través de un famoso, es estafa.</li>'
             '<li><b>En el pueblo o la asociación:</b> antes de publicar en el grupo una noticia que alarme (un corte de agua, un incendio, una ayuda), comprobadla en la web del ayuntamiento o de la Junta. Si es falsa, publicad el desmentido.</li></ul>',
             '<ul><li><b>En el trabajo:</b> si te piden un pago urgente, llama tú para comprobarlo.</li>'
             '<li><b>En casa:</b> usa una palabra secreta con tu familia.</li>'
             '<li><b>En el pueblo:</b> comprueba las noticias antes de compartirlas.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Cuéntale a alguien de tu entorno lo que le pasó a Concha y enséñale las cuatro preguntas: ¿quién lo dice?, ¿dónde más lo dicen?, ¿cuándo pasó? y ¿qué quiere que haga? Si tiene WhatsApp, enséñale a mirar el aviso de «Reenviado muchas veces».</p>'
             '<p>Si quieres, mándanos por WhatsApp el bulo más raro que te haya llegado (sin reenviarlo a nadie más) y lo comprobamos juntos.</p>',
             '<p>Cuéntale a una persona lo que le pasó a Concha.</p><ul><li>Dile: antes de compartir, comprueba.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'bulos-y-videos-falsos-explica', 'titulo': 'Explícaselo a…', 'tema': 'cómo saber si algo es un bulo',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Qué es un bulo, en una frase', 'lf': 'Un bulo es…', 'ph': 'una mentira que parece una noticia y te mete prisa'},
                    {'l': 'Cómo comprobarlo', 'lf': 'Para comprobarlo…', 'ph': 'lo busco en la web oficial y miro si lo han desmentido'},
                    {'l': 'Qué hacer con un audio que pide dinero', 'ph': 'colgar y llamar yo a su número de siempre'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('¿Qué es un «deepfake»?',
                 [('Un vídeo, foto o audio falso hecho con IA que imita a una persona real', True, False),
                  ('Una noticia de un periódico de otro país', False, False),
                  ('Un vídeo grabado con poca luz', False, True),
                  ('Un virus que se mete en el móvil', False, True)],
                 'Es una ultrasuplantación: la IA imita la cara, la voz o los gestos de alguien real para que parezca que hizo o dijo algo que nunca hizo.',
                 'Es un vídeo o un audio falso que imita a una persona.'),
                ('Te llega «¡Paga extra para jubilados, rellena tus datos y pásalo!». ¿Qué haces?',
                 [('No lo reenvío y lo busco en la web oficial o en un verificador', True, False),
                  ('Lo reenvío a mis amigas por si es verdad', False, False),
                  ('Relleno mis datos rápido antes de que lo borren', False, True),
                  ('Lo reenvío preguntando «¿esto es verdad?»', False, True)],
                 'Prisas, datos y «pásalo»: tres señales de bulo. Si fuera verdad, estaría en la web oficial. Y reenviarlo, aunque sea preguntando, también lo hace correr.',
                 'No lo reenvío. Lo busco en la web oficial.'),
                ('Un vídeo no lleva la etiqueta «Hecho con IA». ¿Quiere decir que es real?',
                 [('No: quien quiere engañar no lo etiqueta, así que hay que comprobarlo igual', True, False),
                  ('Sí: si fuera de IA, la ley obligaría a etiquetarlo', False, False),
                  ('Sí, si tiene muchas visualizaciones', False, True),
                  ('Sí, si sale una persona famosa', False, True)],
                 'La norma europea obliga a etiquetar los deepfakes, pero los estafadores no cumplen las normas. La etiqueta ayuda cuando está; cuando no está, no prueba nada.',
                 'No. Los vídeos falsos casi nunca lo dicen. Compruébalo.'),
            ]),
            ('texto',
             '<p><label for="reflexion-5-4"><b>Tu reflexión en una línea:</b> ¿qué harás la próxima vez que te llegue algo que te remueva mucho por WhatsApp?</label></p>'
             '<p><textarea id="reflexion-5-4" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-5-4-f"><b>Escribe una frase:</b> ¿qué haces antes de compartir algo?</label></p>'
             '<p><textarea id="reflexion-5-4-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('voz', 'Voz'), ('en-casa-y-tramites', 'En casa y en trámites')],
}
