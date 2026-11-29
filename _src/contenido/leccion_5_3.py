# Lección 5.3 · Derechos de autor
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].
# Fuentes comprobadas a 29/11/2026: Texto refundido de la Ley de Propiedad Intelectual (Real Decreto
# Legislativo 1/1996), art. 26 (vida del autor + 70 años; para autores fallecidos antes del 7/12/1987
# rige el plazo anterior de 80 años); Reglamento (UE) 2024/1689 de IA, art. 50 (obligaciones de
# transparencia, aplicables desde el 2/08/2026; el Reglamento (UE) 2026/1744 no las aplaza, solo da a
# los proveedores de sistemas ya comercializados hasta el 2/12/2026 para el marcado del art. 50.2);
# Comisión Europea, Código de buenas prácticas sobre transparencia del contenido generado por IA (junio de 2026).
# ARASAAC: condiciones de uso en arasaac.org (uso no comercial, citando autoría, procedencia y licencia).

LECCION = {
    'id': 'derechos-de-autor',
    'modulo': 5,
    'num': '5.3',
    'titulo': 'Derechos de autor',
    'minutos': 25,
    'descripcion': 'Qué fotos, música y textos puedes usar, qué pasa con lo que crea una IA y cuándo hay que avisar de que algo está hecho con IA. Lección 5.3 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Lorena tiene 33 años y un obrador de dulces en Jerez de los Caballeros: perrunillas, bollos de aceite y tartas por encargo. Quiere darle un empujón al Instagram del obrador y tiene un plan para esta semana.</p>'
             '<p>Para el lunes, una foto preciosa de la Torre Sangrienta que ha encontrado en Google. Para el miércoles, un vídeo de sus tartas con la canción del verano de fondo. Para el viernes, le va a pedir a una IA un logo «igualito que el de una marca famosa, pero con una magdalena», y unos dibujos de sus tartas con los personajes de unos dibujos animados que les encantan a los niños. Su primo le dice: «Tira para adelante, mujer. Si está en internet, es de todos».</p>'
             '<p>¿Lo es? En esta lección vas a ver qué puedes usar, qué no y qué pasa con lo que crea una IA.</p>',
             '<p>Lorena tiene 33 años. Hace dulces en Jerez de los Caballeros.</p>'
             '<p>Quiere poner cosas en el Instagram de su negocio.</p>'
             '<p>Quiere usar una foto de internet y una canción famosa.</p>'
             '<p>También quiere un logo parecido al de una marca famosa.</p>'
             '<p>Su primo dice: «Si está en internet, es de todos».</p>'
             '<p>En esta lección vas a ver si su primo tiene razón.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'verdad-o-mito', 'id': 'derechos-de-autor-mitos', 'titulo': '¿Lo puedo usar? Verdades y mitos',
                'intro': '<p>Sobre lo que se puede usar de internet circulan muchas ideas falsas. Ve carta a carta: ¿verdad o mito? Al final de la lección lo tendrás mucho más claro.</p>',
                'intro_f': '<p>¿Verdad o mito? Lee cada carta y elige.</p>',
                'cartas': [
                    {'t': 'Si está en internet, es de todos y lo puedo usar.', 'tf': 'Lo que está en internet es de todos.', 'v': False, 'f': True,
                     'x': 'Que algo se pueda ver no quiere decir que se pueda usar. Las fotos, la música y los textos tienen dueño aunque estén colgados en internet.',
                     'xf': 'Mito. Las fotos y la música de internet tienen dueño.'},
                    {'t': 'Una foto o una canción está protegida aunque no lleve el símbolo ©.', 'tf': 'Una foto tiene dueño aunque no ponga ©.', 'v': True, 'f': True,
                     'x': 'En España, la obra es de su autor desde que la crea. No hace falta registrarla ni poner ningún símbolo.',
                     'xf': 'Verdad. Es del autor desde que la hace.'},
                    {'t': 'Si cambio un poco una foto ajena, ya es mía.', 'tf': 'Si cambio un poco una foto, ya es mía.', 'v': False, 'f': True,
                     'x': 'Un filtro, un recorte o unas letras encima no la hacen tuya. Sigue siendo la obra de otra persona.',
                     'xf': 'Mito. Sigue siendo de otra persona.'},
                    {'t': 'Las obras de autores que murieron hace mucho, como Zurbarán, se pueden usar libremente.', 'tf': 'Los cuadros de pintores muy antiguos se pueden usar.', 'v': True, 'f': True,
                     'x': 'Son de dominio público. En general, una obra pasa a serlo setenta años después de que muera su autor. Ojo: la foto concreta que alguien hizo del cuadro puede tener sus propios derechos.',
                     'xf': 'Verdad. Con los años, las obras son de todos.'},
                    {'t': 'Si pongo el nombre del autor, puedo usar lo que quiera.', 'tf': 'Si pongo el nombre del autor, puedo usarlo todo.', 'v': False, 'f': True,
                     'x': 'Citar al autor es obligatorio cuando usas algo con permiso o con una licencia, pero no sustituye al permiso.',
                     'xf': 'Mito. Poner el nombre no es tener permiso.'},
                    {'t': 'Una imagen hecha con IA nunca puede copiar la obra de nadie.', 'v': False,
                     'x': 'Si le pides un personaje famoso, un logo de una marca o «igual que tal cuadro», lo que sale puede parecerse demasiado a algo protegido. Y quien lo publica eres tú.'},
                    {'t': 'Cada herramienta de IA tiene unas condiciones que dicen qué puedes hacer con lo que crea.', 'v': True,
                     'x': 'Algunas no dejan usarlo para vender, otras piden decir que es de IA. Léelas antes de usarlo en tu negocio.'},
                    {'t': 'Puedo hacer un dibujo con el aire de un estilo, como el impresionismo, sin copiar ningún cuadro.', 'v': True,
                     'x': 'Un estilo general no tiene dueño; las obras concretas y los personajes, sí. No es lo mismo «con aire impresionista» que «copia este cuadro».'},
                    {'t': 'Si publico un vídeo hecho con IA en el que sale una persona real diciendo algo que no dijo, tengo que avisar de que es artificial.', 'v': True,
                     'x': 'Desde agosto de 2026, el Reglamento europeo de IA obliga a decir que es artificial un contenido así (un «deepfake»). Y además, para usar la cara o la voz de alguien, necesitas su permiso.'},
                    {'t': 'Lo que creo con una IA es siempre mío, igual que una foto que hago yo.', 'v': False,
                     'x': 'En España, autor es la persona que crea la obra. Lo que genera una IA sin una aportación creativa tuya, en principio, no se protege igual. Es un tema en debate: no lo des por seguro.'},
                ]}),
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Una foto, una canción, un dibujo, un texto o un vídeo son [[obras|Lo que crea una persona: una foto, una canción, un texto, un dibujo, un vídeo…]], y tienen [[derechos de autor|Lo que la ley da a quien crea una obra: decidir quién puede usarla, copiarla o cambiarla.]] desde el momento en que se crean. Quien las hace decide quién puede copiarlas, cambiarlas o usarlas. Por eso, para usar algo de otro necesitas su permiso o una [[licencia|Permiso por escrito que dice cómo puedes usar una obra. Por ejemplo: gratis, pero diciendo quién es el autor.]]. Algunas licencias, como las Creative Commons, ya te dan permiso con condiciones: por ejemplo, citar al autor o no usarlo para vender.</p>'
             '<p>Con el tiempo, las obras pasan al [[dominio público|Cuando ya han pasado tantos años que una obra se puede usar libremente.]] y las puede usar cualquiera. En España, en general, setenta años después de que muera el autor. Un cuadro de Zurbarán, que nació en Fuente de Cantos y murió en 1664, es de todos.</p>'
             '<p>¿Y lo que crea una IA? Hay dos cuidados. Primero: si le pides que copie un personaje, un logo o una obra concreta, puede salir algo demasiado parecido, y quien lo publica eres tú. Segundo: lee las condiciones de la herramienta, que dicen si puedes usarlo para tu negocio. Y desde agosto de 2026, el Reglamento europeo de IA pide transparencia: si publicas una imagen, un vídeo o un audio hecho con IA que parece real (una persona, un lugar o un hecho que no lo son), hay que decir que es artificial. En lo demás, poner «Imagen creada con IA» es buena costumbre: te ayuda a cumplir la norma y da confianza.</p>',
             '<h3>La idea clave</h3>'
             '<p>Las fotos, las canciones y los textos tienen dueño.</p>'
             '<p>El dueño es la persona que los hace.</p>'
             '<p>Para usarlos, necesitas su permiso.</p>'
             '<p>Las obras muy antiguas ya son de todos.</p>'
             '<p>Con la IA, no copies personajes ni logos de otros.</p>'
             '<p>Si haces con IA una foto o un vídeo que parece real, di que es de IA.</p>'),
            ('dos',
             '<h3>Lo puedes usar</h3><ul class="lista-ok"><li>Fotos, textos y vídeos que haces tú.</li><li>Obras de dominio público, como los cuadros de pintores muy antiguos.</li><li>Imágenes y música con una licencia que lo permite, cumpliendo sus condiciones.</li><li>La música que la propia red social ofrece para sus vídeos, dentro de esa red.</li><li>Lo que crees con IA sin copiar a nadie, si las condiciones de la herramienta lo permiten.</li></ul>'
             '<h3>Pide permiso o mejor no</h3><ul><li>Fotos de otros sacadas de Google o de redes sociales.</li><li>Canciones famosas fuera de la biblioteca de música de la red social.</li><li>Logos y marcas de otros, o algo que se confunda con ellos.</li><li>Personajes de películas, series o dibujos animados.</li><li>La cara o la voz de una persona real, aunque sea con IA.</li></ul>',
             '<h3>Lo puedes usar</h3><ul class="lista-ok"><li>Lo que haces tú.</li><li>Cuadros muy antiguos.</li><li>Lo que tiene permiso para usarse.</li></ul>'
             '<h3>Mejor no</h3><ul><li>Fotos de Google.</li><li>Canciones famosas.</li><li>Logos de otras marcas.</li><li>La cara o la voz de otra persona.</li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'derechos-de-autor-usar', 'titulo': 'El plan de Lorena: ¿lo puede usar?',
                'intro': '<p>Ayuda a Lorena con su semana de Instagram. Coloca cada cosa: la puede usar, la puede usar con permiso o licencia (pagando o cumpliendo condiciones), o mejor que no lo haga. Algunas tienen matices: te los contamos.</p>',
                'intro_f': '<p>¿Lorena lo puede usar? Pon cada cosa en su grupo.</p>',
                'categorias': [
                    {'id': 'libre', 't': 'Lo puede usar', 'd': 'Es suyo, de todos o con licencia libre', 'p': 'Adelante. Si tiene licencia, cumple sus condiciones, como citar al autor.'},
                    {'id': 'permiso', 't': 'Con permiso o licencia', 'd': 'Pide permiso, paga o cumple condiciones', 'p': 'Pregunta al autor, busca la licencia o usa una alternativa libre.'},
                    {'id': 'no', 't': 'Mejor que no', 'd': 'Copia, imita a alguien o confunde', 'p': 'Mejor créalo tú desde cero: es más tuyo y no te la juegas.'}],
                'items': [
                    {'t': 'Una foto de su escaparate hecha con su móvil', 'tf': 'Una foto que hace Lorena con su móvil', 'c': 'libre', 'f': True,
                     'x': 'Es suya. Si sale alguien que se reconoce, que le dé permiso antes.',
                     'xf': 'Sí. La foto es suya.'},
                    {'t': 'Una foto de la Torre Sangrienta sacada de Google Imágenes', 'tf': 'Una foto de la Torre sacada de Google', 'c': 'permiso', 'f': True,
                     'x': 'Google enseña fotos de otros, no las regala. Mejor que la haga ella, o que busque una con licencia libre y cite al autor.',
                     'xf': 'Con permiso. La foto es de otra persona.'},
                    {'t': 'La canción del verano de fondo en su vídeo de tartas', 'tf': 'Una canción famosa en su vídeo', 'c': ['permiso', 'no'], 'f': True,
                     'x': 'Las redes sociales tienen una biblioteca de música con permiso para usarla dentro de la propia red, aunque para cuentas de empresa suele haber menos canciones. Fuera de eso, necesita licencia.',
                     'xf': 'Con permiso. Usa la música que te da la red social.'},
                    {'t': 'Un logo hecho con IA casi igual al de una marca famosa', 'tf': 'Un logo igual al de una marca famosa', 'c': 'no', 'f': True,
                     'x': 'Aunque lo dibuje una IA, se confunde con una marca de otro. Mejor un logo propio, con su nombre y su estilo.',
                     'xf': 'Mejor no. Es copiar a otra marca.'},
                    {'t': 'Un cuadro de Zurbarán para una publicación sobre la comarca', 'tf': 'Un cuadro de Zurbarán', 'c': 'libre', 'f': True,
                     'x': 'Zurbarán murió en 1664: su obra es de dominio público. Si usa la foto de un museo, que mire si el museo deja usarla y cómo pide que se cite.',
                     'xf': 'Sí. Es un pintor muy antiguo.'},
                    {'t': 'Unos dibujos de IA con personajes famosos de dibujos animados en sus tartas', 'tf': 'Personajes famosos de dibujos en las tartas', 'c': ['no', 'permiso'], 'f': True,
                     'x': 'Esos personajes tienen dueño y se venden con licencia. Para anunciar su negocio, mejor que invente los suyos.',
                     'xf': 'Mejor no. Esos personajes tienen dueño.'},
                    {'t': 'Un dibujo de IA de una tarta inventada, sin copiar a nadie', 'c': 'libre',
                     'x': 'Puede, si las condiciones de la herramienta lo permiten para un negocio. Y si parece una foto real de su tarta, que no la haga pasar por tal: diga que es una imagen creada con IA.'},
                    {'t': 'Copiar entera la receta y las fotos de un blog de cocina', 'c': ['permiso', 'no'],
                     'x': 'Las fotos y el texto del blog son de su autor. Que escriba la receta con sus palabras y haga sus fotos, o que pida permiso y enlace al blog.'},
                    {'t': 'Una foto con licencia Creative Commons, citando al autor como pide', 'c': 'libre',
                     'x': 'Perfecto, siempre que cumpla las condiciones: algunas licencias no dejan usarla para fines comerciales.'},
                    {'t': 'Un audio con la voz de un cantante famoso, imitada con IA, anunciando el obrador', 'c': 'no',
                     'x': 'La voz de una persona es suya. Imitarla sin permiso para anunciar un negocio es usar su identidad.'},
                    {'t': 'Citar una frase de un libro en una charla de la asociación sobre la historia del pueblo, diciendo autor y libro', 'c': ['libre', 'permiso'],
                     'x': 'La ley permite citar fragmentos breves para comentarlos o enseñar, diciendo siempre el autor y la fuente. Un trozo pequeño, no el capítulo entero.'},
                    {'t': 'Pictogramas de ARASAAC en un cartel de la asociación', 'c': ['libre', 'permiso'],
                     'x': 'ARASAAC deja usar sus pictogramas sin fines comerciales, citando la autoría, la procedencia y la licencia. Mira sus condiciones en arasaac.org.'},
                ],
                'reto': {'t': 'Ahora tú: ¿qué imagen, música o texto te gustaría usar? ¿En qué grupo va?', 'tf': '¿Qué te gustaría usar?', 'ph': 'por ejemplo, una foto de la feria de mi pueblo'}}),
            ('tarea',
             '<h3>Tarea guiada · 10 minutos</h3>'
             '<ol><li>Abre un chat de IA que haga imágenes (ChatGPT, Gemini o Copilot, por ejemplo) y pídele algo tuyo, sin copiar a nadie: <q>Haz un dibujo alegre de una bandeja de dulces caseros sobre una mesa de madera, estilo acuarela, sin letras.</q></li>'
             '<li>Ahora busca las condiciones de esa herramienta: suele haber un enlace a «Términos» o «Condiciones de uso» en los ajustes o al pie de la web. Busca si dice algo de usar las imágenes para un negocio. Si no lo encuentras, pregúntale al propio chat: <q>¿Puedo usar esta imagen en el Instagram de mi negocio? ¿Qué dicen tus condiciones?</q> y compruébalo en el enlace.</li>'
             '<li>Pídele que te escriba una frase corta para acompañar la imagen que diga que está hecha con IA, por ejemplo: <q>Imagen creada con IA</q>.</li>'
             '<li>Por último, mira en la red social que uses si tiene una biblioteca de música para los vídeos. Es la forma más fácil de poner música sin problemas.</li></ol>'
             '<p>Si no quieres usar ninguna IA todavía, haz una foto tú de algo de tu casa o de tu calle: ya tienes una imagen que es tuya y que puedes usar.</p>',
             '<h3>Tarea · 10 minutos</h3>'
             '<ol><li>Abre un chat de IA que haga dibujos.</li>'
             '<li>Pide: <q>Haz un dibujo de una bandeja de dulces, sin letras.</q></li>'
             '<li>Pon debajo: <q>Imagen creada con IA</q>.</li>'
             '<li>O haz tú una foto con tu móvil. Esa foto es tuya.</li></ol>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Respetar lo de otros también te protege a ti:</p>'
             '<ul><li><b>En el trabajo:</b> como Lorena, usa tus propias fotos, la música de la biblioteca de la red social e imágenes con licencia. Si usas IA, no copies marcas ni personajes, lee las condiciones de la herramienta y avisa cuando una imagen pueda parecer real. Para dudas concretas sobre tu marca o tu negocio, consulta a un profesional.</li>'
             '<li><b>En casa:</b> si compartes en redes un dibujo o un vídeo hecho con IA, di que lo es. Y no uses la cara ni la voz de nadie sin su permiso, ni en broma.</li>'
             '<li><b>En el pueblo o la asociación:</b> para el cartel de la fiesta, mejor fotos de vuestro archivo (con permiso de quien sale), cuadros antiguos, pictogramas con licencia o dibujos hechos con IA sin copiar a nadie. Y citad siempre al autor cuando la licencia lo pida.</li></ul>',
             '<ul><li><b>En el trabajo:</b> usa tus fotos. No copies marcas.</li>'
             '<li><b>En casa:</b> si algo es de IA, dilo.</li>'
             '<li><b>En el pueblo:</b> pide permiso para usar fotos de otros.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Cuéntale a alguien de tu entorno la frase del primo de Lorena («si está en internet, es de todos») y pregúntale si está de acuerdo. Después explícale por qué no es así, con un ejemplo de su vida: su foto de la comunión, la canción de su nieta, la receta de su madre.</p>'
             '<p>Si quieres, mándanos por WhatsApp la duda que os haya surgido y la comentamos.</p>',
             '<p>Pregunta a una persona: «¿Lo de internet es de todos?».</p><ul><li>Explícale que las fotos tienen dueño.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'derechos-de-autor-explica', 'titulo': 'Explícaselo a…', 'tema': 'qué se puede usar de internet y qué no',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'La idea principal, en una frase', 'lf': 'Las fotos de internet…', 'ph': 'tienen dueño aunque estén en internet'},
                    {'l': 'Qué sí se puede usar', 'lf': 'Puedes usar…', 'ph': 'tus fotos, cuadros muy antiguos y lo que tiene licencia libre'},
                    {'l': 'Un consejo para la IA', 'ph': 'no copies marcas ni personajes, y di que es de IA si parece real'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('Encuentras en Google una foto preciosa de tu pueblo. ¿La puedes usar en el cartel de tu negocio?',
                 [('No sin permiso del autor o una licencia que lo permita', True, False),
                  ('Sí, porque está en internet', False, False),
                  ('Sí, si le pongo un filtro', False, True),
                  ('Sí, si la recorto un poco', False, True)],
                 'Las fotos tienen dueño aunque estén en internet y aunque no lleven ©. Pide permiso, busca una con licencia libre o haz la tuya.',
                 'No. La foto tiene dueño. Pide permiso o haz tú la foto.'),
                ('¿Qué es una obra de dominio público?',
                 [('Una que, por los años que han pasado, ya puede usar cualquiera', True, False),
                  ('Una que está colgada en una web pública', False, False),
                  ('Una que ha hecho el ayuntamiento', False, True),
                  ('Una que tiene muchos «me gusta»', False, True)],
                 'En general, en España, setenta años después de la muerte del autor. Por eso los cuadros de Zurbarán son de todos.',
                 'Es una obra tan antigua que ya es de todos.'),
                ('Haces con IA un vídeo en el que parece que el alcalde anuncia tu tienda. ¿Qué es lo correcto?',
                 [('No hacerlo sin su permiso y, si se publica, decir claramente que es artificial', True, False),
                  ('Publicarlo sin más: lo ha hecho la IA, no yo', False, False),
                  ('Publicarlo y borrarlo si alguien se queja', False, True),
                  ('Ponerle música para que se note menos', False, True)],
                 'La cara y la voz de una persona son suyas. Y el Reglamento europeo de IA obliga a avisar de que un contenido así es artificial.',
                 'Pide permiso. Y di que es de IA.'),
            ]),
            ('texto',
             '<p><label for="reflexion-5-3"><b>Tu reflexión en una línea:</b> ¿qué has usado alguna vez de internet sin pensar si tenía dueño, y qué harías ahora?</label></p>'
             '<p><textarea id="reflexion-5-3" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-5-3-f"><b>Escribe una frase:</b> ¿qué foto o música vas a usar a partir de ahora?</label></p>'
             '<p><textarea id="reflexion-5-3-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('imagen-y-video', 'Imágenes y vídeo'), ('bulos-y-videos-falsos', 'Bulos y vídeos falsos')],
}
