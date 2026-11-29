# Lección 6.3 · En el pueblo y la asociación
# Versión Fácil: BORRADOR pendiente de validar con personas usuarias de Euexia.
# Formato de cada paso: lista de bloques (tipo, normal, facil). Las palabras del glosario se
# escriben como [[palabra|definición]].

from reglas_prompts import GALERIA

# Constructor con casos de asociación y ayuntamiento (cada chip enciende su ingrediente en el evaluador).
PASOS_PUEBLO = [
    {'k': 'rol', 't': '¿Quién eres?', 'tf': '¿Quién eres?', 'chips': [
        {'t': 'Soy el secretario de una asociación cultural de Feria', 'f': True},
        {'t': 'Soy concejala de un ayuntamiento pequeño', 'f': True},
        {'t': 'Soy la presidenta del AMPA del colegio'},
        {'t': 'Soy voluntario en una asociación de personas con discapacidad'}]},
    {'k': 'tarea', 't': '¿Qué quieres que haga?', 'tf': '¿Qué quieres?', 'chips': [
        {'t': 'Escribe el texto del cartel de las fiestas', 'f': True},
        {'t': 'Escribe un aviso en lectura fácil', 'f': True},
        {'t': 'Resume en puntos el borrador del acta que te pego'},
        {'t': 'Dame ideas de actividades para el día de la asociación'}]},
    {'k': 'contexto', 't': '¿Para qué es?', 'tf': '¿Para qué es?', 'chips': [
        {'t': 'para anunciar la verbena del sábado en la plaza', 'f': True},
        {'t': 'para avisar a los vecinos de que el lunes se corta el agua por la mañana', 'f': True},
        {'t': 'para mandarlo a los socios que no vinieron a la reunión'},
        {'t': 'para que vengan familias con niños y personas mayores'}]},
    {'k': 'formato', 't': '¿Cómo lo quieres?', 'tf': '¿Cómo de largo?', 'chips': [
        {'t': 'En 4 líneas, para un cartel', 'f': True},
        {'t': 'En menos de 60 palabras, para el grupo de WhatsApp', 'f': True},
        {'t': 'En 5 puntos cortos'},
        {'t': 'En una tabla con día, hora y actividad'}]},
    {'k': 'tono', 't': '¿Con qué tono?', 'tf': '¿Cómo tiene que sonar?', 'chips': [
        {'t': 'En lectura fácil, con frases cortas y una idea por frase', 'f': True},
        {'t': 'Con un tono alegre y cercano', 'f': True},
        {'t': 'Con un tono formal y claro'},
        {'t': 'Con palabras sencillas, para todos los públicos'}]},
    {'k': 'limites', 't': '¿Qué no quieres?', 'tf': '¿Qué no quieres?', 'chips': [
        {'t': 'No te inventes horas ni lugares: pon [hora] y [lugar]', 'f': True},
        {'t': 'Sin palabras en inglés ni siglas', 'f': True},
        {'t': 'No pongas nombres de socios ni lo que debe cada uno'},
        {'t': 'Si algo del acta no queda claro, márcalo con [revisar]'}]},
]

LECCION = {
    'id': 'en-el-pueblo',
    'modulo': 6,
    'num': '6.3',
    'titulo': 'En el pueblo y la asociación',
    'minutos': 25,
    'descripcion': 'La IA para asociaciones y ayuntamientos pequeños: carteles de fiestas, actas, avisos claros en lectura fácil y lo que siempre deciden las personas. Lección 6.3 del curso gratis IA sin miedo.',
    'validada': False,
    'pasos': [
        ('Situación', [
            ('texto',
             '<p>Ramón tiene 66 años, fue mecánico en Feria toda su vida y ahora, ya jubilado, es el secretario de la asociación cultural del pueblo. Este mes le ha caído todo junto: el cartel de la verbena, pasar a limpio el [[acta|Documento donde se apunta lo que se habló y se decidió en una reunión. La aprueba la junta y la firma el secretario.]] de la última asamblea y un encargo de Sonia, la concejala: «Ramón, el ayuntamiento quiere que los avisos lleguen a todo el mundo, también a las personas mayores y a las que tienen dificultades para entender. ¿Nos ayudáis a escribirlos en [[lectura fácil|Forma de escribir con frases cortas, palabras de todos los días y una idea por frase, para que lo entienda todo el mundo. Se comprueba con personas que tienen dificultades para leer.]]?».</p>'
             '<p>Ramón se ríe: «Yo de carteles y de lectura fácil sé lo justo». Su vecina Maribel, que ha hecho este curso, le dice: «Pues con la IA lo sacas en una tarde. Pero las horas de la verbena las pones tú, que la última vez el cartel decía que la orquesta tocaba en la plaza de otro pueblo».</p>'
             '<p>En esta lección vas a ver cómo la IA ayuda a una asociación o a un ayuntamiento pequeño a comunicar mejor, y qué tiene que seguir decidiendo la gente.</p>',
             '<p>Ramón tiene 66 años.</p>'
             '<p>Es el secretario de una asociación de Feria.</p>'
             '<p>Tiene que hacer el cartel de la fiesta.</p>'
             '<p>Tiene que pasar a limpio el acta de la reunión.</p>'
             '<p>El ayuntamiento quiere avisos en lectura fácil. Así los entiende todo el mundo.</p>'
             '<p>En esta lección vas a ver cómo ayuda la IA a una asociación.</p>'),
        ]),
        ('Descubre', [
            ('info',
             '<h3>La idea clave</h3>'
             '<p>Una asociación o un ayuntamiento pequeño viven de comunicar: carteles, avisos, actas, convocatorias, mensajes al grupo de socios. Casi siempre lo hace una persona voluntaria, por la noche y con prisas. Ahí la IA es una gran ayuda: hace el primer borrador, resume una reunión larga, propone ideas de actividades y convierte un [[bando|Aviso oficial del alcalde o del ayuntamiento para todos los vecinos.]] lleno de palabras de oficina en un aviso que entiende todo el mundo.</p>'
             '<p>La lectura fácil merece un apartado. La IA te ayuda mucho a acortar frases y cambiar palabras difíciles, pero un texto no es lectura fácil solo porque lo diga la IA: <b>de verdad lo es cuando lo leen personas con dificultades de comprensión y lo entienden</b>. Si en tu asociación o en tu pueblo hay un grupo de validación, pásaselo. Si no, pídele a dos o tres personas que lo lean y te digan qué no entienden.</p>'
             '<p>Y lo que no cambia: las fechas, horas y lugares los pones tú; lo que se decide en una junta lo deciden las personas, y el acta oficial la aprueba la junta y la firma quien corresponda. En el chat no se pegan los nombres de los socios con sus cuotas, sus teléfonos o sus problemas.</p>',
             '<h3>La idea clave</h3>'
             '<p>La IA ayuda a la asociación a escribir carteles y avisos.</p>'
             '<p>También resume las reuniones.</p>'
             '<p>La IA puede escribir más fácil.</p>'
             '<p>Pero un texto es fácil si lo entienden las personas.</p>'
             '<p>Pide a otras personas que lo lean.</p>'
             '<p>Las horas y los lugares los pones tú.</p>'
             '<p>Las decisiones las toman las personas.</p>'),
            ('lab', {
                'tipo': 'elige-la-mejor', 'id': 'en-el-pueblo-elige', 'titulo': '¿Qué texto sirve para el pueblo?',
                'intro': '<p>Ramón le ha pedido a la IA el aviso, el cartel y el resumen del acta. En cada caso tienes dos respuestas. Quédate con la que pondrías tú en el tablón del ayuntamiento o en el grupo de socios, y mira los criterios.</p>',
                'intro_f': '<p>Lee los dos textos. Elige el que se entiende mejor.</p>',
                'rondas': [
                    {'f': True, 'pide': 'Escribe en lectura fácil este aviso: «Se comunica a la ciudadanía que, con motivo de obras de mejora en la red de abastecimiento, el suministro de agua potable quedará interrumpido el lunes en horario de mañana».', 'mejor': 'b',
                     'a': {'t': '<p><mark data-c="1">Se informa a todos los vecinos y vecinas de la localidad de que, debido a las obras de mejora que se van a realizar en la red municipal de abastecimiento,</mark> <mark data-c="2">el suministro quedará interrumpido</mark> el lunes por la mañana.</p>'},
                     'b': {'t': '<p><b>El lunes no hay agua por la mañana.</b></p><p><mark data-c="1">El ayuntamiento arregla las tuberías.</mark></p><p><mark data-c="2">No sale agua del grifo</mark> desde las [hora] hasta las [hora].</p><p><mark data-c="3">Guarda agua el domingo.</mark></p>'},
                     'criterios': [
                         {'c': 1, 't': 'Frases cortas, con una idea por frase.', 'tf': 'Frases cortas.'},
                         {'c': 2, 't': 'Palabras de todos los días («no sale agua del grifo»), no de oficina («suministro»).', 'tf': 'Palabras fáciles.'},
                         {'c': 3, 't': 'Dice qué tienes que hacer tú.', 'tf': 'Dice qué hacer.'}],
                     'x': 'La A sigue siendo un texto de oficina: una frase larguísima y palabras como «suministro». La B va al grano, con frases cortas, y además deja las horas para que las ponga el ayuntamiento. Aun así, antes de colgarla, que la lea alguien con dificultades de comprensión.',
                     'xf': 'La B tiene frases cortas y palabras fáciles. Se entiende mejor.'},
                    {'f': True, 'pide': 'Escribe el texto del cartel de la verbena del sábado en la plaza de Feria. Pon [hora] donde vaya la hora.', 'mejor': 'a',
                     'a': {'t': '<p><b>¡Verbena en la plaza!</b></p><p>Sábado a las <mark data-c="1">[hora]</mark>.</p><p>Música, baile y bar de la asociación.</p><p>Ven con tu familia. <mark data-c="2">Organiza: Asociación Cultural [nombre].</mark></p>'},
                     'b': {'t': '<p><b>¡Gran verbena!</b></p><p>Sábado a las <mark data-c="1">23:30 h</mark>, con la actuación estelar de <mark data-c="1">la orquesta Los Luceros del Sur</mark>.</p><p><mark data-c="2">Entrada: 5 euros.</mark></p>'},
                     'criterios': [
                         {'c': 1, 't': 'No se inventa horas ni orquestas: deja el hueco para el dato.', 'tf': 'No se inventa la hora.'},
                         {'c': 2, 't': 'No añade precios ni datos que nadie le dio.', 'tf': 'No se inventa el precio.'}],
                     'x': 'La B suena muy bien, pero se ha inventado la hora, la orquesta y hasta el precio de la entrada. La A deja huecos para los datos que solo sabe la asociación.',
                     'xf': 'La B se inventa la hora y la orquesta. La A deja el hueco.'},
                    {'pide': 'Resume en 5 puntos el borrador del acta de la asamblea para mandarlo al grupo de socios.', 'mejor': 'b',
                     'a': {'t': '<ul><li>Se aprueban las cuentas del año.</li><li><mark data-c="1">Pepe Gómez y Lola Ruiz deben las cuotas de dos años.</mark></li><li>La excursión será en primavera.</li><li><mark data-c="2">La junta decide subir la cuota a 30 euros.</mark></li><li>Próxima reunión en marzo.</li></ul>'},
                     'b': {'t': '<ul><li>Se aprueban las cuentas del año.</li><li>Se recuerda a quien tenga cuotas pendientes que pase por la sede.</li><li>La excursión será en primavera.</li><li><mark data-c="2">Sobre la cuota: [revisar], en el borrador no queda claro si se aprobó.</mark></li><li>Próxima reunión en marzo.</li></ul>'},
                     'criterios': [
                         {'c': 1, 't': 'No señala a socios con nombre y apellidos en un grupo de WhatsApp.'},
                         {'c': 2, 't': 'No da por decidido lo que el acta no deja claro: lo marca para revisar.'}],
                     'x': 'La A pone en el grupo quién debe dinero (eso no se publica) y da por aprobada una subida que el acta no dejaba clara. La B respeta a los socios y marca lo dudoso. El acta oficial, en cualquier caso, la aprueba la junta.'}]}),
        ]),
        ('Prueba', [
            ('lab', {
                'tipo': 'constructor-prompts', 'id': 'en-el-pueblo-constructor', 'titulo': 'Monta un prompt para tu asociación o tu pueblo', 'pasos': PASOS_PUEBLO,
                'intro': '<p>Monta el prompt del cartel de Ramón, el del aviso del agua de Sonia o el de tu propia asociación. Elige una opción en cada paso o escribe la tuya con «Otro…». Después, llévalo al evaluador.</p>',
                'intro_f': '<p>Elige una opción en cada paso. El mensaje para la IA se escribe solo. Después, cópialo.</p>'}),
            ('lab', {
                'tipo': 'evaluador-prompts', 'id': 'en-el-pueblo-evaluador', 'titulo': 'Evaluador de prompts', 'inicial': 'Haz el cartel de las fiestas.', 'galeria': GALERIA,
                'intro': '<p>Así empezó Ramón: «Haz el cartel de las fiestas». Mejóralo hasta que la IA no tenga que adivinar nada, o pega aquí el prompt que has montado arriba. Abajo tienes ejemplos de antes y después, y uno es de una asociación.</p>',
                'intro_f': '<p>Escribe un mensaje para la IA. Mira la nota. Añade lo que falta.</p>'}),
            ('tarea',
             '<h3>Tarea guiada · 15 minutos</h3>'
             '<ol><li>Busca un aviso de verdad: un bando del ayuntamiento, la convocatoria de tu asociación o un cartel del tablón. Si tiene nombres de personas, quítalos.</li>'
             '<li>Abre un chat de IA gratis y escribe: <q>Reescribe este aviso en lectura fácil, con frases cortas, una idea por frase y palabras de todos los días. No cambies las fechas, las horas ni los lugares. Si algo no está claro, márcalo con [revisar].</q> Y pega el aviso debajo.</li>'
             '<li>Compara los dos textos: ¿están las mismas fechas, horas y lugares? ¿Se ha inventado algo?</li>'
             '<li>Dáselo a leer a dos personas distintas (una persona mayor, alguien con dificultades para leer, un niño de 10 años) y pregúntales qué han entendido. Cambia lo que no se entienda.</li></ol>'
             '<p>Si quieres hacer también la imagen del cartel con IA, recuerda lo que viste en el módulo 5 sobre derechos de autor, y revisa las letras: las IA de imágenes todavía escriben mal los textos dentro del dibujo. Es mejor poner el texto tú encima.</p>',
             '<h3>Tarea · 15 minutos</h3>'
             '<ol><li>Busca un aviso del ayuntamiento o de tu asociación.</li>'
             '<li>Pide a la IA que lo escriba en lectura fácil.</li>'
             '<li>Mira si las fechas y las horas están bien.</li>'
             '<li>Pide a otra persona que lo lea.</li>'
             '<li>Pregúntale qué ha entendido.</li></ol>'
             '<p>Hazlo con alguien de tu asociación si quieres.</p>'),
        ]),
        ('Conecta', [
            ('texto',
             '<p>En el pueblo, lo que has aprendido sirve para que todo el mundo se entere:</p>'
             '<ul><li><b>La fórmula (módulo 4):</b> «para personas mayores», «en lectura fácil» o «para el grupo de WhatsApp» cambian por completo el aviso. Y «no te inventes horas» evita el cartel con la orquesta equivocada.</li>'
             '<li><b>Imágenes y derechos (módulos 3 y 5):</b> si el cartel lleva una imagen hecha con IA, que no copie el escudo, una foto o el dibujo de nadie, y di que está hecha con IA si alguien puede confundirla con una foto real.</li>'
             '<li><b>Bulos (módulo 5):</b> en los grupos del pueblo corren bulos muy rápido. Una asociación que avisa claro y a tiempo es la mejor vacuna.</li></ul>'
             '<p>Y se conecta con el resto de tu vida: los mismos trucos te sirven <b>en el trabajo</b> (lección 6.1) y <b>en casa</b> (lección 6.2).</p>',
             '<ul><li><b>Pide bien:</b> di para quién es el aviso.</li>'
             '<li><b>Revisa:</b> mira las horas y los lugares.</li>'
             '<li><b>Imágenes:</b> no copies el dibujo de otra persona.</li>'
             '<li><b>Avisa claro:</b> así no corren bulos.</li></ul>'),
        ]),
        ('Comparte', [
            ('texto',
             '<p>¿Estás en alguna asociación, en el AMPA, en la cofradía, en el club o en la comisión de fiestas? Cuéntale a quien lleva los papeles cómo le puede ayudar la IA, y ofrécete a hacer juntos el próximo aviso en lectura fácil. Un aviso que entiende todo el mundo es un pueblo más unido.</p>'
             '<p>Si quieres, mándanos por WhatsApp el antes y el después de vuestro aviso.</p>',
             '<p>Cuéntale a alguien de tu asociación:</p><ul><li>La IA ayuda a hacer avisos fáciles.</li><li>Las horas las pone una persona.</li><li>Pide a otras personas que lo lean.</li></ul>'),
            ('lab', {
                'tipo': 'explicaselo', 'id': 'en-el-pueblo-explica', 'titulo': 'Explícaselo a…', 'tema': 'cómo puede ayudar la IA a una asociación',
                'intro': '<p>Elige a quién se lo cuentas y rellena los huecos con tus palabras. Después, mándaselo por WhatsApp o cópialo.</p>',
                'intro_f': '<p>Elige a una persona. Escribe con tus palabras. Mándalo por WhatsApp.</p>',
                'huecos': [
                    {'l': 'Para qué sirve, en una frase', 'lf': 'La IA ayuda a…', 'ph': 'hacer los carteles y los avisos en una tarde'},
                    {'l': 'Un ejemplo del pueblo', 'lf': 'Un ejemplo', 'ph': 'pasar el bando del agua a lectura fácil para que lo entienda todo el mundo'},
                    {'l': 'Lo que deciden siempre las personas', 'lf': 'Las personas…', 'ph': 'las horas, lo que se aprueba en la junta y quién lo valida'},
                ]}),
        ]),
        ('Piensa', [
            ('quiz', [
                ('La IA ha pasado un aviso del ayuntamiento a lectura fácil. ¿Qué falta antes de colgarlo?',
                 [('Que lo lean personas con dificultades de comprensión y digan si lo entienden', True, False),
                  ('Nada: si lo dice la IA, ya es lectura fácil', False, False),
                  ('Ponerle más palabras técnicas para que parezca oficial', False, True),
                  ('Traducirlo al inglés', False, True)],
                 'La IA ayuda a simplificar, pero un texto es de lectura fácil de verdad cuando lo comprueban las personas que lo van a leer.',
                 'Que lo lean otras personas y lo entiendan.'),
                ('El cartel de la verbena que ha hecho la IA pone una hora y una orquesta. ¿Qué haces?',
                 [('Compruebo la hora y la orquesta con la comisión antes de imprimirlo', True, False),
                  ('Lo imprimo: seguro que lo ha sacado de internet', False, False),
                  ('Le pido a la IA que añada también el precio', False, True),
                  ('Lo cuelgo y espero a ver si alguien se queja', False, True)],
                 'La IA se inventa con mucha seguridad horas, nombres y precios. Pídele que deje [hora] y rellénalo tú.',
                 'Compruebo la hora antes de imprimir.'),
                ('¿Qué no debería ir en un resumen del acta para el grupo de WhatsApp?',
                 [('Los nombres de los socios que deben cuotas', True, False),
                  ('La fecha de la próxima reunión', False, False),
                  ('Que se aprobaron las cuentas del año', False, True),
                  ('El lugar de la excursión', False, True)],
                 'Los datos personales de los socios no se publican ni se pegan en un chat de IA. Los acuerdos generales, sí.',
                 'Los nombres de quien debe dinero no se ponen.'),
            ]),
            ('texto',
             '<p><label for="reflexion-6-3"><b>Tu reflexión en una línea:</b> ¿qué aviso, cartel o papel de tu pueblo o tu asociación harías con ayuda de la IA, y quién lo revisaría?</label></p>'
             '<p><textarea id="reflexion-6-3" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'
             '<p style="font-size:.9rem;color:var(--m)">Lo que escribas aquí no se guarda ni se envía a ningún sitio.</p>',
             '<p><label for="reflexion-6-3-f"><b>Escribe una frase:</b> ¿qué aviso de tu pueblo harías más fácil?</label></p>'
             '<p><textarea id="reflexion-6-3-f" rows="2" style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--l)"></textarea></p>'),
        ]),
    ],
    'conecta': [('la-formula', 'La fórmula: quién eres, qué quieres, cómo lo quieres'), ('derechos-de-autor', 'Derechos de autor')],
}
