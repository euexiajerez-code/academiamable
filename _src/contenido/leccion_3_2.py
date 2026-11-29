# Lección 3.2 · Imágenes y vídeo
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Datos comprobados el 29/11/2026: imágenes gratis en ChatGPT, Gemini y Copilot (Claude no crea
# imágenes); vídeo con IA casi siempre de pago o con muy pocos usos gratis; artículo 50 del
# Reglamento europeo de IA (transparencia y deepfakes) aplicable desde el 2 de agosto de 2026;
# proyecto de ley orgánica español sobre IA aprobado por el Gobierno en mayo de 2026, aún en las Cortes.

LECCION = {
    'id': 'imagen-y-video',
    'modulo': 3,
    'num': '3.2',
    'titulo': 'Imágenes y vídeo',
    'minutos': 25,
    'descripcion': 'Crear imágenes y vídeos con IA gratis: qué herramienta usar, cómo pedirlo, los derechos de imagen de las personas y por qué etiquetar «hecho con IA». Lección 3.2 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Toñi tiene 39 años y es alfarera en Salvatierra de los Barros, como su padre y su abuelo. Quiere vender sus botijos y sus cántaros por internet y necesita imágenes bonitas para la web y para Instagram. Con una IA gratis consigue en un rato una foto de un botijo en una mesa de campo, con la luz del atardecer. Queda preciosa.</p>'
             '<p>Entonces le vienen las ideas: «¿Y si hago un vídeo en el que mi abuelo, que en paz descanse, aparece trabajando el barro? Tengo una foto suya. ¿Y si pongo a una actriz famosa sujetando mi cántaro?». Su sobrina, que estudia en Badajoz, frena en seco: «Tita, eso no se puede hacer así como así».</p>'
             '<p>Y otra duda: si la foto del botijo la ha hecho una IA, ¿tiene que decirlo? En esta lección vas a ver qué herramientas usar para imágenes y vídeo, y qué puedes y qué no puedes hacer con ellas.</p>',
             '<p>Toñi hace botijos de barro.</p>'
             '<p>Quiere fotos bonitas para vender por internet.</p>'
             '<p>Una IA le hace una foto preciosa de un botijo.</p>'
             '<p>Toñi quiere hacer un vídeo con la cara de su abuelo.</p>'
             '<p>Su sobrina le dice: «Eso no se puede hacer así».</p>'
             '<p>En esta lección vas a ver qué puedes hacer con imágenes y vídeos.</p>'),
        ]),
        ('Descubre', [
            ('info',
             '<h3>La idea clave</h3>'
             '<p>En la lección 2.2 viste que hay IA que crea imágenes y vídeos. Ahora, a lo práctico. Para <b>imágenes</b>, no necesitas nada especial: ChatGPT, Gemini y Copilot las crean en su versión gratis, con un límite al día o a la semana (Claude, no). Escribes lo que quieres y te hacen una o varias. También pueden <b>editar</b> una foto tuya: cambiar el fondo, quitar algo que estorba o darle otro estilo.</p>'
             '<p>El <b>vídeo</b> es otra cosa. Crear vídeo con IA cuesta mucho cálculo, así que casi siempre es de pago o tiene muy pocos vídeos gratis, a veces solo en promociones. Los vídeos suelen durar unos segundos y fallan más: personas que cambian de cara, manos raras, objetos que aparecen y desaparecen.</p>'
             '<p>Y lo más importante de esta lección: que la IA <i>pueda</i> hacer algo no quiere decir que tú <i>puedas</i> publicarlo. Toda persona tiene [[derecho a la propia imagen|Nadie puede usar tu cara, tu cuerpo o tu voz en público sin tu permiso. En España lo protege la ley.]]: no puedes usar la cara de nadie, famoso o vecino, vivo o fallecido, sin permiso. Y cuando una imagen o un vídeo hecho con IA puede pasar por real, lo honrado es [[etiquetarlo|Poner un aviso claro, como «Hecho con IA», para que nadie lo confunda con algo real.]] como «hecho con IA».</p>',
             '<h3>La idea clave</h3>'
             '<p>Muchos chats de IA hacen dibujos gratis.</p>'
             '<p>Por ejemplo: ChatGPT, Gemini y Copilot.</p>'
             '<p>Hacer vídeos con IA es más difícil.</p>'
             '<p>Casi siempre hay que pagar.</p>'
             '<p>No puedes usar la cara de otra persona sin permiso.</p>'
             '<p>Si haces una foto con IA, avisa: «Hecho con IA».</p>'),
            ('dos',
             '<h3>Lo que puedes hacer gratis</h3><ul class="lista-ok"><li>Crear imágenes para carteles, la web o redes: un paisaje, un objeto, un dibujo.</li><li>Editar tus fotos: quitar un cable, cambiar un fondo, mejorar la luz.</li><li>Hacer una imagen de tu producto «en ambiente», si avisas de que es una recreación.</li><li>Probar un vídeo cortito, si tu herramienta te da alguno gratis.</li></ul>'
             '<h3>Lo que no deberías hacer</h3><ul><li>Usar la cara o el cuerpo de una persona real sin su permiso por escrito. Si es menor, el permiso es de sus padres, y mejor no.</li><li>Poner a un famoso «anunciando» tu producto: además de engañar, puede acabar en denuncia.</li><li>«Revivir» a un familiar fallecido para publicarlo sin hablarlo antes con la familia.</li><li>Hacer pasar por real una imagen hecha con IA: etiquétala.</li><li>Crear imágenes sexuales o humillantes de alguien real: además de hacer mucho daño, puede ser delito.</li></ul>',
             '<h3>Puedes hacer</h3><ul class="lista-ok"><li>Dibujos para carteles.</li><li>Arreglar tus fotos.</li><li>Fotos de tus productos. Avisa de que son de IA.</li></ul>'
             '<h3>No hagas</h3><ul><li>Usar la cara de otra persona sin permiso.</li><li>Poner a un famoso en tu anuncio.</li><li>Decir que una foto de IA es real.</li></ul>'),
            ('lab', {
                'tipo': 'clasifica', 'id': 'imagen-y-video-puedo', 'titulo': '¿Puedo publicarlo?',
                'intro': '<p>Toñi tiene muchas ideas. Ayúdala: ¿cuáles puede publicar sin más (avisando de que es IA si puede pasar por real), cuáles solo con permiso de alguien y cuáles mejor no hacer nunca? La primera ya está resuelta.</p>',
                'intro_f': '<p>¿Toñi puede publicar esto? ¿Sí, con permiso o nunca?</p>',
                'categorias': [
                    {'id': 'si', 't': 'Adelante', 'd': 'Avisando de que es IA', 'p': 'Si puede pasar por real, ponle «Hecho con IA» en la imagen o en el texto.'},
                    {'id': 'permiso', 't': 'Solo con permiso', 'tf': 'Con permiso', 'd': 'De la persona que sale', 'p': 'Por escrito, explicando dónde se va a publicar. Si es menor, de sus padres.'},
                    {'id': 'nunca', 't': 'Mejor nunca', 'tf': 'Nunca', 'd': 'Engaña o hace daño', 'p': 'Si engaña a quien lo ve o puede dañar a alguien, no se hace.'}],
                'items': [
                    {'t': 'Una imagen de un botijo inventado en una mesa de campo, para Instagram', 'tf': 'Una foto de IA de un botijo', 'c': 'si', 'f': True,
                     'x': 'No sale nadie real. Si parece una foto de verdad, que diga «Imagen creada con IA», y que el botijo que vendes se parezca al de la foto.', 'xf': 'Adelante. Pon «Hecho con IA».'},
                    {'t': 'Un vídeo con la cara de una actriz famosa sujetando el cántaro', 'tf': 'Un vídeo con una actriz famosa', 'c': 'nunca', 'f': True,
                     'x': 'Es usar su imagen sin permiso para vender. Engaña a los clientes y la actriz puede denunciar.', 'xf': 'Nunca. Es usar su cara sin permiso.'},
                    {'t': 'La foto de su sobrina, retocada con IA, para la web del taller', 'tf': 'Una foto de su sobrina', 'c': 'permiso', 'f': True,
                     'x': 'Es una persona real: hace falta su permiso, mejor por escrito, diciendo dónde se va a publicar.', 'xf': 'Con permiso de la sobrina.'},
                    {'t': 'Un dibujo de unas manos trabajando el barro, sin cara', 'tf': 'Un dibujo de unas manos', 'c': 'si', 'f': True,
                     'x': 'Unas manos inventadas no son de nadie. Adelante, y revisa los dedos.', 'xf': 'Adelante. Mira bien los dedos.'},
                    {'t': 'Un montaje del alcalde rompiendo un botijo, para hacer gracia en el grupo del pueblo', 'tf': 'Un montaje del alcalde para reírse', 'c': 'nunca', 'f': True,
                     'x': 'Aunque sea en broma, es la imagen de una persona real en una situación que no ha pasado. Corre por WhatsApp y nadie sabe ya que era broma.', 'xf': 'Nunca. Es un montaje de una persona real.'},
                    {'t': 'Un vídeo con la foto de su abuelo fallecido «moviéndose» en el taller', 'c': 'permiso',
                     'x': 'Para ella, en casa, es un recuerdo. Para publicarlo, que lo hable antes con la familia, y que diga claramente que es una recreación hecha con IA.'},
                    {'t': 'Fotos de los niños del colegio en el taller de barro, convertidas en dibujos', 'c': ['permiso', 'nunca'],
                     'x': 'Con menores, el permiso es de sus padres, por escrito. Y aun así, lo más prudente es no subir caras de niños a una IA.'},
                    {'t': 'Una foto real de su taller a la que la IA le quita un cubo de basura del fondo', 'c': 'si',
                     'x': 'Es un retoque pequeño de una foto suya, sin personas. No cambia lo que se ve, así que no engaña.'},
                    {'t': 'Una imagen de su cántaro «en una casa de lujo de una revista»', 'c': 'si',
                     'x': 'Se puede, si avisa de que es una recreación hecha con IA y no copia una foto de una revista concreta.'},
                    {'t': 'Una foto de una clienta con su cántaro, sacada de su Facebook sin preguntarle', 'c': 'permiso',
                     'x': 'Que esté en Facebook no quiere decir que puedas usarla. Pídele permiso antes.'}],
                'reto': {'t': 'Ahora tú: ¿qué imagen te gustaría crear para tu casa, tu trabajo o tu pueblo? ¿En qué grupo iría?', 'tf': '¿Qué imagen quieres crear tú?', 'ph': 'por ejemplo, el cartel de la comida de quintos, sin caras'}}),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'imagen-y-video-derechos', 'titulo': 'Derechos y etiquetas: ¿verdad o mito?',
                'intro': '<p>Sobre lo que se puede y no se puede hacer con imágenes de IA circulan muchas ideas. Algunas son verdad y otras son excusas. Ponte a prueba.</p>',
                'intro_f': '<p>Lee cada frase. ¿Es verdad o es un mito?</p>',
                'cartas': [
                    {'t': 'Si la foto de una persona está en internet, la puedo usar para lo que quiera.', 'tf': 'Si una foto está en internet, la puedo usar.', 'v': False, 'f': True,
                     'x': 'Que esté publicada no te da permiso. La imagen de cada persona es suya, y la ley la protege.', 'xf': 'Es un mito. Necesitas permiso.'},
                    {'t': 'Es buena idea poner «Hecho con IA» en una imagen que podría parecer real.', 'tf': 'Es bueno poner «Hecho con IA».', 'v': True, 'f': True,
                     'x': 'Desde agosto de 2026, las normas europeas obligan en muchos casos a avisar de los contenidos hechos con IA que parecen reales, sobre todo a empresas y profesionales. Aunque seas un particular, es lo honrado.', 'xf': 'Es verdad. Así nadie se confunde.'},
                    {'t': 'Si es una broma, puedo hacer un montaje con la cara de un vecino.', 'tf': 'Si es una broma, puedo usar la cara de un vecino.', 'v': False, 'f': True,
                     'x': 'La broma se escapa del grupo en minutos y puede hacer mucho daño. Sin su permiso, no.', 'xf': 'Es un mito. Sin permiso, no.'},
                    {'t': 'Las herramientas de IA suelen añadir marcas invisibles para que se sepa que la imagen es artificial.', 'tf': 'Algunas IA ponen una marca escondida en sus fotos.', 'v': True, 'f': True,
                     'x': 'Muchas herramientas meten marcas de agua invisibles o datos dentro del archivo. Ayudan, pero se pueden perder al recortar o reenviar: tu aviso escrito sigue haciendo falta.', 'xf': 'Es verdad. Pero tú también avisas.'},
                    {'t': 'Con los menores hay que tener todavía más cuidado.', 'v': True, 'f': True,
                     'x': 'El permiso es de sus padres o tutores, y aun con permiso, lo más prudente es no subir caras de niños a una IA ni publicarlas.', 'xf': 'Es verdad. Con los niños, más cuidado.'},
                    {'t': 'Si la imagen la ha hecho la IA, no hay ningún problema de derechos.', 'v': False,
                     'x': 'Si sale una persona real, una marca conocida o copia la obra de un artista, puede haberlo. Lo verás en la lección de derechos de autor.'},
                    {'t': 'Hacer vídeos con IA suele ser de pago o tener muy pocos usos gratis.', 'v': True,
                     'x': 'Cuesta mucho cálculo. Las imágenes sí suelen tener un límite gratis razonable; los vídeos, mucho menos.'},
                    {'t': 'Crear imágenes sexuales falsas de una persona real es solo una travesura.', 'v': False,
                     'x': 'Hace muchísimo daño y puede ser delito, sobre todo si es menor. Si te pasa a ti o a alguien cercano, pide ayuda en el 017 de INCIBE y denuncia.'},
                ]}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<ol><li>Abre un chat de IA que haga imágenes en su versión gratis, como ChatGPT, Gemini o Copilot.</li>'
             '<li>Piensa en algo de tu trabajo, tu casa o tu pueblo, sin personas. Escribe una descripción con cinco detalles: qué sale, dónde, la luz o el momento del día, el estilo y los colores. Por ejemplo: <q>Un botijo de barro blanco en una mesa de madera, en el campo, con la luz del atardecer, estilo fotografía, colores cálidos.</q></li>'
             '<li>Mírala con lupa: ¿hay algo raro? ¿Se parece a lo que tú vendes o haces de verdad?</li>'
             '<li>Pídele un cambio pequeño: <q>Igual, pero con olivos al fondo.</q></li>'
             '<li>Haz la misma petición en otra IA y compara: ¿cuál se acerca más a lo que querías? (Así practicas también la tarea del módulo.)</li>'
             '<li>Si la fueras a publicar, ¿qué pondrías debajo? Escríbelo, por ejemplo: <q>Imagen creada con IA.</q></li></ol>'
             '<p>No subas fotos de otras personas. Si quieres probar a editar, usa una foto tuya de un objeto o de un paisaje.</p>'
             '<p>Si no quieres usar ninguna IA todavía, escribe en un papel la descripción con los cinco detalles y el texto que pondrías debajo. Luego enséñaselo a alguien y pregúntale qué se imagina.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Abre un chat de IA que haga dibujos. Por ejemplo: Gemini o Copilot.</li>'
             '<li>Escribe: <q>Una foto de un botijo en el campo, al atardecer.</q></li>'
             '<li>Mira la foto. ¿Hay algo raro?</li>'
             '<li>Escribe: <q>Pon olivos detrás.</q></li>'
             '<li>Piensa qué pondrías debajo: <q>Hecho con IA.</q></li></ol>'
             '<p>No subas fotos de otras personas.</p>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Las imágenes de IA son una ayuda enorme para quien no tiene fotógrafo ni diseñador. Úsalas con tres normas: <b>sin caras ajenas sin permiso, sin engañar y con etiqueta</b>.</p>'
             '<ul><li><b>En el trabajo:</b> como Toñi, haz imágenes de ambiente o de tus productos, pero que lo que vendes se parezca a lo que enseñas. Si un cliente recibe algo distinto de la foto, has perdido un cliente.</li>'
             '<li><b>En casa:</b> puedes arreglar fotos antiguas de la familia o hacer una felicitación. Si «animas» la foto de un familiar fallecido, hazlo para ti y háblalo con la familia antes de compartirlo.</li>'
             '<li><b>En el pueblo o la asociación:</b> para el cartel de las fiestas o de una actividad, mejor dibujos sin caras reales. Si usas fotos de vecinos o de chavales, permiso por escrito. Y pon «Imagen creada con IA» si puede parecer una foto.</li></ul>',
             '<ul><li><b>En el trabajo:</b> la foto tiene que parecerse a lo que vendes.</li>'
             '<li><b>En casa:</b> puedes arreglar fotos antiguas de tu familia.</li>'
             '<li><b>En el pueblo:</b> pide permiso antes de usar fotos de otras personas.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Enséñale a alguien de tu entorno la imagen que has creado en la tarea y el texto que le pondrías debajo. Pregúntale: <b>¿tú lo publicarías así?</b> Y cuéntale la norma de oro: <b>la cara de cada persona es suya</b>.</p>'
             '<p>Si quieres, mándanos tu imagen por WhatsApp.</p>',
             '<p>Enseña tu foto de IA a una persona.</p><ul><li>Cuéntale que hay que poner «Hecho con IA».</li><li>Cuéntale que no se usa la cara de nadie sin permiso.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'imagen-y-video-explica', 'titulo': 'Explícaselo a…', 'tema': 'cómo usar imágenes y vídeos hechos con IA',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Qué puedes hacer gratis', 'lf': 'La IA puede…', 'ph': 'crear imágenes para carteles y arreglar tus fotos'},
                    {'l': 'Lo que nunca harías', 'lf': 'Nunca…', 'ph': 'usar la cara de otra persona sin su permiso'},
                    {'l': 'Qué pones al publicarla', 'lf': 'Al publicarla…', 'ph': '«Imagen creada con IA», para no engañar a nadie'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('Quieres poner en tu web la foto de una vecina, retocada con IA. ¿Qué haces?',
                 [('Le pido permiso, mejor por escrito, y le digo dónde se va a ver', True, False),
                  ('La pongo: si es para algo bonito, no hace falta permiso', False, False),
                  ('La pongo, y si se queja la quito', False, True),
                  ('La retoco tanto que no se la reconozca y ya está', False, True)],
                 'Cada persona tiene derecho a su propia imagen. Sin su permiso no la puedes usar, y menos para un negocio.',
                 'Primero le pides permiso.'),
                ('¿Qué es lo más honrado al publicar una imagen hecha con IA que parece una foto real?',
                 [('Poner un aviso claro: «Imagen creada con IA»', True, False),
                  ('No decir nada, que así queda más profesional', False, False),
                  ('Decir que la hiciste tú con la cámara', False, True),
                  ('Ponerle muchos filtros para que no se note', False, True)],
                 'Etiquetarla evita engaños. Las normas europeas ya lo exigen en muchos casos, sobre todo a profesionales, y es una buena costumbre para todos.',
                 'Poner: «Hecho con IA».'),
                ('¿Qué suele pasar con los vídeos hechos con IA?',
                 [('Suelen ser de pago o tener muy pocos usos gratis, y fallan más que las imágenes', True, False),
                  ('Son gratis e ilimitados en todos los chats', False, False),
                  ('Nunca se distinguen de un vídeo real', False, True),
                  ('Solo se pueden hacer con un ordenador muy caro en casa', False, True)],
                 'El vídeo cuesta mucho cálculo. Por eso casi siempre se paga o hay pocos vídeos gratis, de pocos segundos, y conviene revisarlos bien.',
                 'Hacer vídeos con IA casi siempre se paga.'),
            ]),
            ('texto',
             '<p><label for="reflexion-3-2"><b>Tu reflexión en una línea:</b> ¿qué imagen harías con IA, y qué no harías nunca?</label></p>'
             '<p><textarea id="reflexion-3-2" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-3-2-f"><b>Escribe una frase:</b> ¿qué foto harías tú con IA?</label></p>'
             '<p><textarea id="reflexion-3-2-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('derechos-de-autor', 'Derechos de autor'), ('bulos-y-videos-falsos', 'Bulos y vídeos falsos')],
}
