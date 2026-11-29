# Lección 4.3 · Corregir y repreguntar
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].

LECCION = {
    'id': 'corregir-y-repreguntar',
    'modulo': 4,
    'num': '4.3',
    'titulo': 'Corregir y repreguntar',
    'minutos': 25,
    'descripcion': 'Cómo corregir y repreguntar a una IA hasta que la respuesta te sirva: qué decirle, qué no y qué comprobar tú. Lección 4.3 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Sebastián, Sebas para todo el mundo, tiene 66 años, trabajó toda la vida de cartero y ahora es el presidente de la peña flamenca de Jerez de los Caballeros. Este año le toca a él preparar el cartel del festival de cante. Ya ha hecho el curso hasta aquí, así que escribe un prompt con cabeza: quién es, qué quiere y dónde va el cartel.</p>'
             '<p>La respuesta le deja frío: pone «Jerez de la Frontera», se inventa que la peña se llama «El Duende», promete «entrada gratuita con copa de vino de bienvenida» y termina con un párrafo larguísimo sobre «el arte en estado puro». Sebas va a borrarlo todo y a cerrar el móvil.</p>'
             '<p>Su mujer, Amparo, lo para: «No lo tires, hombre. Haz como con el de la imprenta: dile lo que está mal y lo que quieres». Sebas escribe: <q>Es Jerez de los Caballeros, en Badajoz. Quita lo de la copa, que no hay. Y más corto, que va en la puerta de los bares.</q> La segunda versión ya casi vale… pero ahora se ha inventado la hora. En esta lección vas a aprender a corregir y repreguntar a una IA hasta que lo que te da te sirva de verdad.</p>',
             '<p>Sebas tiene 66 años.</p>'
             '<p>Es el presidente de la peña flamenca de Jerez de los Caballeros.</p>'
             '<p>Le pide a la IA un cartel para el festival.</p>'
             '<p>La IA se equivoca de pueblo. Y se inventa cosas.</p>'
             '<p>Sebas quiere borrarlo todo.</p>'
             '<p>Su mujer, Amparo, le dice: «Dile lo que está mal».</p>'
             '<p>Sebas le dice a la IA qué tiene que cambiar. El cartel sale mejor.</p>'
             '<p>En esta lección vas a aprender a corregir a la IA.</p>'),
        ]),
        ('Descubre', [
            ('lab', {
                'tipo': 'elige-la-mejor', 'id': 'corregir-y-repreguntar-elige', 'titulo': '¿Antes o después de repreguntar?',
                'intro': '<p>En cada caso tienes dos respuestas de la IA a la misma petición: la primera que dio y la que dio después de que la persona le dijera algo más. ¿Con cuál te quedas? Ojo: repreguntar no siempre mejora las cosas. Depende de cómo se haga.</p>',
                'intro_f': '<p>Hay dos respuestas de la IA. Una es la primera. La otra es después de pedirle un cambio.</p><p>Elige la mejor.</p>',
                'rondas': [
                    {'f': True,
                     'pide': 'Soy el presidente de una peña flamenca. Haz el texto de un cartel para anunciar nuestro festival de cante, para la puerta de los bares.',
                     'pidef': 'Haz un cartel para el festival de cante de mi peña.',
                     'a': {'t': '<p><i>Primera respuesta</i></p><p><b>GRAN FESTIVAL FLAMENCO</b><br><mark data-c="3">Jerez de la Frontera</mark> · <mark data-c="1">Peña Flamenca «El Duende»</mark><br><mark data-c="1">Entrada gratuita con copa de vino de bienvenida</mark></p><p><mark data-c="2">Una noche mágica de duende, cante jondo y arte en estado puro que quedará grabada para siempre en el corazón de todos los aficionados de nuestra querida tierra.</mark></p>'},
                     'b': {'t': '<p><i>Después de decirle: «Es Jerez de los Caballeros, en Badajoz. No te inventes el nombre de la peña ni lo de la copa. Más corto, que va en la puerta. Si no sabes un dato, deja un hueco.»</i></p><p><b>FESTIVAL DE CANTE</b><br><mark data-c="1">[Nombre de la peña]</mark> · <mark data-c="3">Jerez de los Caballeros</mark><br><mark data-c="2">[Día] a las [hora] · [Lugar]</mark><br>¡Os esperamos!</p>'},
                     'mejor': 'b',
                     'criterios': [{'c': 1, 't': 'No se inventa datos: deja huecos para que los pongas tú.', 'tf': 'No se inventa cosas.'},
                                   {'c': 2, 't': 'Es corto: se lee desde la acera.', 'tf': 'Es corto.'},
                                   {'c': 3, 't': 'Arregla lo que se le corrigió: el pueblo.', 'tf': 'Pone bien el pueblo.'}],
                     'x': 'La primera suena muy bonita, pero se equivoca de Jerez, se inventa el nombre de la peña y promete una copa de vino que no hay. Sebas no la tiró: le dijo exactamente qué estaba mal, y la segunda ya se puede rellenar y colgar.',
                     'xf': 'La primera se inventa cosas y se equivoca de pueblo. La segunda está bien.'},
                    {'f': True,
                     'pide': 'Escribe un mensaje para el grupo de WhatsApp de la peña: el ensayo del jueves se pasa al viernes, a la misma hora.',
                     'pidef': 'Escribe un mensaje: el ensayo del jueves pasa al viernes, a la misma hora.',
                     'a': {'t': '<p><i>Primera respuesta</i></p><p>Hola a todos: <mark data-c="1">el ensayo de este jueves se pasa al viernes, a la misma hora y en el mismo sitio.</mark> <mark data-c="2">Si alguien no puede venir, que avise.</mark> ¡Nos vemos!</p>'},
                     'b': {'t': '<p><i>Después de decirle solo: «Mejóralo.»</i></p><p><mark data-c="2">🎶✨ ¡Queridísimos compañeros y compañeras de la peña! ✨🎶 Con enorme ilusión os comunicamos que, por motivos organizativos, nuestro tan esperado ensayo semanal</mark> <mark data-c="1">se traslada al viernes a las 20:30 horas</mark>. <mark data-c="2">¡Que viva el cante y que viva nuestra peña! 💃🕺</mark></p>'},
                     'mejor': 'a',
                     'criterios': [{'c': 1, 't': 'Mantiene el dato: «a la misma hora». La otra se inventa una hora.', 'tf': 'No cambia la hora.'},
                                   {'c': 2, 't': 'Es corto y claro, como tiene que ser un WhatsApp.', 'tf': 'Es corto y claro.'}],
                     'x': '«Mejóralo» no dice qué mejorar, así que la IA cambia por cambiar: alarga, mete adornos y, de paso, se inventa las 20:30. La primera ya valía. Si algo te sobra o te falta, dilo en concreto: «quita la última frase», «di que es en el local de siempre».',
                     'xf': 'La primera está bien. Después de decirle «mejóralo», la IA se inventa una hora y lo hace muy largo.'},
                    {'pide': 'Escríbeme un mensaje para pedir voluntarios para la recogida de alimentos de la asociación.',
                     'a': {'t': '<p><i>Primera respuesta</i></p><p>¡Hola, vecinos! <mark data-c="1">Este sábado 12, de 10:00 a 14:00, en la plaza</mark>, haremos la gran recogida de alimentos. <mark data-c="1">Habrá desayuno para todos los voluntarios.</mark> ¡Apúntate!</p>'},
                     'b': {'t': '<p><i>Después de decirle: «No sabes los datos. Antes de escribirlo, hazme las preguntas que necesites.»</i></p><p><mark data-c="2">Claro. Para escribirlo bien necesito saber:</mark></p><ol><li><mark data-c="2">¿Qué día y a qué hora es?</mark></li><li>¿Dónde hay que ir?</li><li>¿Cuántas personas hacéis falta?</li><li>¿Cómo se apunta la gente?</li></ol><p><mark data-c="3">Cuando me lo digas, te preparo el mensaje.</mark></p>'},
                     'mejor': 'b',
                     'criterios': [{'c': 1, 't': 'No se inventa el día, la hora ni el desayuno.'},
                                   {'c': 2, 't': 'Te pregunta lo que le falta en vez de imaginárselo.'},
                                   {'c': 3, 't': 'Los datos los pones tú.'}],
                     'x': 'La primera parece lista para mandar, pero el sábado 12, la plaza y el desayuno son inventados. Si la mandas así, tendrás vecinos esperando un desayuno que no existe. Pedirle que te pregunte primero es de los mejores trucos que hay.'},
                    {'pide': 'Dame un titular para el cartel del festival de cante.',
                     'a': {'t': '<p><i>Primera respuesta</i></p><p>«Festival de Cante»</p>'},
                     'b': {'t': '<p><i>Después de decirle: «Dame 3 opciones distintas: una seria, una alegre y una con gracia. Que se entiendan de un vistazo.»</i></p><ol><li><mark data-c="1">Seria:</mark> «Festival de Cante de Jerez de los Caballeros»</li><li><mark data-c="1">Alegre:</mark> «¡Llega el festival de cante!»</li><li><mark data-c="1">Con gracia:</mark> «Este sábado, la peña canta»</li></ol><p><mark data-c="2">Si quieres, mezclo dos o pruebo otras.</mark></p>'},
                     'mejor': 'b',
                     'criterios': [{'c': 1, 't': 'Te da varias opciones para elegir.'},
                                   {'c': 2, 't': 'Te invita a seguir afinando.'}],
                     'x': 'La primera no está mal, pero es la única. Pedir varias versiones te deja elegir a ti, que eres quien conoce a la gente de tu pueblo. Y siempre puedes decir «la 3, pero sin “este sábado”».'},
                ]}),
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Con una IA que conversa, lo normal es no acertar a la primera. No es un fallo tuyo ni de la máquina: es como trabajar con alguien nuevo. Le pides, te enseña lo que ha hecho y tú le dices qué cambiar. A eso lo llamamos corregir y [[repreguntar|Volver a escribirle a la IA en el mismo chat para que cambie algo, te explique algo o te pregunte lo que le falta.]]. Y se hace en el mismo chat, porque se acuerda de lo que habéis hablado: no hace falta repetirlo todo.</p>'
             '<p>Lo que funciona:</p>'
             '<ul><li><b>Di qué está mal y cómo lo quieres.</b> No «no me gusta», sino «más corto: 4 líneas» o «quita la copa de vino».</li>'
             '<li><b>Di qué quieres conservar.</b> «Lo demás déjalo igual.» Si no, la IA lo cambia todo y puede estropear lo que estaba bien.</li>'
             '<li><b>Pocas cosas cada vez.</b> Dos o tres correcciones por mensaje; si le pides diez, se le olvida alguna.</li>'
             '<li><b>Pídele que te pregunte.</b> «Antes de escribirlo, hazme las preguntas que necesites.» Así te pide los datos en vez de inventárselos.</li>'
             '<li><b>Pide opciones.</b> «Dame 3 versiones distintas.» Eliges tú, y luego afinas la que más te guste.</li>'
             '<li><b>Pregunta por los datos raros.</b> «¿De dónde has sacado esa hora? Si no la sabes, pon [hora].» Y aunque te conteste muy segura, compruébalo tú: a veces también se inventa la explicación.</li>'
             '<li><b>Si se lía, empieza de cero.</b> Si después de muchas vueltas la conversación es un lío, abre un [[chat nuevo|Una conversación nueva, vacía, en la que la IA no recuerda lo que hablasteis antes.]] y escribe un prompt mejor con todo lo que has aprendido por el camino.</li></ul>'
             '<p>Y al final, siempre: los datos los compruebas tú. La IA puede dejar el texto precioso y la fecha mal.</p>',
             '<h3>La idea clave</h3>'
             '<p>La IA casi nunca acierta a la primera.</p>'
             '<p>No pasa nada. Le dices qué cambiar.</p>'
             '<p>Se lo dices en el mismo chat. La IA se acuerda de lo que hablasteis.</p>'
             '<p>Trucos que funcionan:</p>'
             '<ul><li>Di qué está mal. Por ejemplo: <q>Más corto.</q></li>'
             '<li>Di qué está bien. Por ejemplo: <q>Lo demás, igual.</q></li>'
             '<li>Pídele que te pregunte. Por ejemplo: <q>Pregúntame lo que necesites.</q></li>'
             '<li>Pide varias opciones. Por ejemplo: <q>Dame 3.</q></li></ul>'
             '<p>Al final, tú compruebas las fechas y las horas.</p>'),
            ('dos',
             '<h3>Corregir así, no</h3><ul><li><q>No me gusta.</q> No dice qué falla.</li><li><q>Mejóralo.</q> La IA cambia por cambiar.</li><li><q>Hazlo perfecto.</q> Perfecto para quién: no lo sabe.</li><li>Borrar el chat a la primera y rendirte.</li><li>Pegarle tu DNI o tu teléfono «para que quede más oficial».</li></ul>'
             '<h3>Corregir así, sí</h3><ul class="lista-ok"><li><q>Más corto: como mucho 4 líneas.</q></li><li><q>Quita los emojis; lo demás déjalo igual.</q></li><li><q>Es para personas mayores: frases más cortas.</q></li><li><q>Antes de seguir, pregúntame lo que necesites.</q></li><li><q>Si no sabes la hora, pon [hora].</q></li></ul>',
             '<h3>Así no</h3><ul><li><q>No me gusta.</q></li><li><q>Mejóralo.</q></li><li>Rendirte a la primera.</li></ul>'
             '<h3>Así sí</h3><ul class="lista-ok"><li><q>Más corto.</q></li><li><q>Quita los dibujitos.</q></li><li><q>Pregúntame lo que necesites.</q></li></ul>'),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'clasifica', 'id': 'corregir-y-repreguntar-repreguntas', 'titulo': '¿Buena repregunta?',
                'intro': '<p>Sebas tiene ya un cartel a medias y quiere afinarlo. Estas son cosas que podría escribirle a la IA. ¿Cuáles le ayudan de verdad, cuáles se quedan cortas y cuáles no debería escribir nunca? La primera ya está colocada.</p>',
                'intro_f': '<p>Sebas quiere cambiar su cartel. ¿Qué le escribe a la IA?</p><p>¿Es bueno? ¿Se queda corto? ¿O no se escribe nunca?</p>',
                'categorias': [
                    {'id': 'buena', 't': 'Buena repregunta', 'd': 'Dice qué cambiar o qué necesita', 'p': 'Concreta: qué cambiar, qué conservar o qué te tiene que preguntar.'},
                    {'id': 'corta', 't': 'Se queda corta', 'd': 'No dice qué cambiar', 'p': 'Si no dices qué falla, la IA cambia por cambiar.'},
                    {'id': 'nunca', 't': 'Esto, nunca', 'd': 'Datos que no hay que dar', 'p': 'DNI, cuentas, claves y datos de otras personas: los pones tú al final o no los pones.'}],
                'items': [
                    {'t': 'Más corto: como mucho 4 líneas, que va en la puerta.', 'tf': 'Más corto, que va en la puerta.', 'c': 'buena', 'f': True,
                     'x': 'Dice qué cambiar (más corto), cuánto (4 líneas) y por qué (va en la puerta). Perfecta.',
                     'xf': 'Es buena. Dice qué tiene que cambiar.'},
                    {'t': 'No me gusta.', 'c': 'corta', 'f': True,
                     'x': 'Se entiende el disgusto, pero la IA no sabe qué falla: si es el tono, el largo o un dato. Di qué no te gusta.',
                     'xf': 'Se queda corta. No dice qué está mal.'},
                    {'t': 'Antes de seguir, hazme las preguntas que necesites.', 'tf': 'Pregúntame lo que necesites.', 'c': 'buena', 'f': True,
                     'x': 'Así la IA te pide los datos que le faltan en lugar de inventárselos.',
                     'xf': 'Es buena. Así no se inventa cosas.'},
                    {'t': 'Pon mi DNI y mi teléfono para que sepan que es oficial.', 'tf': 'Pon mi DNI en el cartel.', 'c': 'nunca', 'f': True,
                     'x': 'Un cartel no necesita tu DNI, y el teléfono, si hace falta, lo escribes tú al final. Nada de eso tiene que pasar por la IA.',
                     'xf': 'Nunca. Tu DNI no se lo das a la IA.'},
                    {'t': 'Mejóralo.', 'c': 'corta', 'f': True,
                     'x': 'Es la repregunta más común y la que peor funciona: la IA alarga, adorna y a veces cambia datos que estaban bien.',
                     'xf': 'Se queda corta. La IA no sabe qué mejorar.'},
                    {'t': 'Quita los emojis y lo de «arte en estado puro»; lo demás déjalo igual.', 'c': 'buena',
                     'x': 'Dice qué quitar y qué conservar. Así no te estropea lo que ya estaba bien.'},
                    {'t': '¿De dónde has sacado las nueve de la noche? Si no sabes la hora, pon [hora].', 'c': 'buena',
                     'x': 'Pillas el dato inventado y le das una salida: un hueco que rellenas tú.'},
                    {'t': 'Otra vez.', 'c': ['corta', 'buena'],
                     'x': 'Pedir otra versión a veces sirve, porque cada respuesta sale un poco distinta. Pero si dices qué buscas («otra, más alegre»), aciertas antes.'},
                    {'t': 'Hazlo perfecto.', 'c': 'corta',
                     'x': '«Perfecto» para la IA no significa nada: no sabe qué es perfecto para ti ni para tu pueblo. Dile cómo lo quieres.'},
                    {'t': 'Es para gente mayor: frases cortas y nada de palabras raras.', 'c': 'buena',
                     'x': 'Cambia el tono y el público, y explica por qué. Muy buena.'},
                    {'t': 'Te paso el número de cuenta de la peña para que lo pongas al final.', 'c': 'nunca',
                     'x': 'Si alguien tiene que pagar, pide un hueco [cuenta] y escríbelo tú al final. Los números del banco no se pegan en un chat de IA.'},
                    {'t': 'Dame tres versiones distintas y elijo yo.', 'c': 'buena',
                     'x': 'Te deja elegir a ti, y luego afinas la que más te guste.'},
                    {'t': 'Eres un inútil, lo haces todo mal.', 'c': 'corta',
                     'x': 'Desahogarse no ayuda: la IA no sabe qué está mal. Respira y di qué cambiarías.'},
                    {'t': 'Pon los nombres y los teléfonos de todos los socios, que te los paso.', 'c': 'nunca',
                     'x': 'Los datos de otras personas no son tuyos para darlos. Para un cartel o un aviso no hacen ninguna falta.'}],
                'reto': {'t': 'Ahora tú: escribe una buena repregunta para tu cartel o tu mensaje de la lección 4.2.', 'tf': 'Escribe qué le cambiarías a tu mensaje.', 'ph': 'por ejemplo, de usted y sin emojis; lo demás déjalo igual'}}),
            ('tarea',
             '<h3>Tarea del módulo · 15 minutos: deja tu cartel o tu mensaje listo</h3>'
             '<p>Recupera el cartel o el mensaje que conseguiste en la lección 4.2. Si cerraste el chat, abre uno nuevo y pega tu prompt otra vez. Ahora vas a dejarlo listo para usar:</p>'
             '<ol><li><b>Primera corrección:</b> lo que más falla, en concreto. Por ejemplo: <q>Más corto, como mucho 4 líneas. Lo demás déjalo igual.</q></li>'
             '<li><b>Que te pregunte:</b> escribe <q>¿Qué datos te faltan para dejarlo bien? Pregúntamelos.</q> Contesta a sus preguntas, pero sin datos personales: donde vaya un teléfono o una cuenta, pide un hueco.</li>'
             '<li><b>Opciones:</b> pídele <q>Dame 2 versiones: una más seria y otra más alegre.</q> Elige una y, si quieres, afínala: <q>La segunda, pero de usted.</q></li>'
             '<li><b>La pregunta final:</b> <q>¿Qué datos de este texto tengo que comprobar yo antes de usarlo?</q> Y compruébalos de verdad: fechas, horas, lugar, nombres y precios.</li>'
             '<li>Rellena los huecos tú, y úsalo: mándalo al grupo, imprímelo o cuélgalo en la puerta. <b>Con esto, has hecho la tarea del módulo 4.</b></li></ol>'
             '<p>Apunta cuántas veces has corregido a la IA hasta quedarte contento. Si son tres o cuatro, es lo normal: así se trabaja con ella.</p>'
             '<p>Si no quieres usar ninguna IA todavía, haz el ejercicio con una persona: dale tu texto, pídele que te diga una cosa que cambiaría y practica a pedírselo en concreto, como se lo pedirías a la IA.</p>',
             '<h3>Tarea del módulo · 15 minutos</h3>'
             '<p>Busca el cartel o el mensaje de la lección 4.2.</p>'
             '<ol><li>Dile a la IA qué tiene que cambiar. Por ejemplo: <q>Más corto. Lo demás, igual.</q></li>'
             '<li>Escribe: <q>Pregúntame lo que necesites.</q></li>'
             '<li>Contesta a sus preguntas. No le des tu teléfono ni tu DNI.</li>'
             '<li>Pide: <q>Dame 2 versiones.</q> Elige una.</li>'
             '<li>Mira bien las fechas y las horas.</li>'
             '<li>Usa tu cartel o tu mensaje. ¡Tarea hecha!</li></ol>'
             '<p>Puedes hacerlo con alguien de tu familia.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>Corregir y repreguntar es lo que convierte a la IA en una ayuda de verdad:</p>'
             '<ul><li><b>En el trabajo:</b> cuando una respuesta te sirva a medias, no empieces de cero: corrige lo que falla y guarda el prompt final, el que ya incluye tus correcciones. La próxima vez empezarás desde ahí.</li>'
             '<li><b>En casa:</b> si te explica una carta del banco o del médico y no lo entiendes, repregunta: <q>Explícamelo más fácil, con un ejemplo.</q> Y lo que tenga consecuencias, confírmalo con el banco o con tu médico.</li>'
             '<li><b>En el pueblo o la asociación:</b> pídele que te pregunte antes de escribir el aviso de la excursión o el cartel de la fiesta: así no se inventa horarios ni lugares. Y antes de mandarlo, que lo lea otra persona de la junta.</li></ul>',
             '<ul><li><b>En el trabajo:</b> corrige lo que falla. No empieces otra vez.</li>'
             '<li><b>En casa:</b> si no entiendes algo, pide: <q>Más fácil, por favor.</q></li>'
             '<li><b>En el pueblo:</b> pide a la IA que te pregunte antes de escribir un aviso.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>Enséñale a alguien de tu entorno la primera versión de tu cartel o tu mensaje y la última. Cuéntale qué le dijiste a la IA para llegar de una a otra. Y pregúntale: <b>¿tú qué le habrías corregido?</b></p>'
             '<p>Si quieres, mándanos por WhatsApp tu versión final (sin datos personales) y la repregunta que mejor te funcionó.</p>',
             '<p>Enseña a una persona tu primer mensaje y el último.</p><ul><li>Cuéntale qué le dijiste a la IA para mejorarlo.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'corregir-y-repreguntar-explica', 'titulo': 'Explícaselo a…', 'tema': 'cómo corregir a una IA cuando no te gusta lo que contesta',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'La idea, en una frase', 'lf': 'Si no te gusta lo que dice la IA…', 'ph': 'no lo borres: dile qué tiene que cambiar'},
                    {'l': 'Un truco que funciona', 'lf': 'Un truco', 'ph': 'pedirle que te pregunte lo que le falta antes de escribir'},
                    {'l': 'Lo que no hay que olvidar', 'lf': 'No olvides', 'ph': 'comprobar tú las fechas, las horas y los nombres antes de usarlo'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('La primera respuesta de la IA no te convence. ¿Qué es lo más útil?',
                 [('Decirle en concreto qué cambiar y qué dejar igual', True, False),
                  ('Escribirle solo «mejóralo»', False, False),
                  ('Borrarlo todo y pensar que la IA no sirve', False, True),
                  ('Pagar la versión de pago para que acierte a la primera', False, True)],
                 'Corregir en concreto («más corto», «quita la copa de vino», «lo demás igual») es lo que mejor funciona, y es gratis. «Mejóralo» hace que cambie por cambiar.',
                 'Dile qué tiene que cambiar.'),
                ('¿Para qué sirve escribir «Antes de escribirlo, hazme las preguntas que necesites»?',
                 [('Para que te pida los datos que le faltan en vez de inventárselos', True, False),
                  ('Para que tarde más en contestar', False, False),
                  ('Para que te haga un examen', False, True),
                  ('Para que te pida tu DNI', False, True)],
                 'Así la IA no rellena los huecos con lo más típico: te pregunta el día, la hora o el lugar. Los datos personales no hacen falta: pide un hueco.',
                 'Así te pregunta los datos. No se los inventa.'),
                ('Después de tres correcciones, el cartel te encanta. ¿Qué te queda por hacer?',
                 [('Comprobar yo las fechas, las horas, el lugar y los nombres antes de colgarlo', True, False),
                  ('Nada: si me gusta, es que está bien', False, False),
                  ('Preguntarle a la IA si está segura y fiarme de lo que diga', False, True),
                  ('Añadir mi teléfono personal y mi DNI', False, True)],
                 'Un texto puede quedar precioso y tener la fecha mal. La IA no sabe cuándo es tu festival: lo sabes tú. Lo verás más en «Errores e invenciones».',
                 'Tú compruebas las fechas y las horas.'),
            ]),
            ('texto',
             '<p><label for="reflexion-4-3"><b>Tu reflexión en una línea:</b> ¿qué repregunta te ha funcionado mejor con tu cartel o tu mensaje, y por qué crees que ha funcionado?</label></p>'
             '<p><textarea id="reflexion-4-3" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-4-3-f"><b>Escribe una frase:</b> ¿qué le dirías a la IA si no te gusta lo que contesta?</label></p>'
             '<p><textarea id="reflexion-4-3-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('errores-e-invenciones', 'Errores e invenciones'), ('en-el-pueblo', 'En el pueblo y la asociación')],
}
