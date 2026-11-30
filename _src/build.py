#!/usr/bin/env python3
"""Genera la web estática de AcademiAmable en la raíz del repositorio.

    python3 _src/build.py

Lee el contenido de _src/contenido/ y escribe cada página en su carpeta (index.html),
más estilos.css, app.js, sw.js, sitemap.xml, robots.txt y llms.txt.
"""
import hashlib, html, json, math, os, re, sys, datetime

SRC = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(SRC)
sys.path.insert(0, os.path.join(SRC, 'contenido'))
from curso_ia import CURSO          # noqa: E402
import ilustraciones                 # noqa: E402
import glob as _glob, importlib as _imp  # noqa: E402
# Todas las lecciones de contenido/leccion_M_L.py se cargan solas, en orden de módulo y lección.
_LEC_MODS = sorted((tuple(int(x) for x in os.path.basename(f)[8:-3].split('_')), os.path.basename(f)[:-3])
                   for f in _glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contenido', 'leccion_*_*.py')))
_LEC_LIST = [_imp.import_module(n).LECCION for _, n in _LEC_MODS]
from repaso import REPASO, CALENTAMIENTO  # noqa: E402
for _f in sorted(_glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contenido', 'repaso_m*.py'))):
    REPASO.update(_imp.import_module(os.path.basename(_f)[:-3]).REPASO)
from reglas_prompts import REGLAS    # noqa: E402

LECCIONES = {L['id']: L for L in _LEC_LIST}
DOM = 'https://academiamable.es'
WA = '34639924211'                  # Provisional: el WhatsApp de IA-Mable (pendiente de decidir)
WA_TXT = '+34 639 924 211'
HOY = datetime.date.today().isoformat()
ENTIDAD = {
    'nombre': 'Asociación Euexia Rural', 'cif': 'G06725477',
    'dir': 'Calle Calzada, 24, 06380 Jerez de los Caballeros (Badajoz)',
    'registro': 'Registro de Asociaciones de la Junta de Extremadura, n.º 7076, Sección 1.ª',
    'correo': 'proyectos@euexiarural.com',
}
PAGINAS = []   # (ruta, prioridad) para el sitemap
LLMS = []      # (titulo, url, descripcion)

e = html.escape


def leer(n):
    with open(os.path.join(SRC, n), encoding='utf-8') as f:
        return f.read()


def escribir(ruta, txt):
    p = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(txt)


def huella(txt):
    return hashlib.sha1(txt.encode()).hexdigest()[:8]


CSS = leer('estilos.css')
JS = leer('app.js') + '\n' + leer('cuenta.js')
LABJS = leer('labs.js')
V_CSS, V_JS, V_LAB = huella(CSS), huella(JS), huella(LABJS)

# ---------- Ilustraciones y fotos ----------
def ilu(nombre, w, h, clase='', lazy=True, alt=''):
    """Ilustración propia de img/ilus/. Decorativa por defecto (alt vacío)."""
    carga = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    c = f' class="{clase}"' if clase else ''
    return f'<img{c} src="/img/ilus/{nombre}.svg" width="{w}" height="{h}" alt="{e(alt)}"{carga} decoding="async">'


def medidas_imagen(ruta):
    """Ancho y alto de una foto .webp, .jpg o .png sin librerías externas."""
    with open(ruta, 'rb') as f:
        d = f.read(64 * 1024)
    if d[:4] == b'RIFF' and d[8:12] == b'WEBP':
        ch = d[12:16]
        if ch == b'VP8 ':
            return int.from_bytes(d[26:28], 'little') & 0x3FFF, int.from_bytes(d[28:30], 'little') & 0x3FFF
        if ch == b'VP8L':
            b = int.from_bytes(d[21:25], 'little')
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
        if ch == b'VP8X':
            return int.from_bytes(d[24:27], 'little') + 1, int.from_bytes(d[27:30], 'little') + 1
    if d[:8] == b'\x89PNG\r\n\x1a\n':
        return int.from_bytes(d[16:20], 'big'), int.from_bytes(d[20:24], 'big')
    if d[:2] == b'\xff\xd8':
        i = 2
        while i < len(d) - 9:
            if d[i] != 0xFF:
                i += 1; continue
            mk, ln = d[i + 1], int.from_bytes(d[i + 2:i + 4], 'big')
            if mk in (0xC0, 0xC1, 0xC2):
                return int.from_bytes(d[i + 7:i + 9], 'big'), int.from_bytes(d[i + 5:i + 7], 'big')
            i += 2 + ln
    return None


# Huecos para fotos (opcionales). Si el archivo existe en img/fotos/ (.webp, .jpg o .png), se usa
# en lugar de la ilustración. El texto alternativo describe la foto: cámbialo aquí si cambias la foto.
FOTOS = {
    'portada': 'Una vecina y un joven miran juntos un móvil, sentados en un poyete de una calle encalada de un pueblo de Extremadura.',
    'modulo-1': 'Un agricultor mira sorprendido su móvil en un olivar.',
    'modulo-2': 'El dueño de un bar habla con el asistente de voz de su móvil detrás de la barra.',
    'modulo-3': 'Una peluquera consulta el móvil y una tablet en su peluquería.',
    'modulo-4': 'Un chico escribe en un portátil en la mesa de la cocina, con una libreta al lado.',
    'modulo-5': 'Un matrimonio mayor revisa con desconfianza un mensaje en el móvil, sentado en el sofá.',
    'modulo-6': 'Vecinos de varias edades, uno en silla de ruedas, trabajan juntos con un portátil en un local municipal.',
    'publico-pymes': 'La dueña de una tienda de productos locales atiende un pedido con el móvil detrás del mostrador.',
    'publico-mayores': 'Dos amigas mayores ríen mirando una tablet en un banco de la plaza del pueblo.',
    'publico-comprension': 'Un joven con síndrome de Down usa una tablet, acompañado por una educadora.',
    'publico-entidades': 'Una formadora da un taller práctico con el móvil a un grupo de adultos.',
}


def ruta_foto(clave):
    for ext in ('webp', 'jpg', 'png'):
        r = os.path.join(RAIZ, 'img', 'fotos', f'{clave}.{ext}')
        if os.path.exists(r):
            return r, f'/img/fotos/{clave}.{ext}'
    return None, None


HAY_FOTOS = any(ruta_foto(k)[0] for k in FOTOS)


def foto_o_ilu(clave, ilu_html, clase='', hero=False, alt=None):
    """Devuelve la foto de img/fotos/ si existe (con medidas, alt y carga correctas) o, si no, la ilustración."""
    r, url = ruta_foto(clave)
    wh = medidas_imagen(r) if r else None
    if not wh:
        return ilu_html
    carga = 'fetchpriority="high"' if hero else 'loading="lazy"'
    peq = os.path.join(RAIZ, 'img', 'fotos', clave + '-600.webp')
    srcset = (f'srcset="/img/fotos/{clave}-600.webp 600w, {url} {wh[0]}w" sizes="(max-width: 700px) 92vw, 600px" '
              if os.path.exists(peq) else '')
    return (f'<img class="{clase} foto" src="{url}" {srcset}width="{wh[0]}" height="{wh[1]}" '
            f'alt="{e(alt if alt is not None else FOTOS.get(clave, ""))}" {carga} decoding="async">')


MOD_ICO = {n: f'modulo-{n}' for n in range(1, 7)}


def marco_modulo(n, clase='marco', hero=False):
    """Marco 4:3 del módulo: su foto si existe; si no, el emblema sobre el color del módulo."""
    f = foto_o_ilu(f'modulo-{n}', '', 'marco-foto', hero=hero)
    if f:
        return f'<div class="{clase} con-foto">{f}</div>'
    return f'<div class="{clase}" aria-hidden="true">{ilu(MOD_ICO[n], 160, 160, "marco-emb")}</div>'
PASO_ICO = {'Situación': 'situacion', 'Descubre': 'descubre', 'Prueba': 'prueba', 'Conecta': 'conecta', 'Comparte': 'comparte', 'Piensa': 'piensa'}

# ---------- piezas comunes ----------
LOGO = '<img src="/img/logo.svg" width="44" height="44" alt="">'
WM = '<span class="wm">Academ<span class="i" aria-hidden="true">ı</span><span class="sr">i</span><b>Amable</b></span>'
ICO_ATM = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">'
           '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2.2"/><circle cx="10" cy="17" r="2.2"/></svg>')
ICO_OIR = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">'
           '<path d="M4 10v4h4l5 4V6L8 10z"/><path d="M16 9a4 4 0 0 1 0 6M18.5 6.5a8 8 0 0 1 0 11"/></svg>')

NAV = [('/', 'Inicio'), ('/formacion/', 'Formación'), ('/academia/', 'La Academia'), ('/contacto/', 'Contacto'), ('/mi-aprendizaje/', 'Mi área')]

PREFS_INLINE = ("<script>try{var p=JSON.parse(localStorage.getItem('aa-prefs')||'{}'),m={facil:'is-facil',oir:'is-oir',grande:'is-grande',"
                "contraste:'is-contraste',pasos:'is-pasos',pictos:'is-pictos'};for(var k in m)if(p[k])document.documentElement.classList.add(m[k])}catch(e){}</script>")

WA_FLOTANTE = ('<aside class="wa-zona" aria-label="Contacto rápido"><a class="wa-float" href="https://wa.me/' + WA + '?text=Hola%2C%20quiero%20informaci%C3%B3n%20sobre%20AcademiAmable." target="_blank" rel="noopener">' + '<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path fill="#fff" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.8 2 6.8L3 29l6.7-1.9c1.9 1 4.1 1.6 6.3 1.6 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2 0-3.9-.5-5.6-1.5l-.4-.2-4 1.1 1.1-3.9-.3-.4c-1.1-1.7-1.7-3.6-1.7-5.7C5.1 9.9 10 5.2 16 5.2s10.9 4.7 10.9 10.6S22 26.4 16 26.4zm6-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.7s1.2 3.1 1.4 3.4c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>' + '<span class="wa-txt">Pregúntanos<span class="sr"> por WhatsApp</span></span></a></aside>')

PANEL = '''<div class="panel" id="panel" role="dialog" aria-modal="true" aria-labelledby="panel-t">
<div class="caja">
<button class="cerrar" type="button" aria-label="Cerrar">×</button>
<h2 id="panel-t">A tu manera</h2>
<p>Elige cómo quieres aprender. Se guarda en este móvil u ordenador.</p>
<label class="opc"><input type="checkbox" data-opc="facil"><img class="opc-ico" src="/img/ilus/ico-facil.svg" width="44" height="44" alt="" loading="lazy"><span><b>Lectura fácil</b><span>Frases cortas y palabras sencillas.</span></span></label>
<label class="opc"><input type="checkbox" data-opc="oir"><img class="opc-ico" src="/img/ilus/ico-oir.svg" width="44" height="44" alt="" loading="lazy"><span><b>Escuchar</b><span>Un botón en cada parte la lee en voz alta.</span></span></label>
<label class="opc"><input type="checkbox" data-opc="grande"><img class="opc-ico" src="/img/ilus/ico-grande.svg" width="44" height="44" alt="" loading="lazy"><span><b>Letra grande</b><span>Más tamaño y más espacio entre líneas.</span></span></label>
<label class="opc"><input type="checkbox" data-opc="contraste"><img class="opc-ico" src="/img/ilus/ico-contraste.svg" width="44" height="44" alt="" loading="lazy"><span><b>Alto contraste</b><span>Colores más fuertes para ver mejor.</span></span></label>
<label class="opc"><input type="checkbox" data-opc="pasos"><img class="opc-ico" src="/img/ilus/ico-pasos.svg" width="44" height="44" alt="" loading="lazy"><span><b>Paso a paso</b><span>En las lecciones, una parte cada vez, sin desplazarte.</span></span></label>
<p style="margin-top:18px;font-size:.92rem;color:var(--m)">Las palabras subrayadas con puntos se explican al tocarlas. Sin límites de tiempo: vas a tu ritmo.</p>
</div></div>'''


def cabecera(activo):
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="{u}"{cur if u == activo else ""}>{t}</a>' for u, t in NAV)
    return (f'<a class="salto" href="#contenido">Saltar al contenido</a>'
            f'<header class="cab"><div class="c"><a class="marca" href="/">{LOGO}{WM}</a>'
            f'<nav class="nav" aria-label="Principal">{nav}</nav>'
            f'<button class="btn peq atm" type="button" data-abre-panel aria-haspopup="dialog">{ICO_ATM}A tu manera</button>'
            f'</div></header>')


PIE = f'''<footer class="pie-web"><div class="c">
<div class="rej">
<div><a class="marca" href="/" style="color:#fff">{LOGO}{WM.replace('<b>', '<b style="color:#7FD3D4">')}</a><p style="margin-top:12px">Aprender, a tu manera. Una iniciativa de la entidad social Euexia Rural, con <a href="https://esamable.es">IA-Mable</a>.</p></div>
<div><h2>Aprende</h2><ul><li><a href="/formacion/pildoras/">Píldoras</a></li><li><a href="/formacion/laboratorios/">Laboratorios</a></li><li><a href="/formacion/cursos-y-talleres/">Cursos y talleres</a></li><li><a href="/formacion/a-medida/">Formación a medida</a></li><li><a href="/cursos/iniciacion-ia/">Curso gratis de IA</a></li><li><a href="/mi-aprendizaje/">Mi área de formación</a></li></ul></div>
<div><h2>La Academia</h2><ul><li><a href="/academia/">Quiénes somos</a></li><li><a href="/metodo/">Cómo aprendes aquí</a></li><li><a href="/certificado/">Comprobar un certificado</a></li><li><a href="/contacto/">Contacto</a></li><li><a href="https://wa.me/{WA}">WhatsApp {WA_TXT}</a></li><li><a href="https://euexiarural.com">Euexia Rural</a></li></ul></div>
</div>
<p class="leg">{'Imágenes creadas con IA. ' if HAY_FOTOS else ''}© {datetime.date.today().year} {ENTIDAD['nombre']} · CIF {ENTIDAD['cif']} · <a href="/aviso-legal/">Aviso legal</a> · <a href="/privacidad/">Privacidad</a> · <a href="/cookies/">Cookies</a></p>
</div></footer>'''


def glos(t):
    return re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]',
                  lambda m: f'<button type="button" class="g" data-def="{e(m.group(2))}">{m.group(1)}</button>', t)


def B(normal, facil, tag='div', clase=''):
    """Bloque con versión normal y Fácil, y botón de escuchar."""
    return (f'<{tag} class="b {clase}" data-leer><button type="button" class="oir" aria-pressed="false">{ICO_OIR}Escuchar</button>'
            f'<div class="n">{glos(normal)}</div><div class="f">{facil}</div></{tag}>')


def pagina(ruta, titulo, desc, cuerpo, activo='', schema=None, noindex=False, prioridad='0.6', precarga=None):
    canon = DOM + '/' + (ruta + '/' if ruta else '')
    sch = ''
    for s in (schema or []):
        sch += '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + '</script>'
    robots = '<meta name="robots" content="noindex">' if noindex else ''
    doc = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{robots}
<meta name="theme-color" content="#FFD90F">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="AcademiAmable">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOM}/img/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/nunito-latin.woff2" as="font" type="font/woff2" crossorigin>
{f'<link rel="preload" href="{precarga}" as="image" fetchpriority="high">' if precarga else ''}
<link rel="stylesheet" href="/estilos.css?v={V_CSS}">
{PREFS_INLINE}
{sch}
</head>
<body>
{cabecera(activo)}
<main id="contenido">
{cuerpo}
</main>
{PIE}
{WA_FLOTANTE}
{PANEL}
<script src="/app.js?v={V_JS}" defer></script>
{scripts_lab(cuerpo)}
</body>
</html>
'''
    doc = re.sub(r'\n\s*\n', '\n', doc)
    escribir(os.path.join(ruta, 'index.html') if ruta else 'index.html', doc)
    if not noindex:
        PAGINAS.append((ruta, prioridad))
        LLMS.append((titulo, canon, desc))


def scripts_lab(cuerpo):
    """labs.js solo en las páginas con laboratorios; las reglas del evaluador, solo si hacen falta."""
    if 'class="lab-app' not in cuerpo:
        return ''
    reglas = ''
    if 'data-lab="evaluador-prompts"' in cuerpo or 'data-lab="constructor-prompts"' in cuerpo:
        reglas = '<script type="application/json" id="aa-reglas">' + jsonh(REGLAS) + '</script>'
    return f'{reglas}<script src="/labs.js?v={V_LAB}" defer></script>'


def jsonh(o):
    """JSON seguro dentro de <script>."""
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


# ---------- Laboratorios (Método AcademiAmable: aprender tocando) ----------
LAB_TIPO = {'clasifica': 'Clasifica', 'verdad-o-mito': 'Verdad o mito', 'siguiente-palabra': 'La siguiente palabra',
            'ensena-a-la-maquina': 'Enseña a la máquina', 'evaluador-prompts': 'Evaluador de prompts',
            'constructor-prompts': 'Constructor de prompts', 'elige-la-mejor': 'Elige la mejor', 'detective': 'Detective de la IA',
            'repaso': 'Repaso relámpago', 'explicaselo': 'Explícaselo a…'}
ICO_LAB = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M9.5 3.5h5M10 3.5v6L4.8 18.3A1.5 1.5 0 0 0 6.1 20.5h11.8a1.5 1.5 0 0 0 1.3-2.2L14 9.5v-6"/><path d="M7.5 14.5h9"/></svg>')
ICO_RAYO = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 3L5 14h6l-1 7 8-11h-6z"/></svg>')
ICO_HABLA = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5.5h16v11H10l-5 4v-4H4z"/><path d="M8 10h8M8 13h5"/></svg>')
SIN_JS = '<p class="lab-sin">Este laboratorio es interactivo: necesita que el navegador tenga JavaScript activado. Si no se carga, haz la tarea en papel con la explicación de arriba.</p>'


def lab(cfg, lec=None, nivel=3, mod=4):
    """Contenedor de un laboratorio: cabecera, instrucciones (normal y Fácil, con Escuchar) y su configuración en JSON."""
    cid, tipo = cfg['id'], cfg['tipo']
    datos = {k: v for k, v in cfg.items() if k not in ('intro', 'intro_f', 'titulo')}
    datos['nivel'] = nivel
    clase = {'repaso': ' rapido', 'explicaselo': ' comparte'}.get(tipo, '')
    ico = {'repaso': ICO_RAYO, 'explicaselo': ICO_HABLA}.get(tipo, ICO_LAB)
    etq = {'repaso': 'Para empezar', 'explicaselo': 'Explícalo con tus palabras'}.get(tipo, 'Laboratorio')
    intro = B(cfg['intro'], cfg.get('intro_f', cfg['intro'])) if cfg.get('intro') else ''
    dlec = f' data-lec="{lec}"' if lec else ''
    return (f'<section class="lab m{mod}{clase}" id="lab-{cid}" aria-labelledby="lab-{cid}-t">'
            f'<div class="lab-cab"><span class="lab-etq">{ico}{etq}</span><h{nivel} id="lab-{cid}-t">{e(cfg["titulo"])}</h{nivel}></div>'
            f'<div class="lab-cuerpo">{intro}<div class="lab-app" id="app-{cid}" data-lab="{tipo}"{dlec}>{SIN_JS}</div>'
            f'<script type="application/json" id="app-{cid}-cfg">{jsonh(datos)}</script></div></section>')


def labs_de(Lc):
    """Laboratorios de una lección que cuentan para el dominio (todos menos el repaso)."""
    return [bl[1] for _, bloques in Lc['pasos'] for bl in bloques if bl[0] == 'lab' and bl[1]['tipo'] != 'repaso']


def repaso_de(Lc):
    """Repaso relámpago automático al empezar: preguntas de las lecciones publicadas anteriores."""
    previas = [l for l in TODAS[:[x[0] for x in TODAS].index(Lc['id'])] if l[2]]
    pool = []
    for lid, tit, _, _ in previas:
        for q in REPASO.get(lid, []):
            pool.append(dict(q, lec=lid, lect=tit))
    cfg = {'tipo': 'repaso', 'id': f'{Lc["id"]}-repaso', 'titulo': 'Repaso relámpago', 'pool': pool}
    if pool:
        cfg['intro'] = '<p>Tres preguntas rápidas de lo que ya viste. Intentar recordar, aunque cueste, es lo que hace que no se olvide. Lo que falles volverá antes.</p>'
        cfg['intro_f'] = '<p>Tres preguntas de las lecciones de antes. Así no se te olvida.</p>'
    else:
        cfg['calentamiento'] = CALENTAMIENTO
    return lab(cfg, Lc['id'], mod=Lc['modulo'])


CONF_OPS = [('seguro', 'Lo sé'), ('creo', 'Creo que sí'), ('ni', 'Ni idea')]


ORG = {'@context': 'https://schema.org', '@type': 'EducationalOrganization', 'name': 'AcademiAmable', 'url': DOM + '/',
       'logo': DOM + '/img/icono-512.png', 'slogan': 'Aprender, a tu manera.',
       'parentOrganization': {'@type': 'NGO', 'name': ENTIDAD['nombre'], 'taxID': ENTIDAD['cif'], 'url': 'https://euexiarural.com'},
       'address': {'@type': 'PostalAddress', 'streetAddress': 'Calle Calzada, 24', 'postalCode': '06380',
                   'addressLocality': 'Jerez de los Caballeros', 'addressRegion': 'Badajoz', 'addressCountry': 'ES'},
       'contactPoint': {'@type': 'ContactPoint', 'telephone': '+' + WA, 'contactType': 'customer support', 'availableLanguage': 'es'}}

C = CURSO
# Una lección está publicada si existe su archivo contenido/leccion_M_L.py.
for _m in C['modulos']:
    _m['lecciones'] = [(l[0], l[1], l[0] in LECCIONES) for l in _m['lecciones']]
CURL = f'/cursos/{C["slug"]}/'


# ---------- Catálogo de la Academia (lo primero que se ve en la portada y en /cursos/) ----------
# Para añadir un curso nuevo, añade una entrada a esta lista. tono: m1..m6 (colores de la marca).
def _modulos_abiertos(curso):
    return sum(1 for m in curso['modulos'] if all(pub for _, _, pub in m['lecciones']))


def wa_link(msg):
    return f'https://wa.me/{WA}?text=' + msg.replace(' ', '%20')



N_LECC = len(LECCIONES)
N_LABS = sum(1 for Lc in LECCIONES.values() for _, bl in Lc['pasos'] for b in bl if b[0] == 'lab') + N_LECC  # + el repaso de cada lección
MET_FILAS = ''.join(f'<div class="met-fila" role="row"><span role="cell" class="met-no">{e(a)}</span><span role="cell" class="met-si">{e(b)}</span></div>' for a, b in [('Ves vídeos y lees.', 'Primero tocas y pruebas en un laboratorio; luego la explicación encaja.'), ('Un examen al final.', 'Un repaso relámpago al empezar cada lección: lo que fallas vuelve antes.'), ('Te ponen una nota.', 'Te decimos por qué has fallado, al momento, en normal y en Fácil.'), ('Avanzas lo sepas o no.', 'Un medidor de dominio te dice qué tienes firme y qué repasar, sin bloquearte.'), ('Textos pensados para quien ya sabe.', 'Lectura Fácil validada, audio, letra grande y paso a paso en cada página.'), ('Repites lo que dice el curso.', 'Se lo explicas a alguien de tu vida y se lo mandas por WhatsApp.'), ('Registro, datos y prisas.', 'Lo gratis, sin registro; sin cuentas atrás y con tu progreso guardado en tu móvil.')])




TODAS = [(l[0], l[1], l[2], m) for m in C['modulos'] for l in m['lecciones']]
N_LEC = len(TODAS)
IDS_PUB = [l[0] for l in TODAS if l[2]]


def url_lec(lid):
    return f'{CURL}{lid}/'


# ---------- Portada ----------
def portada():
    manera = [('facil', 'Lectura fácil', 'Cada texto tiene su versión Fácil, escrita con frases cortas y validada por personas.'),
              ('oir', 'Escuchar', 'Cada parte se lee en voz alta con un toque.'),
              ('grande', 'Letra grande y alto contraste', 'Más tamaño, más espacio y colores más fuertes.'),
              ('pasos', 'Paso a paso', 'La lección, de pantalla en pantalla, sin perderte.'),
              ('glosario', 'Glosario al tocar', 'Las palabras difíciles se explican al tocarlas.'),
              ('ritmo', 'A tu ritmo', 'Sin fechas ni límites de tiempo. Tu progreso se guarda solo.')]
    manera_html = ''.join(f'<li class="ico-tar">{ilu("ico-" + k, 96, 96, "ico")}<h3>{t}</h3><p>{d}</p></li>' for k, t, d in manera)
    ciclo = [('Situación', 'Un caso real en un vídeo de 1 minuto.'), ('Descubre', 'La idea clave en una infografía.'),
             ('Prueba', 'Una tarea guiada con una IA de verdad.'), ('Conecta', 'Cómo se usa en el trabajo, en casa y en el pueblo.'),
             ('Comparte', 'Enséñaselo a alguien de tu entorno.'), ('Piensa', 'Tres preguntas y una reflexión.')]
    ciclo_html = ''.join(f'<li>{ilu("ico-" + PASO_ICO[n], 96, 96, "ico")}<b>{n}</b>{d}</li>' for n, d in ciclo)
    publico = [('publico-pymes', 'Pymes y autónomos', 'Para ahorrar tiempo con la IA en el día a día del negocio.'),
               ('publico-mayores', 'Personas mayores y vecinos', 'Para usar el móvil y la IA sin miedo, también en trámites.'),
               ('publico-comprension', 'Personas con dificultades de comprensión', 'Todo en lectura fácil, con audio y paso a paso.'),
               ('publico-entidades', 'Entidades sociales y docentes', 'Formación para equipos y materiales accesibles. <a href="/formacion/a-medida/">Ver formación a medida</a>.')]
    ilu_pub = {'publico-pymes': 'publico-negocio'}
    publico_html = ''.join(f'<div class="tar fig"><div class="marco">{foto_o_ilu(f, ilu(ilu_pub.get(f, f), 240, 180, "fig-img"), "fig-img")}</div><div class="fig-txt"><h3>{t}</h3><p>{d}</p></div></div>' for f, t, d in publico)
    hero_img = foto_o_ilu('portada', ilu('portada', 600, 560, 'hero-img', lazy=False), 'hero-img', hero=True)
    nota_ia = '<p class="nota-ia">Imágenes creadas con IA.</p>' if HAY_FOTOS else ''
    hero_cls = 'hero con-foto compacto' if ruta_foto('portada')[0] else 'hero compacto'
    cuerpo = f'''
<section class="{hero_cls}"><div class="c">
<div class="hero-txt">
<span class="etq">Academia online · Euexia Rural</span>
<h1>Aprende, a tu manera</h1>
{B('<p class="ent">Formación práctica sobre inteligencia artificial, tecnología centrada en la persona y autismo. Píldoras, laboratorios, cursos y talleres que se pueden leer, ver u oír, con versión Fácil y a tu ritmo.</p>',
   '<p class="ent">Aquí aprendes cosas útiles. Puedes leer, ver vídeos o escuchar. Todo está también en lectura fácil.</p>')}
<div class="acc"><a class="btn" href="#formas">Ver cómo aprender</a><button class="btn lin" type="button" data-abre-panel aria-haspopup="dialog">{ICO_ATM}Aprender a tu manera</button></div>
</div>
<div class="hero-arte">{hero_img}</div>
</div></section>

<section class="sec cat-sec" id="formas" aria-labelledby="formas-t"><div class="c">
<span class="etq">Cuatro formas de aprender</span>
<h2 id="formas-t">Elige cómo quieres aprender</h2>
{B('<p>Toca una para ver qué hay dentro, ordenado por temas.</p>', '<p>Elige una. Dentro están los temas.</p>')}
{tarjetas_modalidad()}
<h2 class="sub-h">Nuestros temas</h2>
{chips_areas()}
</div></section>

<section class="sec" aria-labelledby="empieza-t"><div class="c">
<span class="etq">Ya disponible</span>
<h2 id="empieza-t">Empieza hoy, gratis</h2>
{rejilla_form([f for f in FORMACIONES if f['estado'] == 'disponible'])}
<h2 class="sub-h">En camino</h2>
{B('<p>Estas formaciones están en preparación. Pulsa «Avísame» en las que te interesen: así sabemos qué hacer primero.</p>', '<p>Pronto habrá más. Pide que te avisemos.</p>')}
{rejilla_form([f for f in FORMACIONES if f['estado'] != 'disponible'][:6])}
<p><a class="btn lin" href="/formacion/">Ver toda la formación</a></p>
</div></section>

<section class="sec banda menta"><div class="c">
<span class="etq">A tu manera</span>
<h2>Tú decides cómo aprender</h2>
{B('<p>Con el botón «A tu manera», arriba a la derecha, adaptas cualquier página a ti. Se queda guardado en tu móvil.</p>',
   '<p>Pulsa el botón amarillo «A tu manera». Allí eliges cómo quieres aprender.</p>')}
<ul class="ico-rej">{manera_html}</ul>
</div></section>

<section class="sec metodo-sec" aria-labelledby="metodo-t"><div class="c">
<div class="met-cab">
<span class="etq">Lo que nos hace distintos</span>
<h2 id="metodo-t">El Método AcademiAmable: aquí se aprende <em>tocando</em></h2>
{B('<p>No es un curso de vídeos con un examen al final. Juntamos siete ideas que la investigación sobre el aprendizaje lleva más de un siglo comprobando, y las hacemos accesibles para cualquier persona: también para quien lee con dificultad.</p>',
   '<p>Aquí no solo ves vídeos. Aprendes probando y jugando. Está pensado para que lo entienda todo el mundo.</p>')}
</div>
<ul class="met-sellos" role="list">
<li><b class="met-num">{N_LABS}</b><span>laboratorios para tocar y probar en las {N_LECC} lecciones del curso gratis</span></li>
<li><b class="met-num">2</b><span>versiones de cada texto: normal y Fácil, validada por personas con discapacidad</span></li>
<li><b class="met-num">7</b><span>principios con base científica, de Montessori (1907) a Roediger y Karpicke (2006)</span></li>
</ul>
<div class="met-tabla" role="table" aria-label="Diferencias entre un curso online habitual y AcademiAmable">
<div class="met-fila met-tit" role="row"><span role="columnheader">En un curso online habitual…</span><span role="columnheader">En AcademiAmable…</span></div>
{MET_FILAS}
</div>
<div class="acc"><a class="btn amarillo" href="/metodo/">Conoce el método, idea a idea</a><a class="btn lin claro" href="{CURL}que-es-y-que-no-es/">Pruébalo en la primera lección</a></div>
</div></section>

<section class="sec"><div class="c">
<h2 class="sub-h">Así es cada lección</h2>
<ol class="ciclo">{ciclo_html}</ol>
<aside class="promo-lab" aria-labelledby="promo-lab-t">
<div class="promo-lab-txt"><span class="etq">Herramienta gratis</span><h3 id="promo-lab-t">¿Le pides bien las cosas a la IA?</h3>
{B('<p>Escribe lo que le pedirías a ChatGPT, Gemini o Claude y el evaluador de prompts te dice, al momento, qué le falta y cómo mejorarlo. Gratis, en español y sin registrarte.</p>',
   '<p>Escribe lo que le pides a la IA. Te decimos cómo pedirlo mejor. Es gratis.</p>')}
<a class="btn" href="/laboratorio/">Probar el evaluador de prompts</a></div>
<div class="promo-lab-arte" aria-hidden="true"><div class="pl-anillo"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="52" fill="none" stroke="#E3E3DE" stroke-width="12"/><circle cx="60" cy="60" r="52" fill="none" stroke="#0B7A7C" stroke-width="12" stroke-linecap="round" stroke-dasharray="326.7" stroke-dashoffset="42.5" transform="rotate(-90 60 60)"/></svg><b>87</b></div>
<ul class="pl-ings"><li class="on">Quién eres</li><li class="on">Qué quieres</li><li class="on">Para qué</li><li class="on">Formato</li><li class="on">Tono</li><li>Límites</li></ul></div>
</aside>
</div></section>

<section class="sec banda amarilla"><div class="c">
<span class="etq">Para quién</span>
<h2>Para cualquiera que quiera entender la tecnología</h2>
<div class="rej cuatro">{publico_html}</div>
{nota_ia}
</div></section>

<section class="sec"><div class="c">
<p class="aviso hermana">AcademiAmable es la hermana de <a href="https://esamable.es">IA-Mable</a>, las apps sencillas y accesibles para negocios de la Asociación Euexia Rural. IA-Mable hace las apps; AcademiAmable te enseña a usarlas.</p>
</div></section>
'''
    pagina('', 'AcademiAmable · Aprende, a tu manera: IA, tecnología y autismo',
           'Academia online de Euexia Rural: píldoras, laboratorios, cursos y talleres sobre inteligencia artificial, tecnología centrada en la persona y autismo. Con versión Fácil y a tu ritmo.',
           cuerpo, schema=[ORG, {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'AcademiAmable', 'url': DOM + '/', 'inLanguage': 'es'}],
           prioridad='1.0')


# ---------- Catálogo ----------

# ---------- Ficha del curso ----------
def ficha():
    mods = ''
    for m in C['modulos']:
        mids = ','.join(l[0] for l in m['lecciones'])
        mods += (f'<li class="mt m{m["n"]}"><article>{marco_modulo(m["n"], "mt-marco")}<div class="mt-cuerpo">'
                 f'<p class="mt-n">Módulo {m["n"]} · {len(m["lecciones"])} lecciones</p>'
                 f'<h3><a href="{CURL}modulo-{m["n"]}/">{e(m["titulo"])}</a></h3><p class="preg">{e(m["pregunta"])}</p>'
                 f'<div class="barra peq" data-barra="{mids}" data-txt="txt-m{m["n"]}" role="presentation"><i></i></div><p class="mt-prog" id="txt-m{m["n"]}"></p>'
                 f'<span class="btn peq mt-btn" aria-hidden="true">Entrar al módulo</span></div></article></li>')
    objs = ''.join(f'<li>{e(o)}</li>' for o in C['objetivos'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in C['faq'])
    primera = next(l for l in TODAS if l[2])
    ids = ','.join(l[0] for l in TODAS)
    cuerpo = f'''
<div class="curso-cab"><div class="c">
<div class="curso-cab-txt">
<p class="migas"><a href="/">Inicio</a> › <a href="/formacion/cursos-y-talleres/">Cursos y talleres</a> › {e(C['titulo'])}</p>
<p class="pills"><span class="pill gratis">Gratis</span> <span class="pill">{C['horas']} horas</span> <span class="pill">6 módulos</span> <span class="pill">Con certificado</span></p>
<h1>{e(C['titulo'])}: curso gratis de inteligencia artificial desde cero</h1>
{B('<p class="ent">' + e(C['descripcion']) + '</p>', '<p>' + e(C['facil']) + '</p>')}
<div class="acc"><a class="btn" href="{url_lec(primera[0])}" data-apuntar="{C["slug"]}" data-tipo="inscrito">Empezar por la lección 1.1</a><a class="btn lin" href="{CURL}mapa/">Ver el mapa del curso</a></div>
</div>
<div class="prog-tar"><div class="emb-rej" aria-hidden="true">{''.join(ilu(MOD_ICO[n], 160, 160) for n in range(1, 7))}</div><p id="txt-prog" class="prog-txt">Tu progreso</p><div class="barra" data-barra="{ids}" data-txt="txt-prog" role="presentation"><i></i></div></div>
</div></div>
<div class="c">
<h2>Qué vas a aprender</h2><ul class="lista-ok">{objs}</ul>
<h2>Los 6 módulos</h2>
{B('<p>Elige un módulo para ver sus lecciones, su vídeo y su tarea. Puedes hacerlos en orden o empezar por el que más te interese; tu progreso se guarda solo.</p>', '<p>Elige un módulo. Dentro están las lecciones.</p>')}
<ol class="mt-rej">{mods}</ol>
<h2>Preguntas frecuentes</h2><div class="faq">{faq}</div>
</div>'''
    curso_sch = {'@context': 'https://schema.org', '@type': 'Course', 'name': f'{C["titulo"]}: {C["subtitulo"]}',
                 'description': C['descripcion'], 'inLanguage': 'es', 'url': DOM + CURL, 'isAccessibleForFree': True,
                 'educationalLevel': 'Beginner', 'teaches': C['objetivos'],
                 'provider': {'@type': 'EducationalOrganization', 'name': 'AcademiAmable', 'url': DOM + '/'},
                 'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'EUR', 'category': 'Free'},
                 'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'online', 'courseWorkload': f'PT{C["horas"]}H'},
                 'accessibilityFeature': ['simplifiedLanguage', 'readingOrder', 'highContrastDisplay', 'largePrint', 'ttsMarkup']}
    faq_sch = {'@context': 'https://schema.org', '@type': 'FAQPage',
               'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in C['faq']]}
    pagina(CURL.strip('/'), 'Curso de IA gratis desde cero, en versión Fácil | AcademiAmable',
           'Curso gratis de inteligencia artificial para empezar desde cero: qué es, tipos, ChatGPT y otras, cómo pedirle bien y usarla con cabeza. Versión Fácil y certificado.',
           cuerpo, activo='/formacion/', schema=[curso_sch, faq_sch], prioridad='0.9')


def modulo(m):
    lis = ''
    for i, (lid, tit, pub) in enumerate(m['lecciones'], 1):
        Lc = LECCIONES.get(lid)
        mins = f'{Lc["minutos"]} min' if Lc else 'Próximamente'
        num = Lc['num'] if Lc else f'{m["n"]}.{i}'
        enl = f'<a href="{url_lec(lid)}">{e(tit)}</a>' if pub else e(tit)
        lis += (f'<li class="lt"><span class="est" data-lec="{lid}" role="img" aria-label="Sin terminar"></span>'
                f'<span class="lt-n">{num}</span><span class="lt-t">{enl}</span><span class="lt-m">{mins}</span></li>')
    mids = ','.join(l[0] for l in m['lecciones'])
    prev = next((x for x in C['modulos'] if x['n'] == m['n'] - 1), None)
    sig = next((x for x in C['modulos'] if x['n'] == m['n'] + 1), None)
    nav = '<nav class="mod-nav" aria-label="Otros módulos">'
    nav += f'<a class="btn lin peq" href="{CURL}modulo-{prev["n"]}/">← Módulo {prev["n"]}</a>' if prev else '<span></span>'
    nav += f'<a class="btn lin peq" href="{CURL}">Todos los módulos</a>'
    nav += f'<a class="btn lin peq" href="{CURL}modulo-{sig["n"]}/">Módulo {sig["n"]} →</a>' if sig else '<a class="btn lin peq" href="/certificado/">Tu certificado</a>'
    nav += '</nav>'
    primera = next((l for l in m['lecciones'] if l[2]), None)
    cuerpo = f"""
<div class="lec-cab m{m['n']}"><div class="c lec-cab-rej">
<div class="lec-cab-txt">
<p class="migas"><a href="/formacion/cursos-y-talleres/">Cursos y talleres</a> › <a href="{CURL}">{e(C['titulo'])}</a> › Módulo {m['n']}</p>
<h1>Módulo {m['n']}: {e(m['titulo'])}</h1>
<p class="lec-meta">{e(m['pregunta'])}</p>
<div class="barra" data-barra="{mids}" data-txt="txt-mod" role="presentation"><i></i></div><p id="txt-mod" class="mt-prog"></p>
{f'<div class="acc"><a class="btn" href="{url_lec(primera[0])}">Empezar el módulo</a></div>' if primera else ''}
</div>
{marco_modulo(m['n'], 'lec-marco', hero=True)}
</div></div>
<div class="c estrecho">
{video_de(f'modulo-{m["n"]}', 'Presentación del módulo ' + str(m['n']))}
<h2>Lecciones</h2>
<ol class="lt-lista">{lis}</ol>
<p class="tarea-mod"><b>Tarea práctica del módulo:</b> {e(m['tarea'])}.</p>
{nav}
</div>"""
    pagina(f'{CURL.strip("/")}/modulo-{m["n"]}', f'Módulo {m["n"]}: {m["titulo"]} · {C["titulo"]} | AcademiAmable',
           f'Módulo {m["n"]} del curso gratis {C["titulo"]}: {m["pregunta"]} Lecciones, tarea práctica y progreso.'[:158],
           cuerpo, activo='/formacion/', prioridad='0.6', precarga=ruta_foto(f'modulo-{m["n"]}')[1])


# ---------- Lección ----------
def leccion(Lc):
    m = next(x for x in C['modulos'] if x['n'] == Lc['modulo'])
    pasos_html = ''
    for i, (nombre, bloques) in enumerate(Lc['pasos'], 1):
        contenido = repaso_de(Lc) if i == 1 else ''
        for bl in bloques:
            tipo = bl[0]
            if tipo == 'lab':
                contenido += lab(bl[1], Lc['id'], mod=Lc['modulo'])
            elif tipo == 'quiz':
                fs = ''
                for qi, q in enumerate(bl[1]):
                    preg, opciones, expl = q[0], q[1], q[2]
                    expl_f = q[3] if len(q) > 3 else expl
                    ops = ''
                    for oi, (txt, ok, extra) in enumerate(opciones):
                        ops += (f'<label{" data-x" if extra else ""}><input type="radio" name="q{qi}" value="{oi}"{" data-ok" if ok else ""}>'
                                f'<span>{e(txt)}</span></label>')
                    conf = ('<fieldset class="conf"><legend>¿Cómo de seguro estás? (si quieres)</legend>'
                            + ''.join(f'<label class="conf-op"><input type="radio" name="q{qi}c" value="{v}"><span>{t}</span></label>' for v, t in CONF_OPS)
                            + '</fieldset>')
                    fs += (f'<fieldset class="q" data-q="{qi}"><legend>{qi + 1}. {e(preg)}</legend>{ops}{conf}'
                           f'<div class="expl" hidden><p class="n-only">{e(expl)}</p><p class="f-only">{e(expl_f)}</p></div></fieldset>')
                contenido += (f'<form class="quiz" data-id="{Lc["id"]}"><p class="f-only" style="color:var(--m)">En lectura fácil verás solo 2 respuestas en cada pregunta.</p>{fs}'
                              f'<button class="btn" type="submit">Comprobar respuestas</button><p class="res" role="status" aria-live="polite"></p></form>')
            else:
                cls = {'info': 'info', 'tarea': 'tarea', 'dos': 'info', 'texto': ''}[tipo]
                contenido += B(bl[1], bl[2], clase=cls)
        ico = ilu('ico-' + PASO_ICO[nombre], 96, 96) if nombre in PASO_ICO else ''
        pasos_html += (f'<li class="paso" id="paso-{i}"><h2><span class="num" aria-hidden="true">{ico}<i>{i}</i></span>{e(nombre)}</h2>{contenido}</li>')
    conecta = ' y '.join(
        (f'<a href="{url_lec(lid)}">{e(t)}</a>' if lid in IDS_PUB else f'«{e(t)}» (próximamente)') for lid, t in Lc['conecta'])
    idx = [l[0] for l in TODAS].index(Lc['id'])
    sig = TODAS[idx + 1] if idx + 1 < len(TODAS) else None
    volver = f'<a class="btn lin" href="{CURL}modulo-{m["n"]}/">Volver al módulo {m["n"]}</a>'
    sig_html = volver + (f'<a class="btn" href="{url_lec(sig[0])}">Siguiente lección</a>' if sig and sig[2]
                else (f'<p>La siguiente lección, «{e(sig[1])}», se publica muy pronto.</p>' if sig else '<a class="btn" href="/certificado/">Consigue tu certificado</a>'))
    navp = ('<div class="nav-pasos"><button class="btn lin peq" type="button" data-paso="-1">Anterior</button>'
            '<span data-paso-txt aria-live="polite" style="align-self:center"></span>'
            '<button class="btn peq" type="button" data-paso="1">Siguiente</button></div>')
    labs_l = labs_de(Lc)
    res_labs = ''.join(f'<li data-res-lab="{c["id"]}"><span class="est" role="img" aria-label="Sin hacer"></span><a href="#lab-{c["id"]}">{e(c["titulo"])}</a> <span class="res-nota"></span></li>' for c in labs_l)
    resumen_html = f'''<section class="resumen" data-resumen="{Lc['id']}" data-labs="{','.join(c['id'] for c in labs_l)}" aria-labelledby="res-t">
<h2 id="res-t">Tu resumen de la lección</h2>
<div class="res-dom"><p class="res-pc"><span>Dominio</span> <b data-dom-pc>0 %</b></p><div class="barra" role="presentation"><i></i></div>
<p class="res-ayuda n-only">Sale de tus laboratorios y de las preguntas de «Piensa». No bloquea nada: es tu brújula.</p><p class="res-ayuda f-only">Sale de lo que has hecho en la lección.</p></div>
<h3>Laboratorios</h3><ul class="res-labs">{res_labs}<li data-res-lab="quiz"><span class="est" role="img" aria-label="Sin hacer"></span><a href="#paso-{len(Lc['pasos'])}">Preguntas de «Piensa»</a> <span class="res-nota"></span></li></ul>
<h3>¿Lo sabías o dudabas?</h3>
<div class="metacog" data-metacog>
<div class="mc mc-a"><h4>Acertaste y estabas seguro</h4><ul></ul></div>
<div class="mc mc-b"><h4>Acertaste dudando</h4><ul></ul></div>
<div class="mc mc-c"><h4>Repasa esto</h4><ul></ul></div>
</div>
<p class="mc-vacio" data-mc-vacio>Cuando contestes, marca «Lo sé», «Creo que sí» o «Ni idea». Aquí verás qué tienes firme y qué conviene repasar.</p>
</section>'''
    borrador = '' if Lc['validada'] else '<p class="aviso" style="margin-top:14px"><b>Lección en prueba.</b> La versión Fácil está pendiente de validar con personas.</p>'
    cuerpo = f'''
<div class="lec-cab m{m['n']}"><div class="c lec-cab-rej">
<div class="lec-cab-txt">
<p class="migas"><a href="{CURL}">{e(C['titulo'])}</a> › <a href="{CURL}modulo-{m['n']}/">Módulo {m['n']} · {e(m['titulo'])}</a></p>
<h1>{Lc['num']} · {e(Lc['titulo'])}</h1>
<p class="lec-meta">{Lc['minutos']} minutos · 6 pasos · <button class="g" type="button" data-def="Pulsa el botón amarillo «A tu manera» para leer en fácil, escuchar o ver la lección paso a paso.">¿Cómo la quieres?</button></p>
<ol class="mini-ciclo" aria-hidden="true">{''.join(f'<li>{ilu("ico-" + PASO_ICO[n], 96, 96)}</li>' for n, _ in Lc['pasos'] if n in PASO_ICO)}</ol>
{borrador}
</div>
{marco_modulo(m['n'], 'lec-marco', hero=True)}
</div></div>
<div class="c estrecho">
{navp}
<ol class="pasos">{pasos_html}</ol>
{navp}
<div class="fin-lec">
{resumen_html}
<p class="conecta"><b>Esto conecta con…</b> {conecta}.</p>
<button class="btn" type="button" data-terminar="{Lc['id']}">He terminado esta lección</button>
<p id="msg-fin" role="status" aria-live="polite" style="margin:10px 0 0;font-weight:700"></p>
</div>
<div class="tras-fin">{sig_html}</div>
</div>'''
    sch = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': f'{Lc["num"]} · {Lc["titulo"]}',
           'description': Lc['descripcion'], 'inLanguage': 'es', 'isAccessibleForFree': True, 'learningResourceType': 'Lesson',
           'timeRequired': f'PT{Lc["minutos"]}M', 'isPartOf': {'@type': 'Course', 'name': C['titulo'], 'url': DOM + CURL}}
    pagina(url_lec(Lc['id']).strip('/'), f'{Lc["titulo"]}: explicado fácil | Curso de IA gratis', Lc['descripcion'],
           cuerpo, activo='/formacion/', schema=[sch], prioridad='0.7', precarga=ruta_foto(f'modulo-{m["n"]}')[1])


# ---------- Laboratorio de prompts (página pública) ----------
def laboratorio():
    from reglas_prompts import GALERIA, CONSTRUCTOR
    ev = {'tipo': 'evaluador-prompts', 'id': 'laboratorio-evaluador', 'titulo': 'Evaluador de prompts', 'galeria': GALERIA,
          'inicial': 'Escribe un mensaje para mis clientes.',
          'intro': '<p>Escribe lo que le pedirías a una IA. Mientras escribes, se encienden los seis ingredientes de un buen <i>prompt</i> y la nota sube. Si falta algo, te proponemos una frase para añadirla con un toque.</p>',
          'intro_f': '<p>Escribe lo que le pides a la IA. Hay 6 piezas. Se encienden cuando las pones.</p>'}
    co = {'tipo': 'constructor-prompts', 'id': 'laboratorio-constructor', 'titulo': 'Constructor de prompts', 'pasos': CONSTRUCTOR,
          'intro': '<p>¿Te cuesta empezar? Elige una opción en cada paso y el prompt se monta solo. Cuando lo tengas, cópialo o llévalo al evaluador para afinarlo.</p>',
          'intro_f': '<p>Elige una opción en cada paso. El mensaje se escribe solo.</p>'}
    filas = ''.join(f'<li><b>{e(g["n"])}</b> <span class="pill">{g["w"]} puntos</span><br>{e(g["d"])}</li>' for g in REGLAS['ing'])
    cuerpo = f'''
<div class="pag-cab lab-pag"><div class="c"><p class="migas"><a href="/">Inicio</a> › Laboratorio de prompts</p>
<h1>Laboratorio de prompts</h1>
{B('<p class="ent">Un <i>prompt</i> es lo que le escribes a una IA. Aquí aprendes a escribirlo bien, tocando: el evaluador te dice al momento qué le falta, en español y con casos de pueblo. Es gratis, sin registro, y lo que escribes no sale de tu móvil.</p>',
   '<p class="ent">Un prompt es lo que le escribes a la IA. Aquí aprendes a escribirlo bien. Es gratis.</p>')}
</div></div>
<div class="c lab-pag-c">
<div id="evaluador">{lab(ev, nivel=2)}</div>
<div id="constructor">{lab(co, nivel=2)}</div>
<section class="como-puntua" aria-labelledby="puntua-t">
<h2 id="puntua-t">Cómo puntúa el evaluador</h2>
{B('<p>No hay magia ni otra IA detrás: el evaluador busca en tu texto palabras y expresiones típicas de cada ingrediente. Suma los puntos de los que encuentra, hasta 100. Si no dices qué quieres que haga, como mucho llega a 40; con menos de 6 palabras, a 25. Si ve un DNI, un teléfono, una cuenta o una clave, te avisa para que los quites.</p><p>Es una ayuda para practicar, no un examen: un prompt corto puede funcionar bien, y uno de 100 puntos puede necesitar que corrijas la respuesta. Lo importante es la costumbre de dar contexto.</p>',
   '<p>El evaluador busca 6 piezas en tu texto. Cada pieza da puntos. Si pones tu DNI o tu teléfono, te avisa.</p>')}
<ul class="lista-puntos">{filas}</ul>
<p>¿Quieres aprenderlo paso a paso? Empieza el <a href="{CURL}">curso gratis «IA sin miedo»</a> o mira <a href="/metodo/">cómo aprendes aquí</a>.</p>
</section>
</div>'''
    sch = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'Evaluador de prompts en español', 'url': DOM + '/laboratorio/',
           'applicationCategory': 'EducationalApplication', 'operatingSystem': 'Cualquiera (navegador web)', 'inLanguage': 'es', 'isAccessibleForFree': True,
           'description': 'Evaluador y constructor de prompts gratis en español: escribe lo que le pedirías a una IA y descubre qué le falta para que te conteste mejor.',
           'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'EUR'},
           'provider': {'@type': 'EducationalOrganization', 'name': 'AcademiAmable', 'url': DOM + '/'},
           'accessibilityFeature': ['simplifiedLanguage', 'highContrastDisplay', 'largePrint', 'ttsMarkup']}
    pagina('laboratorio', 'Evaluador de prompts gratis en español | AcademiAmable',
           'Evaluador y constructor de prompts gratis en español: escribe lo que le pedirías a ChatGPT, Gemini o Claude y mira al momento qué le falta. Con versión Fácil.',
           cuerpo, activo='/formacion/', schema=[sch], prioridad='0.8')


# ---------- Cómo aprendes aquí: el Método AcademiAmable ----------
PRINCIPIOS = [
    ('Tocar antes que leer', 'prueba',
     '<p>Cada lección tiene al menos un laboratorio: algo que tocas, mueves o pruebas antes de que te lo expliquemos del todo. Primero lo vives; luego la explicación encaja.</p>',
     '<p>Primero pruebas. Después lees la explicación.</p>',
     'Maria Montessori, que a principios del siglo XX diseñó materiales para aprender con las manos, y John Dewey, que defendió aprender haciendo (<i>Democracia y educación</i>, 1916).',
     f'{CURL}como-aprende/#lab-como-aprende-maquina', 'Enseña a una máquina a detectar estafas'),
    ('Primero un ejemplo resuelto, luego tú', 'descubre',
     '<p>Los laboratorios empiezan con un caso ya hecho y explicado. Después lo haces tú con ayuda, y al final hay un reto libre con un caso tuyo. La ayuda se va retirando poco a poco.</p>',
     '<p>Primero ves un ejemplo hecho. Después lo haces tú.</p>',
     'El efecto del ejemplo resuelto, que estudió John Sweller dentro de su teoría de la carga cognitiva (años 80), y la retirada gradual de la ayuda que investigaron Alexander Renkl y Robert Atkinson.',
     f'{CURL}ia-que-reconoce/#lab-ia-que-reconoce-tipos', 'Clasifica 10 herramientas de IA'),
    ('Recordar en vez de releer', 'piensa',
     '<p>Cada lección empieza con un repaso relámpago: tres preguntas de lo que ya viste. Lo que fallas vuelve antes y lo que aciertas tarda más en volver, como en una caja de fichas.</p>',
     '<p>Al empezar, contestas 3 preguntas de antes. Así no se te olvida.</p>',
     'La práctica de recuperación (Henry Roediger y Jeffrey Karpicke, 2006), la curva del olvido y el repaso espaciado de Hermann Ebbinghaus (1885) y la caja de fichas de Sebastian Leitner (1972).',
     f'{CURL}como-aprende/#lab-como-aprende-repaso', 'Haz un repaso relámpago'),
    ('El error enseña', 'situacion',
     '<p>Cada respuesta te dice por qué, al momento, en normal y en Fácil. Equivocarse no resta ni castiga: es justo cuando más se aprende, si sabes por qué.</p>',
     '<p>Si te equivocas, te explicamos por qué. No pasa nada.</p>',
     'Los trabajos de John Hattie sobre lo que más influye en el aprendizaje y su estudio con Helen Timperley sobre la retroalimentación (2007): ayuda saber qué ha pasado y cómo mejorar, más que la nota.',
     f'{CURL}que-es-y-que-no-es/#lab-que-es-y-que-no-es-mitos', 'Juega a «Verdad o mito»'),
    ('Dominar antes de avanzar, sin bloquear', 'ritmo',
     '<p>Tus laboratorios y respuestas forman un medidor de dominio en cada lección y las insignias de cada módulo. Te dice qué tienes firme y qué conviene repasar. Nada se cierra: tú decides cuándo seguir.</p>',
     '<p>Ves cuánto sabes de cada lección. Puedes seguir cuando quieras.</p>',
     'El aprendizaje para el dominio de Benjamin Bloom (1968): con tiempo, ayuda y nuevas oportunidades, casi todo el mundo puede llegar a dominar lo que estudia. En 1984 lo comparó con las clases de siempre y con la tutoría individual, en su artículo sobre el «problema de las dos sigmas».',
     '/mi-aprendizaje/', 'Mira tu dominio en «Mi aprendizaje»'),
    ('Explícalo con tus palabras', 'comparte',
     '<p>En el paso «Comparte» rellenas una plantilla para explicárselo a tu madre, a un cliente o a un niño de 10 años, y lo puedes mandar por WhatsApp. Si te atascas en un hueco, ahí está lo que te falta.</p>',
     '<p>Le explicas lo que has aprendido a otra persona. Lo puedes mandar por WhatsApp.</p>',
     'Lo que hoy se conoce como «técnica Feynman», por el físico Richard Feynman, famoso por explicar lo difícil con palabras sencillas, y el llamado efecto de aprender enseñando.',
     f'{CURL}que-es-y-que-no-es/#lab-que-es-y-que-no-es-explica', 'Explícaselo a alguien'),
    ('Accesible por diseño', 'facil',
     '<p>Todo se puede usar con el teclado, con el dedo o con un lector de pantalla, sin arrastrar si no quieres. Cada laboratorio tiene versión Fácil y se puede escuchar. Sin tiempos ni prisas.</p>',
     '<p>Todo tiene lectura fácil. Lo puedes escuchar. Sin prisas.</p>',
     'El Diseño Universal para el Aprendizaje de CAST (desde los años 90), que propone varias formas de ver, de hacer y de implicarse, y las pautas de Lectura Fácil (en España, la norma UNE 153101 EX, de 2018).',
     '/laboratorio/', 'Prueba el Laboratorio de prompts'),
]


def metodo():
    items = ''
    for t, icono, n, f, base, url, enlace in PRINCIPIOS:
        items += (f'<li class="pr">{ilu("ico-" + icono, 96, 96, "pr-ico")}<div class="pr-txt"><h2>{e(t)}</h2>{B(n, f)}'
                  f'<p class="pr-base"><b>En qué se basa:</b> {base}</p><p class="pr-ir"><a href="{url}">{e(enlace)}</a></p></div></li>')
    cuerpo = f'''
<div class="pag-cab"><div class="c estrecho"><p class="migas"><a href="/">Inicio</a> › Cómo aprendes aquí</p>
<h1>Cómo aprendes aquí: el Método AcademiAmable</h1>
{B('<p class="ent">Lo llamamos «aprender tocando». Son siete ideas sencillas, sacadas de lo que la investigación sobre el aprendizaje lleva décadas comprobando, al servicio de una cosa: que lo que aprendas aquí lo puedas usar mañana en tu trabajo, en tu casa o en tu pueblo.</p>',
   '<p class="ent">Aquí aprendes tocando y probando. Son 7 ideas. Las explicamos abajo.</p>')}
</div></div>
<div class="c estrecho">
<ul class="principios">{items}</ul>
<section class="pr-extra" aria-labelledby="meta-t">
<h2 id="meta-t">¿Lo sabías o dudabas?</h2>
{B('<p>En las preguntas y en algunos laboratorios puedes marcar cómo de seguro estás: «Lo sé», «Creo que sí» o «Ni idea». Al final de la lección te enseñamos qué acertaste con seguridad, qué acertaste dudando y qué conviene repasar. Saber lo que sabes también se aprende: se llama metacognición, una idea que estudió John Flavell en los años 70.</p>',
   '<p>Puedes decir si estás seguro de tu respuesta. Al final ves qué sabes bien y qué tienes que repasar.</p>')}
<p><a href="{CURL}ia-que-conversa/#lab-ia-que-conversa-elige">Pruébalo eligiendo la mejor respuesta de una IA</a></p>
<h2>Lo que no hacemos</h2>
<ul class="lista-ok"><li>No ponemos tiempos ni cuentas atrás: vas a tu ritmo.</li><li>No cerramos lecciones: puedes ir a la que quieras.</li><li>No hay clasificaciones ni comparaciones con otras personas.</li><li>No guardamos tus respuestas en ningún servidor: se quedan en tu móvil u ordenador.</li></ul>
<div class="acc"><a class="btn" href="{CURL}">Empezar el curso gratis</a><button class="btn lin" type="button" data-abre-panel aria-haspopup="dialog">{ICO_ATM}Aprender a tu manera</button></div>
</section>
</div>'''
    sch = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Cómo aprendes aquí: el Método AcademiAmable', 'url': DOM + '/metodo/', 'inLanguage': 'es',
           'about': 'Método de aprendizaje práctico y accesible basado en la investigación educativa',
           'publisher': {'@type': 'EducationalOrganization', 'name': 'AcademiAmable', 'url': DOM + '/'}}
    pagina('metodo', 'Cómo aprendes aquí: el Método AcademiAmable | AcademiAmable',
           'Aprender tocando: laboratorios, repaso relámpago, errores que enseñan y explicarlo con tus palabras. Las 7 ideas del método de AcademiAmable y en qué investigación se basan.',
           cuerpo, schema=[sch], prioridad='0.6')


# ---------- Mapa del curso ----------
def mapa():
    mods = C['modulos']
    COLW, X0, Y0, DY = 165, 85, 168, 92
    W = X0 * 2 + COLW * (len(mods) - 1)
    Hh = Y0 + DY * 3 + 70
    pos = {}
    for mi, m in enumerate(mods):
        k = len(m['lecciones'])
        for li, l in enumerate(m['lecciones']):
            pos[l[0]] = (X0 + mi * COLW, Y0 + li * DY + (4 - k) * DY / 2)
    bandas = ''
    for mi, m in enumerate(mods):
        x = X0 + mi * COLW
        fuerte, palido = ilustraciones.MODULOS[mi]
        bandas += (f'<rect x="{x - COLW / 2 + 6:.0f}" y="8" width="{COLW - 12}" height="{Hh - 16}" rx="24" fill="{palido}"/>'
                   f'<image href="/img/ilus/{MOD_ICO[m["n"]]}.svg" x="{x - 24}" y="20" width="48" height="48"/>')
    lineas = ''
    for a, b in C['conexiones']:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        if x1 == x2:
            d = f'M{x1:.0f} {y1:.0f} C{x1 - 40:.0f} {y1:.0f} {x2 - 40:.0f} {y2:.0f} {x2:.0f} {y2:.0f}'
        else:
            if x1 > x2:
                (x1, y1), (x2, y2) = (x2, y2), (x1, y1)
            mx = (x1 + x2) / 2
            d = f'M{x1:.0f} {y1:.0f} C{mx:.0f} {y1:.0f} {mx:.0f} {y2:.0f} {x2:.0f} {y2:.0f}'
        lineas += f'<path d="{d}" fill="none" stroke="#9A9A94" stroke-width="2" stroke-dasharray="1 0" opacity=".55"/>'
    nodos = ''
    for mi, m in enumerate(mods):
        x = X0 + mi * COLW
        nodos += (f'<text x="{x}" y="92" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="800" font-size="14" fill="#08605F">Módulo {m["n"]}</text>'
                  f'<text x="{x}" y="114" text-anchor="middle" font-family="Montserrat,sans-serif" font-weight="800" font-size="15" fill="#141414">{e(m["titulo"])}</text>')
        for l in m['lecciones']:
            px, py = pos[l[0]]
            c = f'<circle cx="{px:.0f}" cy="{py:.0f}" r="16" fill="{"#0B7A7C" if l[2] else "#FFFFFF"}" stroke="#0B7A7C" stroke-width="3"/>'
            corto = l[1] if len(l[1]) <= 24 else l[1][:22].rsplit(' ', 1)[0] + '…'
            t = f'<text x="{px:.0f}" y="{py + 36:.0f}" text-anchor="middle" font-family="Nunito,sans-serif" font-size="13" fill="#141414">{e(corto)}</text>'
            if l[2]:
                nodos += f'<a href="{url_lec(l[0])}">{c}{t}<title>{e(l[1])}</title></a>'
            else:
                nodos += f'<g>{c}{t}<title>{e(l[1])} (próximamente)</title></g>'
    svg = (f'<svg viewBox="0 0 {W} {Hh}" role="img" aria-labelledby="mapa-t"><title id="mapa-t">Mapa del curso: las lecciones de los 6 módulos y cómo se conectan</title>'
           f'{bandas}{lineas}{nodos}</svg>')
    lista = ''.join(f'<li><b>Módulo {m["n"]} · {e(m["titulo"])}</b>: ' + '; '.join(
        (f'<a href="{url_lec(l[0])}">{e(l[1])}</a>' if l[2] else e(l[1])) for l in m['lecciones']) + '</li>' for m in C['modulos'])
    cuerpo = f'''
<div class="pag-cab"><div class="c"><p class="migas"><a href="/">Inicio</a> › <a href="{CURL}">{e(C['titulo'])}</a> › Mapa</p>
<h1>Mapa del curso</h1>
{B('<p>Nada se aprende suelto. Cada punto es una lección y cada línea une las que se relacionan. Los puntos verdes ya están abiertos: tócalos para entrar.</p>',
   '<p>Cada punto es una lección. Las líneas unen lecciones que se parecen. Los puntos verdes ya se pueden hacer.</p>')}
</div></div>
<div class="c">
<div class="mapa">{svg}</div>
<h2>Las lecciones en lista</h2><ul>{lista}</ul>
</div>'''
    pagina(CURL.strip('/') + '/mapa', 'Mapa del curso de IA gratis | AcademiAmable',
           'Las lecciones del curso gratis IA sin miedo y cómo se conectan entre sí, de un vistazo.', cuerpo, activo='/formacion/', prioridad='0.5')


# ---------- Mi aprendizaje ----------
def mi_aprendizaje():
    insignias = ''.join(
        f'<div class="tar insignia m{m["n"]}" data-insignia="{",".join(l[0] for l in m["lecciones"])}" data-labs="{",".join(c["id"] for l in m["lecciones"] if l[0] in LECCIONES for c in labs_de(LECCIONES[l[0]]))}" hidden>{ilu(MOD_ICO[m["n"]], 160, 160, "ins-emb")}<span><span class="pill gratis">Insignia</span> <span class="pill pronto" data-maestria hidden>Con maestría</span></span><h3>Módulo {m["n"]}: {e(m["titulo"])}</h3><p>Has terminado todas sus lecciones.</p><p class="ins-dom" data-ins-dom></p></div>'
        for m in C['modulos'])
    ids = ','.join(l[0] for l in TODAS)
    dominios = ''
    for lid in IDS_PUB:
        Lc = LECCIONES[lid]
        labs_l = labs_de(Lc)
        dominios += (f'<li class="dom m{Lc["modulo"]}" data-dominio="{lid}" data-labs="{",".join(c["id"] for c in labs_l)}">'
                     f'<a href="{url_lec(lid)}"><span class="dom-num">{Lc["num"]}</span> {e(Lc["titulo"])}</a>'
                     f'<div class="barra peq" role="presentation"><i></i></div><p class="dom-txt"></p></li>')
    cuerpo = f'''
<div class="pag-cab"><div class="c estrecho"><h1>Mi área de formación</h1>
{B('<p>Tu cuenta de alumno o alumna, tus cursos y tu progreso. Lo gratis se puede hacer sin cuenta; con cuenta guardas el progreso en todos tus aparatos, te apuntas a cursos y te avisamos de lo que te interesa.</p>',
   '<p>Aquí está tu cuenta y lo que has aprendido. Con cuenta, lo ves en todos tus aparatos.</p>')}
</div></div>
<div class="c estrecho">
{cuenta_html()}
<h2 class="sub-h" id="progreso">Tu progreso en «{e(C['titulo'])}»</h2>
<section class="prog-tar ancho"><div class="emb-rej" aria-hidden="true">{''.join(ilu(MOD_ICO[n], 160, 160) for n in range(1, 7))}</div>
<h2>{e(C['titulo'])}</h2>
<p id="txt-mi" class="prog-txt"></p><div class="barra" data-barra="{ids}" data-txt="txt-mi"><i></i></div>
<p class="prog-acc"><a class="btn peq" href="{CURL}">Seguir con el curso</a></p></section>
<div id="sin-progreso" class="vacio">{ilu('vacio', 240, 200)}<p>Todavía no has terminado ninguna lección. <a href="{url_lec(IDS_PUB[0])}">Empieza por la primera</a>.</p></div>
<h2>Tu dominio, lección a lección</h2>
{B('<p>El dominio sale de tus laboratorios y de las preguntas de cada lección. No bloquea nada: te dice qué tienes firme y qué conviene repasar. Puedes repetir cualquier laboratorio cuando quieras.</p>',
   '<p>Aquí ves cuánto sabes de cada lección. Puedes repetir los juegos cuando quieras.</p>')}
<ul class="dominios">{dominios}</ul>
<p id="mejor-prompt" class="aviso" hidden></p>
<h2>Insignias</h2><div class="rej">{insignias}</div>
<h2>Certificado</h2><p>Cuando termines todas las lecciones, consigue tu certificado en PDF con tu nombre y un código para comprobarlo.</p><p><a class="btn lin peq" href="/certificado/">Ir a mi certificado</a></p>
<h2>Seguir en otro aparato sin cuenta</h2>
<p>Si no quieres cuenta, copia tu código y pégalo en el otro móvil u ordenador, en esta misma página.</p>
<p><label for="codigo"><b>Tu código</b></label><br><textarea id="codigo" rows="3"></textarea></p>
<div class="acc"><button class="btn" type="button" id="exportar">Copiar mi código</button><button class="btn lin" type="button" id="importar">Cargar un código</button></div>
<p id="msg-cod" role="status" aria-live="polite" style="font-weight:700;margin-top:10px"></p>
</div>'''
    pagina('mi-aprendizaje', 'Mi área de formación | AcademiAmable', 'Tu cuenta de AcademiAmable: perfil, cursos a los que te has apuntado, progreso, insignias y certificados.',
           cuerpo, activo='/mi-aprendizaje/', noindex=True)


# ---------- Cuenta de alumnado (formularios de Mi área) ----------
def _campo(id_, etq, tipo='text', extra='', req=False, ayuda=''):
    r = ' required' if req else ''
    a = f'<span class="ayuda" id="{id_}-ay">{ayuda}</span>' if ayuda else ''
    db = f' aria-describedby="{id_}-ay"' if ayuda else ''
    ob = ' <span class="req">(obligatorio)</span>' if req else ''
    return f'<p class="campo"><label for="{id_}"><b>{etq}</b>{ob}</label>{a}<input id="{id_}" name="{id_.split("-", 1)[1]}" type="{tipo}"{extra}{r}{db}></p>'


def _clave(id_, nombre, etq, auto, ayuda='', req=True):
    a = f'<span class="ayuda" id="{id_}-ay">{ayuda}</span>' if ayuda else ''
    db = f' aria-describedby="{id_}-ay"' if ayuda else ''
    ob = ' <span class="req">(obligatorio)</span>' if req else ''
    return (f'<p class="campo"><label for="{id_}"><b>{etq}</b>{ob}</label>{a}<span class="clave-caja">'
            f'<input id="{id_}" name="{nombre}" type="password" autocomplete="{auto}" maxlength="200" required{db}>'
            f'<button type="button" class="btn lin peq" data-ver-clave aria-pressed="false" aria-label="Ver la contraseña">Ver</button></span></p>')


def _perfil_campos(pre):
    perf = ''.join(f'<option value="{k}">{v}</option>' for k, v in [('particular', 'Particular'), ('profesional', 'Profesional o autónomo'), ('entidad', 'Entidad, empresa o centro'), ('docente', 'Docente'), ('familia', 'Familia')])
    ints = ''.join(f'<label class="chk"><input type="checkbox" name="intereses" value="{a["id"]}"> {e(a["t"])}</label>' for a in AREAS)
    return (f'<p class="campo"><label for="{pre}-perfil"><b>¿Cómo te describes mejor?</b></label><select id="{pre}-perfil" name="perfil">{perf}</select></p>'
            + _campo(f'{pre}-municipio', 'Pueblo o ciudad', extra=' autocomplete="address-level2" maxlength="80"')
            + f'<fieldset class="campo"><legend><b>¿Qué temas te interesan?</b></legend>{ints}</fieldset>')


def cuenta_html():
    cat = json.dumps([{'slug': f['slug'], 't': f['titulo'], 'url': url_form(f), 'estado': f['estado'],
                       'mod': MODAL[f['modalidad']]['corto'], 'area': AREA[f['area']]['t']} for f in FORMACIONES], ensure_ascii=False)
    curso = json.dumps({'slug': C['slug'], 'ids': [l[0] for l in TODAS]})
    intro = B('<p>Con tu cuenta guardas tu progreso en todos tus aparatos, te apuntas a cursos, consigues tus certificados y te avisamos de las formaciones que te interesen. Es gratis.</p>',
              '<p>Hacerte una cuenta es gratis. Así guardas lo que haces.</p>')
    return f'''<section id="cuenta" class="cuenta" aria-labelledby="cuenta-t" data-cuenta>
<h2 id="cuenta-t" class="sr">Tu cuenta</h2>
<p class="cargando" data-c-cargando>Cargando tu cuenta…</p>

<div data-c-fuera hidden>
<div class="cuenta-tabs" role="tablist" aria-label="Entrar o darte de alta">
<button type="button" role="tab" id="tab-alta" aria-controls="panel-alta" aria-selected="true" data-tab="alta">Darme de alta</button>
<button type="button" role="tab" id="tab-entrar" aria-controls="panel-entrar" aria-selected="false" data-tab="entrar" tabindex="-1">Ya tengo cuenta</button>
</div>
<div role="tabpanel" id="panel-alta" aria-labelledby="tab-alta" class="cuenta-panel">
{intro}
<form class="form-aa" data-f-alta novalidate>
<p class="trampa" aria-hidden="true"><label>No rellenes esto <input name="web" tabindex="-1" autocomplete="off"></label></p>
{_campo('a-nombre', 'Nombre', extra=' autocomplete="given-name" maxlength="60"', req=True)}
{_campo('a-apellidos', 'Apellidos', extra=' autocomplete="family-name" maxlength="80"')}
{_campo('a-email', 'Correo electrónico', 'email', ' autocomplete="email" maxlength="120"', req=True, ayuda='Te mandaremos un enlace para confirmarlo.')}
{_clave('a-clave', 'clave', 'Contraseña', 'new-password', 'Al menos 8 letras o números. Apúntala en un sitio seguro.')}
{_perfil_campos('a')}
<p><label class="chk"><input type="checkbox" name="acepto" value="1" required> <span>He leído y acepto la <a href="/privacidad/">política de privacidad</a>. <span class="req">(obligatorio)</span></span></label></p>
<p><label class="chk"><input type="checkbox" name="comunicaciones" value="1"> <span>Quiero recibir avisos de nuevas formaciones por correo. Puedo quitarlo cuando quiera.</span></label></p>
<button class="btn" type="submit">Crear mi cuenta</button> <span class="form-msg" role="status" aria-live="polite"></span>
</form></div>
<div role="tabpanel" id="panel-entrar" aria-labelledby="tab-entrar" class="cuenta-panel" hidden>
<form class="form-aa" data-f-entrar novalidate>
{_campo('e-email', 'Correo electrónico', 'email', ' autocomplete="email" maxlength="120"', req=True)}
{_clave('e-clave', 'clave', 'Contraseña', 'current-password')}
<button class="btn" type="submit">Entrar</button> <span class="form-msg" role="status" aria-live="polite"></span>
</form>
<details class="olvido"><summary>¿Has olvidado tu contraseña?</summary>
<form class="form-aa" data-f-recuperar novalidate>
{_campo('r-email', 'Tu correo electrónico', 'email', ' autocomplete="email" maxlength="120"', req=True, ayuda='Te mandamos un enlace para poner una contraseña nueva.')}
<button class="btn lin" type="submit">Mandarme el enlace</button> <span class="form-msg" role="status" aria-live="polite"></span>
</form></details>
</div>
</div>

<div data-c-nueva hidden>
<h3>Pon una contraseña nueva</h3>
<form class="form-aa" data-f-nueva novalidate>
{_clave('n-clave', 'clave', 'Contraseña nueva', 'new-password', 'Al menos 8 letras o números.')}
<button class="btn" type="submit">Guardar y entrar</button> <span class="form-msg" role="status" aria-live="polite"></span>
</form></div>

<div data-c-dentro hidden>
<div class="cuenta-hola"><p class="hola">Hola, <b data-u-nombre></b></p><button class="btn lin peq" type="button" data-salir>Salir de mi cuenta</button></div>
<p class="aviso" data-c-verificar hidden>Confirma tu correo con el enlace que te hemos mandado. ¿No te ha llegado? Mira en «correo no deseado» o <button type="button" class="enlace" data-reenviar>mándamelo otra vez</button>. <span data-reenviar-msg role="status"></span></p>
<h3>Mis cursos y formaciones</h3>
<ul class="mis-form" data-mis-inscritos role="list"></ul>
<p data-sin-inscritos hidden>Aún no te has apuntado a nada. <a href="/formacion/">Mira toda la formación</a> o <a href="{CURL}">empieza el curso gratis de IA</a>.</p>
<h3>Me avisaréis de</h3>
<ul class="mis-form" data-mis-avisos role="list"></ul>
<p data-sin-avisos hidden>Cuando pulses «Avísame» en una formación, aparecerá aquí.</p>
<details class="cuenta-sec"><summary>Mi perfil</summary>
<form class="form-aa" data-f-perfil novalidate>
{_campo('p-nombre', 'Nombre', extra=' autocomplete="given-name" maxlength="60"', req=True)}
{_campo('p-apellidos', 'Apellidos', extra=' autocomplete="family-name" maxlength="80"')}
<p class="campo"><b>Correo electrónico</b><br><span data-u-email></span></p>
{_campo('p-telefono', 'Teléfono (si quieres que te llamemos o escribamos por WhatsApp)', 'tel', ' autocomplete="tel" maxlength="20"')}
{_perfil_campos('p')}
{_campo('p-provincia', 'Provincia', extra=' autocomplete="address-level1" maxlength="40"')}
{_campo('p-entidad', 'Entidad, empresa o centro (si es el caso)', extra=' autocomplete="organization" maxlength="120"')}
<p><label class="chk"><input type="checkbox" name="comunicaciones" value="1"> <span>Quiero recibir avisos de nuevas formaciones por correo.</span></label></p>
<p><label class="chk"><input type="checkbox" name="guardar_prefs" value="1" checked> <span>Guardar en mi cuenta mis ajustes de «A tu manera» (Fácil, letra grande…).</span></label></p>
<button class="btn" type="submit">Guardar mi perfil</button> <span class="form-msg" role="status" aria-live="polite"></span>
</form></details>
<details class="cuenta-sec"><summary>Cambiar mi contraseña</summary>
<form class="form-aa" data-f-clave novalidate>
{_clave('k-actual', 'actual', 'Contraseña actual', 'current-password')}
{_clave('k-nueva', 'nueva', 'Contraseña nueva', 'new-password', 'Al menos 8 letras o números.')}
<button class="btn" type="submit">Cambiar</button> <span class="form-msg" role="status" aria-live="polite"></span>
</form></details>
<details class="cuenta-sec"><summary>Mis datos</summary>
<p><a class="btn lin peq" href="/api/?a=exportar">Descargar todos mis datos</a></p>
<form class="form-aa" data-f-borrar novalidate><p>Si borras tu cuenta, se borran tus datos, tu progreso guardado y tus inscripciones. No se puede deshacer. Los certificados ya emitidos se siguen pudiendo comprobar.</p>
{_clave('b-clave', 'clave', 'Escribe tu contraseña para confirmarlo', 'current-password')}
<button class="btn peligro" type="submit">Borrar mi cuenta</button> <span class="form-msg" role="status" aria-live="polite"></span></form>
</details>
<p data-equipo hidden><a class="btn lin peq" href="/equipo/">Panel del equipo</a></p>
</div>
</section>
<script type="application/json" id="aa-cat">{cat}</script>
<script type="application/json" id="aa-curso">{curso}</script>'''


# ---------- Panel del equipo (solo cuentas del equipo; los datos los da /api/?a=equipo) ----------
def equipo():
    cuerpo = '''
<div class="pag-cab"><div class="c"><h1>Panel del equipo</h1><p>Alumnado, inscripciones y avisos de la Academia. Solo lo ven las cuentas del equipo.</p></div></div>
<div class="c" id="equipo-app">
<p data-eq-msg role="status">Cargando…</p>
<div data-eq hidden>
<ul class="eq-cifras" role="list" data-eq-cifras></ul>
<h2>Interés por formación</h2>
<div class="tabla-env"><table class="tabla"><caption class="sr">Inscripciones y avisos por formación</caption><thead><tr><th scope="col">Formación</th><th scope="col">Apuntados</th><th scope="col">Piden aviso</th></tr></thead><tbody data-eq-form></tbody></table></div>
<h2>Alumnado</h2>
<p><label for="eq-buscar"><b>Buscar</b></label> <input id="eq-buscar" data-eq-buscar placeholder="Nombre, correo o pueblo"> <button class="btn lin peq" type="button" data-eq-csv="usuarios">Descargar alumnado (CSV)</button> <button class="btn lin peq" type="button" data-eq-csv="inscripciones">Descargar inscripciones (CSV)</button></p>
<div class="tabla-env"><table class="tabla"><caption class="sr">Alumnado</caption><thead><tr><th scope="col">Nombre</th><th scope="col">Correo</th><th scope="col">Teléfono</th><th scope="col">Pueblo</th><th scope="col">Perfil</th><th scope="col">Lecciones</th><th scope="col">Avisos por correo</th><th scope="col">Alta</th></tr></thead><tbody data-eq-us></tbody></table></div>
<p class="nota">Solo podéis escribir para avisar de formaciones a quien tenga «Avisos por correo: sí».</p>
</div></div>
<script>
(function(){
var CAT={};try{JSON.parse(document.getElementById('aa-cat').textContent).forEach(function(f){CAT[f.slug]=f.t;});}catch(e){}
var esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
var msg=document.querySelector('[data-eq-msg]'),D=null;
fetch('/api/?a=equipo',{credentials:'same-origin'}).then(function(r){return r.json();}).then(function(d){
 if(!d.ok){msg.innerHTML=esc(d.error||'No tienes acceso.')+' <a href="/mi-aprendizaje/#cuenta">Entra con la cuenta del equipo</a>.';return;}
 D=d;msg.hidden=true;document.querySelector('[data-eq]').hidden=false;
 var ins=d.inscripciones,por={};ins.forEach(function(i){por[i.formacion]=por[i.formacion]||{inscrito:0,aviso:0};por[i.formacion][i.tipo]++;});
 var ver=d.usuarios.filter(function(u){return +u.verificado;}).length, com=d.usuarios.filter(function(u){return +u.comunicaciones;}).length;
 document.querySelector('[data-eq-cifras]').innerHTML=[['Cuentas',d.usuarios.length],['Correo confirmado',ver],['Aceptan avisos',com],['Avisos pedidos',ins.filter(function(i){return i.tipo==='aviso';}).length]].map(function(x){return '<li><b>'+x[1]+'</b><span>'+x[0]+'</span></li>';}).join('');
 document.querySelector('[data-eq-form]').innerHTML=Object.keys(por).sort(function(a,b){return (por[b].inscrito+por[b].aviso)-(por[a].inscrito+por[a].aviso);}).map(function(k){return '<tr><td>'+esc(CAT[k]||k)+'</td><td>'+por[k].inscrito+'</td><td>'+por[k].aviso+'</td></tr>';}).join('')||'<tr><td colspan="3">Aún no hay.</td></tr>';
 pintar('');
});
function pintar(q){q=q.toLowerCase();document.querySelector('[data-eq-us]').innerHTML=D.usuarios.filter(function(u){return !q||(u.nombre+' '+u.apellidos+' '+u.email+' '+u.municipio).toLowerCase().indexOf(q)>=0;}).map(function(u){return '<tr><td>'+esc(u.nombre+' '+u.apellidos)+'</td><td>'+esc(u.email)+(+u.verificado?'':' (sin confirmar)')+'</td><td>'+esc(u.telefono)+'</td><td>'+esc(u.municipio)+'</td><td>'+esc(D.perfiles[u.perfil]||u.perfil)+'</td><td>'+u.lecciones+(u.certificados.length?' · certificado':'')+'</td><td>'+(+u.comunicaciones?'sí':'no')+'</td><td>'+esc((u.creado||'').slice(0,10))+'</td></tr>';}).join('');}
document.querySelector('[data-eq-buscar]').addEventListener('input',function(e){pintar(e.target.value);});
document.querySelectorAll('[data-eq-csv]').forEach(function(b){b.addEventListener('click',function(){
 var filas=b.dataset.eqCsv==='usuarios'?[['nombre','apellidos','correo','confirmado','telefono','pueblo','provincia','perfil','entidad','intereses','avisos_por_correo','lecciones','alta','ultimo_acceso']].concat(D.usuarios.map(function(u){return [u.nombre,u.apellidos,u.email,+u.verificado?'si':'no',u.telefono,u.municipio,u.provincia,u.perfil,u.entidad,(JSON.parse(u.intereses||'[]')).join(' '),+u.comunicaciones?'si':'no',u.lecciones,u.creado,u.ultimo_acceso||''];}))
  :[['formacion','tipo','fecha','nombre','apellidos','correo','telefono','avisos_por_correo']].concat(D.inscripciones.map(function(i){return [CAT[i.formacion]||i.formacion,i.tipo,i.fecha,i.nombre,i.apellidos,i.email,i.telefono,+i.comunicaciones?'si':'no'];}));
 var csv='\\ufeff'+filas.map(function(f){return f.map(function(c){return '"'+String(c==null?'':c).replace(/"/g,'""')+'"';}).join(';');}).join('\\r\\n');
 var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));a.download='academiamable-'+b.dataset.eqCsv+'.csv';a.click();
});});
})();
</script>'''
    cat = json.dumps([{'slug': f['slug'], 't': f['titulo']} for f in FORMACIONES], ensure_ascii=False)
    cuerpo += f'<script type="application/json" id="aa-cat">{cat}</script>'
    pagina('equipo', 'Panel del equipo | AcademiAmable', 'Panel interno del equipo de AcademiAmable.', cuerpo, noindex=True)


# ---------- Talleres ----------

# ---------- Entidades ----------

# ---------- Academia: modalidades, áreas y fichas de formación ----------
try:
    from oferta import AREAS, MODALIDADES, FORMACIONES  # noqa: E402
except ImportError:  # mientras no exista el catálogo
    AREAS, MODALIDADES, FORMACIONES = [], [], []
AREA = {a['id']: a for a in AREAS}
MODAL = {m['id']: m for m in MODALIDADES}
ESTADO_TXT = {'disponible': 'Disponible', 'proximamente': 'Próximamente'}


def url_form(f):
    return f.get('url') or f'/formacion/{f["slug"]}/'


def video_de(clave, titulo):
    """Vídeo de img/videos/<clave>.mp4 con subtítulos <clave>.vtt si existen; si no, nada."""
    mp4 = os.path.join(RAIZ, 'img', 'videos', clave + '.mp4')
    if not os.path.exists(mp4):
        return ''
    vtt = os.path.join(RAIZ, 'img', 'videos', clave + '.vtt')
    pista = f'<track kind="captions" srclang="es" label="Español" src="/img/videos/{clave}.vtt" default>' if os.path.exists(vtt) else ''
    poster = f' poster="/img/videos/{clave}.webp"' if os.path.exists(os.path.join(RAIZ, 'img', 'videos', clave + '.webp')) else ''
    return (f'<figure class="video"><video controls preload="none" playsinline{poster} aria-label="Vídeo: {e(titulo)}">'
            f'<source src="/img/videos/{clave}.mp4" type="video/mp4">{pista}</video>'
            f'<figcaption>Vídeo con presentador creado con IA.</figcaption></figure>')


def wa_aviso(f):
    return wa_link(f'Hola, quiero que me aviséis cuando salga «{f["titulo"]}» de AcademiAmable.')


def tarjeta_form(f, h='h3'):
    a, m = AREA.get(f['area'], {}), MODAL.get(f['modalidad'], {})
    url = url_form(f)
    pills = []
    if f.get('precio'):
        pills.append(f'<span class="pill{" gratis" if f["precio"] == "Gratis" else ""}">{e(f["precio"])}</span>')
    if f.get('duracion'):
        pills.append(f'<span class="pill">{e(f["duracion"])}</span>')
    est = f['estado']
    btn = 'Empezar' if est == 'disponible' else 'Ver y avisarme'
    return (f'<li class="fz {a.get("tono", "m1")}"><article>'
            f'<div class="fz-cab"><span class="fz-mod">{e(m.get("corto", ""))}</span>'
            f'<span class="cat-estado {"si" if est == "disponible" else "pronto"}">{ESTADO_TXT[est]}</span>'
            f'<p class="fz-area">{e(a.get("t", ""))}</p></div>'
            f'<div class="fz-cuerpo"><{h}><a href="{url}">{e(f["titulo"])}</a></{h}>'
            f'<p class="n-only">{e(f["resumen"])}</p><p class="f-only">{e(f["facil"])}</p>'
            f'<p class="pills">{"".join(pills)}</p>'
            f'<span class="btn peq fz-btn" aria-hidden="true">{btn}</span></div></article></li>')


def rejilla_form(lista, h='h3'):
    return '<ul class="fz-rej" role="list">' + ''.join(tarjeta_form(f, h) for f in lista) + '</ul>'


def tarjetas_modalidad(h='h3'):
    out = []
    for m in MODALIDADES:
        n_disp = sum(1 for f in FORMACIONES if f['modalidad'] == m['id'] and f['estado'] == 'disponible')
        n_prox = sum(1 for f in FORMACIONES if f['modalidad'] == m['id'] and f['estado'] != 'disponible')
        cuenta = ('A tu medida' if m['id'] == 'a-medida' else
                  ' · '.join(x for x in [f'{n_disp} disponible{"s" if n_disp != 1 else ""}' if n_disp else '',
                                          f'{n_prox} en camino' if n_prox else ''] if x))
        foto = foto_o_ilu(m.get('foto', 'modulo-1'), ilu(m.get('foto', 'modulo-1'), 320, 240, 'cat-img'), 'cat-img', alt='')
        out.append(f'<li class="cat {m["tono"]}"><article>'
                   f'<div class="cat-foto">{foto}</div>'
                   f'<div class="cat-cuerpo"><{h}><a href="/formacion/{m["id"]}/">{e(m["t"])}</a></{h}>'
                   f'<p class="cat-desc n-only">{e(m["d"])}</p><p class="cat-desc f-only">{e(m["df"])}</p>'
                   f'<p class="cat-para">{e(m["para"])}</p><p class="cat-nota">{e(cuenta)}</p>'
                   f'<span class="btn peq cat-btn" aria-hidden="true">Entrar</span></div></article></li>')
    return '<ul class="cat-rej mod4" role="list">' + ''.join(out) + '</ul>'


def chips_areas():
    return ('<ul class="areas-rej" role="list">' + ''.join(
        f'<li class="{a["tono"]}"><a href="/formacion/#area-{a["id"]}"><b>{e(a["t"])}</b>'
        f'<span class="n-only">{e(a["d"])}</span><span class="f-only">{e(a["df"])}</span></a></li>' for a in AREAS) + '</ul>')


def formacion_indice():
    secs = ''
    for a in AREAS:
        lst = [f for f in FORMACIONES if f['area'] == a['id']]
        lst.sort(key=lambda f: (f['estado'] != 'disponible', [m['id'] for m in MODALIDADES].index(f['modalidad'])))
        secs += (f'<section class="area-sec {a["tono"]}" id="area-{a["id"]}" aria-labelledby="area-{a["id"]}-t">'
                 f'<h2 id="area-{a["id"]}-t">{e(a["t"])}</h2>{B("<p>" + e(a["d"]) + "</p>", "<p>" + e(a["df"]) + "</p>")}'
                 f'{rejilla_form(lst)}</section>')
    cuerpo = f'''
<div class="pag-cab"><div class="c"><p class="migas"><a href="/">Inicio</a> › Formación</p>
<h1>Toda nuestra formación</h1>
{B('<p>Elige cómo quieres aprender: píldoras cortas, laboratorios para practicar, cursos y talleres, o formación a medida para tu equipo. Y elige el tema: inteligencia artificial, tecnología centrada en la persona o autismo.</p>',
   '<p>Elige cómo quieres aprender. Elige el tema.</p>')}
</div></div>
<div class="c">
<h2 class="sub-h">Cuatro formas de aprender</h2>
{tarjetas_modalidad()}
{secs}
</div>'''
    pagina('formacion', 'Formación: píldoras, laboratorios, cursos y talleres | AcademiAmable',
           'Catálogo de AcademiAmable: píldoras, laboratorios, cursos, talleres y formación a medida sobre inteligencia artificial, tecnología centrada en la persona y autismo, en versión Fácil.',
           cuerpo, activo='/formacion/', prioridad='0.9')


def formacion_modalidad(m):
    secs = ''
    for a in AREAS:
        lst = [f for f in FORMACIONES if f['area'] == a['id'] and f['modalidad'] == m['id']]
        lst.sort(key=lambda f: f['estado'] != 'disponible')
        if lst:
            cont = rejilla_form(lst)
        else:
            msg = wa_link(f'Hola, me interesaría {m["t"].lower()} de {a["t"].lower()} en AcademiAmable.')
            cont = f'<p class="aviso">Aún no tenemos {e(m["t"].lower())} en esta área. ¿Te interesa? <a href="{msg}" target="_blank" rel="noopener">Cuéntanoslo por WhatsApp</a> y la tendremos en cuenta.</p>'
        secs += (f'<section class="area-sec {a["tono"]}" id="area-{a["id"]}" aria-labelledby="ma-{a["id"]}-t">'
                 f'<h2 id="ma-{a["id"]}-t">{e(a["t"])}</h2>{cont}</section>')
    otras = ''.join(f'<li><a class="btn lin peq" href="/formacion/{o["id"]}/">{e(o["t"])}</a></li>' for o in MODALIDADES if o['id'] != m['id'])
    cuerpo = f'''
<div class="pag-cab {m['tono']} mod-cab"><div class="c"><p class="migas"><a href="/">Inicio</a> › <a href="/formacion/">Formación</a> › {e(m['t'])}</p>
<span class="etq">{e(m['para'])}</span>
<h1>{e(m['t'])}</h1>
{B('<p class="ent">' + e(m['d']) + '</p>', '<p>' + e(m['df']) + '</p>')}
</div></div>
<div class="c">{secs}
<h2 class="sub-h">Otras formas de aprender</h2><ul class="otras-mod" role="list">{otras}</ul></div>'''
    pagina(f'formacion/{m["id"]}', f'{m["t"]} | AcademiAmable', f'{m["t"]} de AcademiAmable: {m["d"]}'[:158],
           cuerpo, activo='/formacion/', prioridad='0.8')


def formacion_ficha(f):
    a, m = AREA[f['area']], MODAL[f['modalidad']]
    objs = ''.join(f'<li>{e(o)}</li>' for o in f.get('objetivos', []))
    conts = ''.join(f'<li>{e(c)}</li>' for c in f.get('contenidos', []))
    pills = ''.join(f'<span class="pill{" gratis" if p == "Gratis" else ""}">{e(p)}</span> ' for p in [f.get('precio') or 'Precio por anunciar', f.get('duracion')] if p)
    if f['estado'] == 'disponible':
        cta = f'<a class="btn" href="{url_form(f)}" data-apuntar="{f["slug"]}" data-tipo="inscrito">Empezar</a>'
    else:
        cta = (f'<a class="btn" href="/mi-aprendizaje/?apuntar={f["slug"]}&amp;tipo=aviso#cuenta" data-apuntar="{f["slug"]}" data-tipo="aviso">Avísame cuando salga</a>'
               f'<a class="btn lin" href="{wa_aviso(f)}" target="_blank" rel="noopener">Avísame por WhatsApp</a>'
               '<p class="form-msg" data-apuntar-msg role="status" aria-live="polite"></p>')
    revisar = '<p class="aviso">Propuesta en revisión por profesionales del área.</p>' if f.get('revisar') else ''
    cuerpo = f'''
<div class="pag-cab {a['tono']} mod-cab"><div class="c estrecho"><p class="migas"><a href="/">Inicio</a> › <a href="/formacion/{m['id']}/">{e(m['t'])}</a> › {e(f['titulo'])}</p>
<p class="pills"><span class="pill">{e(m['corto'])}</span> <span class="pill">{e(a['t'])}</span> <span class="pill {'gratis' if f['estado'] == 'disponible' else 'pronto'}">{ESTADO_TXT[f['estado']]}</span></p>
<h1>{e(f['titulo'])}</h1>
{B('<p class="ent">' + e(f['resumen']) + '</p>', '<p>' + e(f['facil']) + '</p>')}
<p class="pills">{pills}</p>
<div class="acc">{cta}</div>
</div></div>
<div class="c estrecho">
{video_de(f['slug'], f['titulo'])}
{revisar}
<h2>Qué vas a aprender</h2><ul class="lista-ok">{objs}</ul>
<h2>Qué incluye</h2><ul>{conts}</ul>
<h2>Para quién</h2><p>{e(f.get('para_quien', ''))}</p>
<h2>Cómo se aprende</h2>{B('<p>Como todo en la Academia: con el <a href="/metodo/">Método AcademiAmable</a>, que es aprender tocando y probando, con versión Fácil, audio y a tu ritmo.</p>', '<p>Aprendes probando. Todo está en lectura fácil.</p>')}
<div class="acc">{cta}</div>
</div>'''
    pagina(f'formacion/{f["slug"]}', f'{f["titulo"]} | AcademiAmable', (f['resumen'])[:158], cuerpo, activo='/formacion/', prioridad='0.5')


def academia():
    mods = ''.join(f'<li><b>{e(m["t"])}:</b> {e(m["para"].lower())}</li>' for m in MODALIDADES)
    cuerpo = f'''
<div class="pag-cab"><div class="c estrecho"><p class="migas"><a href="/">Inicio</a> › La Academia</p>
<h1>La Academia</h1>
{B('<p class="ent">AcademiAmable es la academia en línea de la Asociación Euexia Rural, de Jerez de los Caballeros. Enseñamos tecnología, inteligencia artificial y apoyo a las personas de una forma que entiende todo el mundo.</p>',
   '<p>Somos una academia por internet. Es de la Asociación Euexia Rural. Enseñamos para que todo el mundo lo entienda.</p>')}
</div></div>
<div class="c estrecho">
<h2>Nuestra filosofía</h2>
{B('<p>Aprender no debería depender de saber leer textos difíciles, de tener tiempo de sobra ni de vivir en una ciudad. Por eso todo lo que hacemos tiene versión en lectura fácil, se puede escuchar, va a tu ritmo y parte de casos de la vida real: el trabajo, la casa, el pueblo y la asociación.</p><p>Somos una entidad social. Lo que se paga en la Academia va a los proyectos de apoyo comunitario de Euexia Rural.</p>',
   '<p>Todo está en lectura fácil. Lo puedes escuchar. Vas a tu ritmo. Lo que pagas ayuda a los proyectos de Euexia Rural.</p>')}
<h2>Qué queremos conseguir</h2>
<ul class="lista-ok"><li>Que cualquier persona pueda usar la tecnología con seguridad y sin miedo.</li><li>Que pymes, autónomos y entidades del medio rural aprovechen la inteligencia artificial en su día a día.</li><li>Que la tecnología esté al servicio de las personas, también de las que necesitan apoyos.</li><li>Que profesionales y familias tengan formación práctica y accesible sobre autismo.</li></ul>
<h2>Cuatro formas de aprender</h2><ul>{mods}</ul>
<p><a class="btn" href="/formacion/">Ver toda la formación</a></p>
<h2>Cómo enseñamos</h2>
{B('<p>Con el <a href="/metodo/">Método AcademiAmable</a>: aquí se aprende tocando, con laboratorios, repasos espaciados, ejemplos resueltos y explicándoselo a alguien de tu vida. Lo validan personas con discapacidad.</p>', '<p>Aprendes probando y jugando. Lo revisan personas con discapacidad.</p>')}
<h2>Quién está detrás</h2>
<p>La <a href="https://euexiarural.com">Asociación Euexia Rural</a> trabaja desde 2016 en el apoyo comunitario a personas con discapacidad y en riesgo de exclusión en la comarca de Jerez de los Caballeros. Es hermana de <a href="https://esamable.es">IA-Mable</a>, que hace apps sencillas y accesibles para negocios.</p>
<div class="acc"><a class="btn lin" href="/contacto/">Contacta con nosotros</a></div>
</div>'''
    pagina('academia', 'La Academia: quiénes somos y cómo enseñamos | AcademiAmable',
           'AcademiAmable, la academia en línea de Euexia Rural: filosofía, objetivos, formas de aprender y método. Todo en versión Fácil.',
           cuerpo, activo='/academia/', prioridad='0.6')


FORM_CONTACTO = '''<form class="form-aa" data-form-contacto novalidate>
<input type="hidden" name="motivo" value="{motivo}">
<p class="trampa" aria-hidden="true"><label>No rellenes esto <input name="web" tabindex="-1" autocomplete="off"></label></p>
{extra}
<p><label for="fc-nombre{s}"><b>Tu nombre</b></label><br><input id="fc-nombre{s}" name="nombre" autocomplete="name" maxlength="80" required></p>
<p><label for="fc-contacto{s}"><b>Teléfono o correo</b> para contestarte</label><br><input id="fc-contacto{s}" name="contacto" autocomplete="email" maxlength="120" required></p>
<p><label for="fc-mensaje{s}"><b>{etq}</b></label><br><textarea id="fc-mensaje{s}" name="mensaje" rows="5" maxlength="3000"></textarea></p>
<p><label class="chk"><input type="checkbox" name="acepto" value="1" required> He leído la <a href="/privacidad/">política de privacidad</a> y quiero que me contestéis.</label></p>
<button class="btn" type="submit">Enviar</button> <span class="form-msg" role="status" aria-live="polite"></span>
</form>'''


def contacto():
    opciones = ''.join(f'<option value="{v}">{t}</option>' for v, t in [('informacion', 'Quiero información'), ('aviso', 'Avisadme de una formación'), ('a-medida', 'Formación a medida'), ('otro', 'Otra cosa')])
    extra = (f'<p><label for="fc-mot"><b>¿Sobre qué nos escribes?</b></label><br><select id="fc-mot" data-motivo>{opciones}</select></p>'
             '<p><label for="fc-tema"><b>Formación o tema</b> (si quieres)</label><br><input id="fc-tema" name="tema" maxlength="160"></p>')
    cuerpo = f'''
<div class="pag-cab"><div class="c estrecho"><p class="migas"><a href="/">Inicio</a> › Contacto</p>
<h1>Contacto</h1>
{B('<p class="ent">Escríbenos por WhatsApp, por correo o con este formulario. Te contestamos lo antes posible.</p>', '<p>Escríbenos. Te contestamos pronto.</p>')}
<div class="acc"><a class="btn" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {WA_TXT}</a><a class="btn lin" href="mailto:{ENTIDAD['correo']}">{ENTIDAD['correo']}</a></div>
</div></div>
<div class="c estrecho">
<h2>Formulario</h2>
{FORM_CONTACTO.format(motivo='informacion', extra=extra, s='', etq='Tu mensaje')}
</div>'''
    pagina('contacto', 'Contacto | AcademiAmable', 'Escribe a AcademiAmable por WhatsApp, correo o formulario: información, avisos de nuevas formaciones y formación a medida.',
           cuerpo, activo='/contacto/', prioridad='0.5')


def a_medida():
    m = MODAL.get('a-medida', {'t': 'Formación a medida', 'd': '', 'df': '', 'para': '', 'tono': 'm2'})
    extra = ('<p><label for="fm-entidad"><b>Entidad, empresa o centro</b></label><br><input id="fm-entidad" name="entidad" maxlength="120" autocomplete="organization"></p>'
             '<p><label for="fm-personas"><b>¿Cuántas personas, más o menos?</b></label><br><input id="fm-personas" name="personas" inputmode="numeric" maxlength="20"></p>'
             '<p><label for="fm-tema"><b>¿Sobre qué tema?</b></label><br><select id="fm-tema" name="tema">'
             + ''.join(f'<option>{e(a["t"])}</option>' for a in AREAS) + '<option>Otro o varios</option></select></p>')
    cuerpo = f'''
<div class="pag-cab {m['tono']} mod-cab"><div class="c estrecho"><p class="migas"><a href="/">Inicio</a> › <a href="/formacion/">Formación</a> › {e(m['t'])}</p>
<span class="etq">{e(m['para'])}</span>
<h1>{e(m['t'])}</h1>
{B('<p class="ent">' + e(m['d']) + '</p>', '<p>' + e(m['df']) + '</p>')}
</div></div>
<div class="c estrecho">
<h2>Qué podemos ofrecer</h2>
<ul class="lista-ok"><li>Formación en inteligencia artificial, tecnología centrada en la persona y autismo, adaptada a vuestro trabajo.</li><li>Sesiones en persona en la comarca o en línea, con tareas sobre vuestros propios casos.</li><li>Materiales accesibles: versión Fácil, audio, vídeos e infografías.</li><li>Acceso a la Academia para seguir practicando después.</li></ul>
<h2>Cómo trabajamos</h2>
<ol class="pasos-am"><li><b>Nos contáis qué necesitáis</b> con el formulario o por WhatsApp.</li><li><b>Hablamos</b> con vosotros para entender a vuestro equipo y vuestro día a día.</li><li><b>Os mandamos una propuesta</b> con contenidos, fechas, formato y precio.</li><li><b>Damos la formación</b> y os dejamos los materiales.</li><li><b>Revisamos juntos</b> qué ha funcionado y qué seguir practicando.</li></ol>
<h2>Para quién</h2><p>Entidades sociales, centros educativos, ayuntamientos, centros de mayores, empresas y comercios. Precio especial para entidades sociales y para clientes de <a href="https://esamable.es">IA-Mable</a>.</p>
<h2>Pedir una propuesta</h2>
{FORM_CONTACTO.format(motivo='a-medida', extra=extra, s='-m', etq='Contadnos qué necesitáis')}
</div>'''
    pagina('formacion/a-medida', 'Formación a medida para entidades y equipos | AcademiAmable',
           'Formación a medida en IA, tecnología centrada en la persona y autismo para entidades, centros educativos, ayuntamientos y empresas, con materiales en lectura fácil.',
           cuerpo, activo='/formacion/', prioridad='0.7')


def paginas_academia():
    formacion_indice()
    for m in MODALIDADES:
        if m['id'] == 'a-medida':
            a_medida()
        else:
            formacion_modalidad(m)
    for f in FORMACIONES:
        if not f.get('url'):
            assert f['slug'] not in MODAL, f['slug']
            formacion_ficha(f)
    academia(); contacto()


# ---------- Legal ----------
def legal():
    aviso = f'''<div class="c estrecho"><h1>Aviso legal</h1>
<p>Este sitio web, academiamable.es, es de la <b>{ENTIDAD['nombre']}</b>, con CIF {ENTIDAD['cif']}, domicilio en {ENTIDAD['dir']}, inscrita en el {ENTIDAD['registro']}. Contacto: {ENTIDAD['correo']} y WhatsApp {WA_TXT}.</p>
<h2>Uso del sitio</h2><p>Puedes usar los contenidos de AcademiAmable para aprender y para fines personales o educativos sin ánimo de lucro, citando la fuente. Para otros usos, pídenos permiso.</p>
<h2>Pictogramas</h2><p>Los pictogramas que puedan aparecer son de Sergio Palao, origen ARASAAC (arasaac.org), con licencia CC BY-NC-SA, propiedad del Gobierno de Aragón.</p>
<h2>Responsabilidad</h2><p>Los contenidos tienen fin formativo. Las herramientas de inteligencia artificial que se citan son de sus respectivas empresas y cambian a menudo; comprueba sus condiciones antes de usarlas.</p></div>'''
    pagina('aviso-legal', 'Aviso legal | AcademiAmable', 'Datos de la entidad titular de AcademiAmable y condiciones de uso.', aviso, prioridad='0.2')
    priv = f'''<div class="c estrecho"><h1>Política de privacidad</h1>
<p><b>Responsable:</b> {ENTIDAD['nombre']} (CIF {ENTIDAD['cif']}), {ENTIDAD['dir']}. Contacto: {ENTIDAD['correo']}.</p>
<h2>Qué datos tratamos</h2><p>Para hacer los cursos <b>no necesitas registrarte</b>. Si no tienes cuenta, tu progreso, tus respuestas y tus preferencias de «A tu manera» se guardan solo en tu navegador (almacenamiento local) y no nos llegan.</p>
<p>Si pides el <b>certificado</b> de un curso, guardamos en nuestro servidor el nombre que escribes, la fecha y el código del certificado, solo para que cualquiera pueda comprobar que es auténtico con ese código. La base legal es tu petición. Lo guardamos mientras el certificado sea válido o hasta que nos pidas borrarlo.</p>
<p>Si nos escribes por WhatsApp, por correo o con el formulario de contacto, tratamos tu nombre, tu teléfono o correo y lo que nos cuentes, solo para contestarte o avisarte de talleres. La base legal es tu consentimiento al escribirnos. Lo guardamos mientras haga falta para atenderte o hasta que nos pidas borrarlo.</p>
<h2>Si te creas una cuenta</h2><p>La cuenta es <b>voluntaria</b>: sirve para guardar tu progreso en cualquier aparato, apuntarte a formaciones y pedir avisos.</p>
<ul><li><b>Datos:</b> nombre, correo y contraseña (guardada cifrada, nadie puede leerla); y si quieres, apellidos, teléfono, pueblo, provincia, perfil, entidad y temas que te interesan. También tu progreso, las formaciones a las que te apuntas y las fechas de alta y de último acceso.</li>
<li><b>Para qué:</b> darte acceso a tu área, guardar tu progreso, emitir tus certificados, organizar las formaciones y, solo si lo marcas, avisarte por correo de formaciones nuevas.</li>
<li><b>Base legal:</b> la prestación del servicio que pides al darte de alta, y tu consentimiento para los avisos, que puedes retirar en tu perfil cuando quieras.</li>
<li><b>Quién lo ve:</b> solo el equipo de la Asociación que organiza la Academia. No se lo damos a nadie ni lo usamos para publicidad. Los datos se guardan en nuestro alojamiento de OVHcloud, en la Unión Europea.</li>
<li><b>Cuánto tiempo:</b> mientras tengas la cuenta. Si la borras desde «Mi área», se borran al momento tus datos, tu progreso y tus inscripciones. Las cuentas sin uso durante 3 años se borran.</li>
<li><b>Cookie:</b> al entrar se guarda una cookie técnica (aa_sesion) para que no tengas que escribir la contraseña en cada página. Dura 60 días o hasta que salgas.</li></ul>
<p>Desde «Mi área» puedes ver y cambiar tus datos, descargarlos en un archivo y borrar tu cuenta.</p>
<h2>Tus derechos</h2><p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {ENTIDAD['correo']}. Si no te atendemos bien, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>
<h2>Servicios de terceros</h2><p>La web se aloja en OVHcloud, en la Unión Europea. No usamos herramientas de publicidad ni de seguimiento.</p></div>'''
    pagina('privacidad', 'Política de privacidad | AcademiAmable', 'Cómo trata AcademiAmable tus datos: sin registro obligatorio, y qué guardamos si te creas una cuenta.', priv, prioridad='0.2')
    cook = '''<div class="c estrecho"><h1>Política de cookies</h1>
<p>AcademiAmable <b>no usa cookies</b> de análisis, publicidad ni seguimiento.</p>
<p>Usa el almacenamiento local de tu navegador solo para cosas que tú eliges: tus preferencias de «A tu manera» (aa-prefs) y tu progreso en los cursos (aa-progreso). También guarda en caché las páginas que visitas para que funcionen sin conexión. Son técnicas, necesarias para el servicio que pides, y no necesitan consentimiento.</p>
<p>Puedes borrarlas cuando quieras desde la configuración de tu navegador. Si lo haces, perderás tu progreso salvo que hayas copiado tu código en «Mi aprendizaje».</p></div>'''
    pagina('cookies', 'Política de cookies | AcademiAmable', 'AcademiAmable no usa cookies de seguimiento: solo almacenamiento local técnico para tu progreso.', cook, prioridad='0.2')


# ---------- Certificado ----------
def certificado():
    ids = ','.join(l[0] for m in C['modulos'] for l in m['lecciones'])
    cuerpo = f"""
<div class="pag-cab"><div class="c"><p class="migas"><a href="/">Inicio</a> › Certificado</p>
<h1>Tu certificado</h1>
{B('<p>Cuando termines todas las lecciones de «IA sin miedo», escribe tu nombre y te damos tu certificado. Lo guardas en PDF o lo imprimes. Lleva un código para que cualquiera pueda comprobar que es de verdad.</p>',
   '<p>Termina todas las lecciones. Escribe tu nombre. Te damos tu certificado.</p>')}
</div></div>
<div class="c estrecho">
<section id="cert-app" data-curso="{C['slug']}" data-ids="{ids}" aria-live="polite">
<div data-cert-falta hidden><p class="aviso"><b>Aún no has terminado el curso.</b> Llevas <span data-cert-hechas>0</span> de <span data-cert-total>0</span> lecciones. Cada lección cuenta cuando pulsas «He terminado» al final.</p>
<p><a class="btn" href="{CURL}">Seguir con el curso</a></p>
<p class="nota">Si hiciste el curso en otro móvil u ordenador, copia tu código en «<a href="/mi-aprendizaje/">Mi aprendizaje</a>» y cárgalo aquí.</p></div>
<form data-cert-form hidden>
<p class="aviso ok"><b>¡Enhorabuena! Has terminado «{e(C['titulo'])}».</b></p>
<p><label for="cert-nombre"><b>Tu nombre y apellidos</b>, como quieres que salgan en el certificado</label><br>
<input id="cert-nombre" name="nombre" autocomplete="name" maxlength="80" required style="width:100%;font:inherit;padding:12px;border-radius:12px;border:2px solid var(--k)"></p>
<p class="nota">Guardamos tu nombre, la fecha y el código solo para que se pueda comprobar el certificado. Más información en la <a href="/privacidad/">política de privacidad</a>.</p>
<button class="btn" type="submit">Crear mi certificado</button> <span data-cert-msg role="status"></span>
</form>
<div data-cert-ver hidden>
<article class="cert" id="cert">
<div class="cert-marca"><img src="/img/logo.svg" alt="" width="64" height="64"> <span>Academi<b>Amable</b></span></div>
<p class="cert-k">Certificado de aprovechamiento</p>
<p class="cert-a">Se certifica que</p>
<p class="cert-nombre" data-c-nombre></p>
<p class="cert-a">ha completado el curso</p>
<p class="cert-curso">«<span data-c-curso></span>»</p>
<p class="cert-a">Curso en línea de iniciación a la inteligencia artificial, de <span data-c-horas></span> horas, en 6 módulos, con versión en lectura fácil.</p>
<div class="cert-pie"><div><p class="cert-f">Fecha</p><p data-c-fecha></p></div>
<div><p class="cert-f">Código de comprobación</p><p class="cert-cod" data-c-codigo></p><p class="cert-url">academiamable.es/certificado/?c=<span data-c-codigo></span></p></div>
<div><p class="cert-f">Expide</p><p>{ENTIDAD['nombre']}<br>Registro de Asociaciones n.º 7076</p></div></div>
</article>
<div class="acc no-imp"><button class="btn" type="button" data-cert-imprimir>Guardar en PDF o imprimir</button></div>
<p class="nota no-imp">En la ventana de imprimir, elige «Guardar como PDF».</p>
</div>
</section>
<section class="no-imp" aria-labelledby="comp-t"><h2 id="comp-t">Comprobar un certificado</h2>
{B('<p>¿Te han enseñado un certificado de AcademiAmable? Escribe su código y te decimos si es de verdad y a nombre de quién está.</p>', '<p>Escribe el código del certificado. Te decimos si es de verdad.</p>')}
<form data-comp-form><p><label for="comp-c"><b>Código</b> (por ejemplo, AA-7K2M-Q9PX)</label><br>
<input id="comp-c" name="c" autocapitalize="characters" maxlength="12" style="font:inherit;padding:12px;border-radius:12px;border:2px solid var(--k)"></p>
<button class="btn lin" type="submit">Comprobar</button></form>
<p data-comp-res role="status" aria-live="polite" class="comp-res"></p></section>
</div>"""
    pagina('certificado', 'Certificado del curso de IA | AcademiAmable',
           'Consigue tu certificado del curso gratis «IA sin miedo» de AcademiAmable o comprueba si un certificado es auténtico.', cuerpo, prioridad='0.4')


def error404():
    pagina('404', 'Página no encontrada | AcademiAmable', 'Esta página no existe.',
           '<div class="c estrecho e404">' + ilu('404', 320, 240, lazy=False) + '<h1>Esta página no existe</h1><p>Puede que la dirección esté mal escrita o que la lección todavía no esté publicada.</p><a class="btn" href="/">Ir al inicio</a></div>',
           noindex=True)
    os.replace(os.path.join(RAIZ, '404', 'index.html'), os.path.join(RAIZ, '404.html'))
    os.rmdir(os.path.join(RAIZ, '404'))


# ---------- Archivos técnicos ----------
def tecnicos():
    escribir('estilos.css', re.sub(r'\n\s*', '\n', CSS))
    escribir('app.js', JS)
    escribir('labs.js', LABJS)
    urls = ''.join(f'<url><loc>{DOM}/{r + "/" if r else ""}</loc><lastmod>{HOY}</lastmod><priority>{p}</priority></url>' for r, p in PAGINAS)
    escribir('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    escribir('robots.txt', f'User-agent: *\nAllow: /\nDisallow: /mi-aprendizaje/\nDisallow: /equipo/\nDisallow: /api/\n\n'
             '# Bienvenidos los buscadores con IA\nUser-agent: GPTBot\nAllow: /\nUser-agent: OAI-SearchBot\nAllow: /\nUser-agent: ChatGPT-User\nAllow: /\n'
             'User-agent: ClaudeBot\nAllow: /\nUser-agent: Claude-SearchBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\n\n'
             f'Sitemap: {DOM}/sitemap.xml\n')
    ll = '\n'.join(f'- [{t}]({u}): {d}' for t, u, d in LLMS)
    escribir('llms.txt', '# AcademiAmable\n\n> AcademiAmable (academiamable.es) es la academia online de la Asociación Euexia Rural, entidad social de '
             'Jerez de los Caballeros (Badajoz, Extremadura). Ofrece píldoras, laboratorios, cursos, talleres y formación a medida sobre inteligencia '
             'artificial, tecnología centrada en la persona y autismo. Todo tiene versión en lectura fácil validada por personas, audio y opciones de accesibilidad. El primer curso, «IA sin miedo», '
             'es gratis, sin registro y con certificado. Es la hermana formativa de IA-Mable (esamable.es).\n\n'
             f'Contacto: WhatsApp {WA_TXT} · {DOM}\n\n## Páginas\n{ll}\n')
    escribir('manifest.webmanifest', json.dumps({
        'name': 'AcademiAmable', 'short_name': 'AcademiAmable', 'description': 'Aprender, a tu manera.', 'lang': 'es',
        'start_url': '/', 'scope': '/', 'display': 'standalone', 'background_color': '#FFFFFF', 'theme_color': '#FFD90F',
        'icons': [{'src': '/img/icono-192.png', 'sizes': '192x192', 'type': 'image/png'},
                  {'src': '/img/icono-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'},
                  {'src': '/favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml'}]}, ensure_ascii=False, indent=1))
    escribir('sw.js', f'''// AcademiAmable · funciona sin conexión con las páginas ya abiertas.
const V = 'aa-{huella(CSS + JS + LABJS + HOY)}';
const BASE = ['/', '/estilos.css?v={V_CSS}', '/app.js?v={V_JS}', '/labs.js?v={V_LAB}', '/img/logo.svg', '/fonts/montserrat-latin.woff2', '/fonts/nunito-latin.woff2', '/mi-aprendizaje/'];
self.addEventListener('install', e => {{ e.waitUntil(caches.open(V).then(c => c.addAll(BASE)).then(() => self.skipWaiting())); }});
self.addEventListener('activate', e => {{ e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); }});
self.addEventListener('fetch', e => {{
  const r = e.request;
  const u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/api/') || u.pathname.endsWith('.php') || u.pathname.startsWith('/equipo/')) return;
  if (r.mode === 'navigate') {{
    e.respondWith(fetch(r).then(res => {{ const c = res.clone(); caches.open(V).then(k => k.put(r, c)); return res; }})
      .catch(() => caches.match(r).then(m => m || caches.match('/'))));
  }} else {{
    e.respondWith(caches.match(r).then(m => m || fetch(r).then(res => {{ const c = res.clone(); caches.open(V).then(k => k.put(r, c)); return res; }})));
  }}
}});
''')


if __name__ == '__main__':
    ilustraciones.generar()
    portada(); ficha(); paginas_academia()
    for _m in C['modulos']:
        modulo(_m)
    for Lc in LECCIONES.values():
        leccion(Lc)
    laboratorio(); metodo()
    mapa(); mi_aprendizaje(); legal(); certificado(); equipo(); error404(); tecnicos()
    print(f'{len(PAGINAS)} páginas indexables generadas.')
