/* AcademiAmable · panel «A tu manera», escuchar, glosario, cuestionarios, paso a paso y progreso.
   Todo se guarda solo en este navegador (localStorage). Nada sale del dispositivo. */
(function () {
  var H = document.documentElement;
  var LS = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  var OPC = { facil: 'is-facil', oir: 'is-oir', grande: 'is-grande', contraste: 'is-contraste', pasos: 'is-pasos', pictos: 'is-pictos' };
  var prefs = LS.get('aa-prefs', {});

  function aplicar() {
    Object.keys(OPC).forEach(function (k) { H.classList.toggle(OPC[k], !!prefs[k]); });
    document.querySelectorAll('[data-opc]').forEach(function (i) { i.checked = !!prefs[i.dataset.opc]; });
    if (prefs.pasos) irPaso(pasoActual);
  }

  /* Panel */
  var panel = document.getElementById('panel');
  var abridor = null;
  function abrir(e) {
    abridor = e && e.currentTarget;
    panel.classList.add('abierto');
    panel.querySelector('.cerrar').focus();
  }
  function cerrar() {
    panel.classList.remove('abierto');
    if (abridor) abridor.focus();
  }
  document.querySelectorAll('[data-abre-panel]').forEach(function (b) { b.addEventListener('click', abrir); });
  if (panel) {
    panel.querySelector('.cerrar').addEventListener('click', cerrar);
    panel.addEventListener('click', function (e) { if (e.target === panel) cerrar(); });
    panel.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') cerrar();
      if (e.key === 'Tab') {
        var f = panel.querySelectorAll('button, input');
        var a = f[0], z = f[f.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
      }
    });
    panel.querySelectorAll('[data-opc]').forEach(function (i) {
      i.addEventListener('change', function () { prefs[i.dataset.opc] = i.checked; LS.set('aa-prefs', prefs); aplicar(); });
    });
  }

  /* Escuchar: lee en voz alta el texto visible del bloque */
  var hablando = null;
  function textoVisible(el) {
    var c = el.cloneNode(true);
    c.querySelectorAll('.oir, .sr, [hidden]').forEach(function (n) { n.remove(); });
    if (H.classList.contains('is-facil')) c.querySelectorAll('.n').forEach(function (n) { n.remove(); });
    else c.querySelectorAll('.f').forEach(function (n) { n.remove(); });
    return c.textContent.replace(/\s+/g, ' ').trim();
  }
  document.querySelectorAll('.oir').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!('speechSynthesis' in window)) { alertaSuave(b, 'Tu navegador no puede leer en voz alta.'); return; }
      var on = b.getAttribute('aria-pressed') === 'true';
      speechSynthesis.cancel();
      document.querySelectorAll('.oir').forEach(function (o) { o.setAttribute('aria-pressed', 'false'); });
      if (on) return;
      var u = new SpeechSynthesisUtterance(textoVisible(b.closest('[data-leer]')));
      u.lang = 'es-ES'; u.rate = H.classList.contains('is-facil') ? 0.9 : 1;
      var v = speechSynthesis.getVoices().filter(function (x) { return x.lang && x.lang.indexOf('es') === 0; });
      if (v.length) u.voice = v.filter(function (x) { return x.lang === 'es-ES'; })[0] || v[0];
      u.onend = function () { b.setAttribute('aria-pressed', 'false'); };
      b.setAttribute('aria-pressed', 'true');
      hablando = u; speechSynthesis.speak(u);
    });
  });
  function alertaSuave(cerca, txt) {
    var p = document.createElement('p'); p.setAttribute('role', 'status'); p.textContent = txt;
    cerca.after(p); setTimeout(function () { p.remove(); }, 4000);
  }

  /* Glosario al tocar */
  var defAbierta = null;
  function cerrarDef() { if (defAbierta) { defAbierta.btn.setAttribute('aria-expanded', 'false'); defAbierta.el.remove(); defAbierta = null; } }
  document.querySelectorAll('button.g').forEach(function (b) {
    b.setAttribute('aria-expanded', 'false');
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var misma = defAbierta && defAbierta.btn === b;
      cerrarDef();
      if (misma) return;
      var d = document.createElement('span');
      d.className = 'def'; d.setAttribute('role', 'note'); d.textContent = b.dataset.def;
      var r = b.getBoundingClientRect();
      d.style.left = Math.max(8, Math.min(window.scrollX + r.left, window.scrollX + innerWidth - 316)) + 'px';
      d.style.top = (window.scrollY + r.bottom + 8) + 'px';
      document.body.appendChild(d);
      b.setAttribute('aria-expanded', 'true');
      defAbierta = { btn: b, el: d };
    });
  });
  document.addEventListener('click', cerrarDef);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') cerrarDef(); });

  /* Progreso */
  var prog = LS.get('aa-progreso', { lecciones: {}, cuestionarios: {} });
  ['lecciones', 'cuestionarios', 'labs', 'meta', 'leitner', 'estado'].forEach(function (k) { prog[k] = prog[k] || {}; });
  function guardarProg() { LS.set('aa-progreso', prog); pintarProgreso(); if (window.AA && window.AA.alGuardar) window.AA.alGuardar(); }
  /* Mezcla otro progreso (de otro aparato o de la cuenta) con este, sin perder nada */
  function mezclar(d) {
    if (!d || !d.lecciones) return false;
    Object.keys(d.lecciones).forEach(function (k) { if (!prog.lecciones[k]) prog.lecciones[k] = d.lecciones[k]; });
    Object.keys(d.cuestionarios || {}).forEach(function (k) { prog.cuestionarios[k] = Math.max(prog.cuestionarios[k] || 0, d.cuestionarios[k]); });
    Object.keys(d.labs || {}).forEach(function (k) { prog.labs[k] = Math.max(prog.labs[k] || 0, d.labs[k]); });
    ['meta', 'leitner', 'estado'].forEach(function (g) { Object.keys(d[g] || {}).forEach(function (k) { if (prog[g][k] == null) prog[g][k] = d[g][k]; }); });
    if (d.meta && d.meta.cert) { prog.meta.cert = prog.meta.cert || {}; Object.keys(d.meta.cert).forEach(function (k) { prog.meta.cert[k] = prog.meta.cert[k] || d.meta.cert[k]; }); }
    if (d.leitnerSesion > (prog.leitnerSesion || 0)) prog.leitnerSesion = d.leitnerSesion;
    return true;
  }
  /* labs.js usa este mismo objeto para guardar sus resultados */
  window.AA = { prog: prog, guardar: guardarProg, mezclar: mezclar, prefs: prefs, ponerPrefs: function (p) { Object.keys(OPC).forEach(function (k) { prefs[k] = !!p[k]; }); LS.set('aa-prefs', prefs); aplicar(); } };

  /* Cuestionarios corregidos al momento */
  document.querySelectorAll('form.quiz').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var total = 0, bien = 0, lec = f.dataset.id, m = prog.meta[lec] = prog.meta[lec] || {};
      f.querySelectorAll('fieldset.q').forEach(function (fs) {
        total++;
        var q = fs.dataset.q, marcada = fs.querySelector('input[name="q' + q + '"]:checked'), conf = fs.querySelector('input[name="q' + q + 'c"]:checked');
        fs.querySelectorAll('label').forEach(function (l) { l.classList.remove('bien', 'mal'); var s = l.querySelector('.marca'); if (s) s.remove(); });
        var ok = fs.querySelector('input[data-ok]');
        if (marcada) {
          if (marcada === ok) { bien++; marca(marcada.parentNode, 'bien', 'Correcta'); }
          else { marca(marcada.parentNode, 'mal', 'Tu respuesta, no es la correcta'); marca(ok.parentNode, 'bien', 'La correcta'); }
          m['quiz-' + q] = { p: fs.querySelector('legend').textContent.replace(/^\d+\.\s*/, ''), ok: marcada === ok, c: conf ? conf.value : null };
        }
        var ex = fs.querySelector('.expl');
        if (ex) ex.hidden = !marcada;
      });
      var res = f.querySelector('.res');
      res.textContent = bien === total ? '¡Todo bien! ' + bien + ' de ' + total + '.' :
        'Tienes ' + bien + ' de ' + total + '. Mira la explicación de cada pregunta y vuelve a probar si quieres.';
      prog.cuestionarios[f.dataset.id] = Math.max(prog.cuestionarios[f.dataset.id] || 0, bien / total);
      guardarProg();
    });
  });

  function marca(label, clase, txt) {
    label.classList.add(clase);
    var s = document.createElement('span'); s.className = 'marca'; s.textContent = txt; label.appendChild(s);
  }

  /* Dominio de una lección (0-100): media de las preguntas de «Piensa» y de sus laboratorios */
  function dominio(lec, labs) {
    var v = [prog.cuestionarios[lec] || 0].concat(labs.map(function (l) { return prog.labs[l] || 0; }));
    return Math.round(100 * v.reduce(function (a, b) { return a + b; }, 0) / v.length);
  }
  function lista(el) { return (el.dataset.labs || '').split(',').filter(Boolean); }
  function pintarDominio() {
    document.querySelectorAll('[data-resumen]').forEach(function (r) {
      var lec = r.dataset.resumen, labs = lista(r), p = dominio(lec, labs);
      r.querySelector('[data-dom-pc]').textContent = p + ' %';
      r.querySelector('.barra i').style.width = p + '%';
      r.querySelectorAll('[data-res-lab]').forEach(function (li) {
        var id = li.dataset.resLab, v = id === 'quiz' ? prog.cuestionarios[lec] : prog.labs[id], hecho = v != null;
        li.querySelector('.est').classList.toggle('hecha', hecho);
        li.querySelector('.est').setAttribute('aria-label', hecho ? 'Hecho' : 'Sin hacer');
        li.querySelector('.res-nota').textContent = hecho ? Math.round(v * 100) + ' %' : '';
      });
      var mc = r.querySelector('[data-metacog]'), m = prog.meta[lec] || {}, hay = false;
      mc.querySelectorAll('ul').forEach(function (u) { u.innerHTML = ''; });
      Object.keys(m).forEach(function (k) {
        var x = m[k]; if (!x.c) return; hay = true;
        var g = x.ok && x.c === 'seguro' ? 'a' : x.ok ? 'b' : 'c';
        var li = document.createElement('li'); li.textContent = x.p + (!x.ok && x.c === 'seguro' ? ' (estabas seguro)' : '');
        mc.querySelector('.mc-' + g + ' ul').appendChild(li);
      });
      mc.querySelectorAll('.mc').forEach(function (d) { d.hidden = !d.querySelector('li'); });
      mc.hidden = !hay; r.querySelector('[data-mc-vacio]').hidden = hay;
    });
    document.querySelectorAll('[data-dominio]').forEach(function (li) {
      var lec = li.dataset.dominio, labs = lista(li), p = dominio(lec, labs);
      var hechos = labs.filter(function (l) { return prog.labs[l] != null; }).length;
      li.querySelector('.barra i').style.width = p + '%';
      li.querySelector('.dom-txt').textContent = 'Dominio ' + p + ' %. Laboratorios hechos: ' + hechos + ' de ' + labs.length + (prog.cuestionarios[lec] != null ? '. Preguntas: ' + Math.round(prog.cuestionarios[lec] * 100) + ' %.' : '.');
    });
    document.querySelectorAll('[data-insignia]').forEach(function (el) {
      var ids = el.dataset.insignia.split(','), labs = lista(el);
      var v = ids.map(function (i) { return prog.cuestionarios[i] || 0; }).concat(labs.map(function (l) { return prog.labs[l] || 0; }));
      var p = Math.round(100 * v.reduce(function (a, b) { return a + b; }, 0) / (v.length || 1));
      var t = el.querySelector('[data-ins-dom]'); if (t) t.textContent = 'Dominio del módulo: ' + p + ' %.';
      var mz = el.querySelector('[data-maestria]'); if (mz) mz.hidden = p < 80;
    });
    var mp = document.getElementById('mejor-prompt');
    if (mp && prog.labs['laboratorio-evaluador'] != null) { mp.hidden = false; mp.textContent = 'Tu mejor prompt en el Laboratorio de prompts: ' + Math.round(prog.labs['laboratorio-evaluador'] * 100) + ' de 100.'; }
  }

  /* Marcar lección terminada */
  document.querySelectorAll('[data-terminar]').forEach(function (b) {
    b.addEventListener('click', function () {
      prog.lecciones[b.dataset.terminar] = new Date().toISOString().slice(0, 10);
      guardarProg();
      var m = document.getElementById('msg-fin');
      if (m) m.textContent = '¡Lección terminada! La tienes guardada en «Mi aprendizaje».';
    });
  });

  function pintarProgreso() {
    document.querySelectorAll('[data-lec]').forEach(function (el) {
      var h = !!prog.lecciones[el.dataset.lec];
      el.classList.toggle('hecha', h);
      el.setAttribute('aria-label', h ? 'Terminada' : 'Sin terminar');
    });
    document.querySelectorAll('[data-barra]').forEach(function (b) {
      var ids = b.dataset.barra.split(','), n = ids.filter(function (i) { return prog.lecciones[i]; }).length;
      var p = ids.length ? Math.round(100 * n / ids.length) : 0;
      b.querySelector('i').style.width = p + '%';
      var t = document.getElementById(b.dataset.txt);
      if (t) t.textContent = n + ' de ' + ids.length + ' lecciones (' + p + ' %)';
    });
    document.querySelectorAll('[data-insignia]').forEach(function (el) {
      var ids = el.dataset.insignia.split(',');
      var ok = ids.every(function (i) { return prog.lecciones[i]; });
      el.hidden = !ok;
    });
    var vacio = document.getElementById('sin-progreso');
    if (vacio) vacio.hidden = Object.keys(prog.lecciones).length > 0;
    pintarDominio();
  }

  /* Código para seguir en otro dispositivo */
  var exp = document.getElementById('exportar');
  if (exp) exp.addEventListener('click', function () {
    var cod = btoa(unescape(encodeURIComponent(JSON.stringify(prog))));
    var t = document.getElementById('codigo'); t.value = cod; t.select();
    if (navigator.clipboard) navigator.clipboard.writeText(cod).then(function () {
      document.getElementById('msg-cod').textContent = 'Código copiado. Pégalo en el otro móvil u ordenador.';
    });
  });
  var imp = document.getElementById('importar');
  if (imp) imp.addEventListener('click', function () {
    var msg = document.getElementById('msg-cod');
    try {
      var d = JSON.parse(decodeURIComponent(escape(atob(document.getElementById('codigo').value.trim()))));
      if (!mezclar(d)) throw 0;
      guardarProg(); msg.textContent = 'Listo: tu progreso se ha cargado.';
    } catch (e) { msg.textContent = 'Ese código no es válido. Cópialo entero y vuelve a probar.'; }
  });

  /* Paso a paso */
  var pasos = Array.prototype.slice.call(document.querySelectorAll('.paso'));
  var pasoActual = 0;
  function irPaso(n) {
    if (!pasos.length) return;
    pasoActual = Math.max(0, Math.min(pasos.length - 1, n));
    pasos.forEach(function (p, i) { p.classList.toggle('actual', i === pasoActual); });
    H.classList.toggle('pasos-fin', pasoActual === pasos.length - 1);
    document.querySelectorAll('[data-paso-txt]').forEach(function (t) { t.textContent = 'Paso ' + (pasoActual + 1) + ' de ' + pasos.length; });
    document.querySelectorAll('[data-paso="-1"]').forEach(function (b) { b.disabled = pasoActual === 0; });
    document.querySelectorAll('[data-paso="1"]').forEach(function (b) { b.disabled = pasoActual === pasos.length - 1; });
  }
  document.querySelectorAll('[data-paso]').forEach(function (b) {
    b.addEventListener('click', function () {
      irPaso(pasoActual + Number(b.dataset.paso));
      var h = pasos[pasoActual].querySelector('h2'); h.setAttribute('tabindex', '-1'); h.focus();
    });
  });

  aplicar();
  pintarProgreso();

  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    window.addEventListener('load', function () { navigator.serviceWorker.register('/sw.js').catch(function () {}); });
  }
})();

/* Certificado: emitir (si el curso está terminado) y comprobar */
(function () {
  var app = document.getElementById('cert-app');
  var api = '/certificado/api.php';
  function poner(d) {
    document.querySelectorAll('[data-c-nombre]').forEach(function (x) { x.textContent = d.nombre; });
    document.querySelectorAll('[data-c-curso]').forEach(function (x) { x.textContent = d.curso; });
    document.querySelectorAll('[data-c-horas]').forEach(function (x) { x.textContent = d.horas; });
    document.querySelectorAll('[data-c-codigo]').forEach(function (x) { x.textContent = d.codigo; });
    var f = new Date(d.fecha + 'T12:00:00');
    document.querySelectorAll('[data-c-fecha]').forEach(function (x) { x.textContent = f.toLocaleDateString('es-ES', { day: 'numeric', month: 'long', year: 'numeric' }); });
  }
  if (app && window.AA) {
    var prog = window.AA.prog, ids = app.dataset.ids.split(','), curso = app.dataset.curso;
    var hechas = ids.filter(function (i) { return prog.lecciones[i]; }).length;
    prog.meta.cert = prog.meta.cert || {};
    var cert = prog.meta.cert[curso];
    var q = function (s) { return app.querySelector(s); };
    if (cert) { poner(cert); q('[data-cert-ver]').hidden = false; }
    else if (hechas < ids.length) {
      q('[data-cert-hechas]').textContent = hechas; q('[data-cert-total]').textContent = ids.length; q('[data-cert-falta]').hidden = false;
    } else {
      var form = q('[data-cert-form]'); form.hidden = false;
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var msg = q('[data-cert-msg]'), bt = form.querySelector('button'); bt.disabled = true; msg.textContent = 'Creando…';
        fetch(api, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ nombre: form.nombre.value, curso: curso }) })
          .then(function (r) { return r.json(); })
          .then(function (d) {
            if (!d.ok) { msg.textContent = d.error || 'No se ha podido crear.'; bt.disabled = false; return; }
            prog.meta.cert[curso] = d; window.AA.guardar(); poner(d); form.hidden = true; q('[data-cert-ver]').hidden = false;
            document.getElementById('cert').scrollIntoView({ behavior: 'smooth' });
          })
          .catch(function () { msg.textContent = 'No hay conexión. Inténtalo otra vez.'; bt.disabled = false; });
      });
    }
    var imp = q('[data-cert-imprimir]'); if (imp) imp.addEventListener('click', function () { window.print(); });
  }
  var cf = document.querySelector('[data-comp-form]');
  if (cf) {
    var res = document.querySelector('[data-comp-res]');
    var comprobar = function (c) {
      res.textContent = 'Comprobando…';
      fetch(api + '?c=' + encodeURIComponent(c.trim().toUpperCase()))
        .then(function (r) { return r.json(); })
        .then(function (d) {
          res.textContent = d.ok ? '✓ Certificado auténtico: «' + d.curso + '», a nombre de ' + d.nombre + ', expedido el ' + new Date(d.fecha + 'T12:00:00').toLocaleDateString('es-ES', { day: 'numeric', month: 'long', year: 'numeric' }) + '.' : '✗ ' + (d.error || 'No encontrado.');
          res.className = 'comp-res ' + (d.ok ? 'si' : 'no');
        }).catch(function () { res.textContent = 'No hay conexión. Inténtalo otra vez.'; });
    };
    cf.addEventListener('submit', function (e) { e.preventDefault(); comprobar(cf.c.value); });
    var pc = new URLSearchParams(location.search).get('c');
    if (pc) { cf.c.value = pc; comprobar(pc); }
  }
})();

/* Formularios de contacto y de formación a medida */
document.querySelectorAll('[data-form-contacto]').forEach(function (f) {
  var q = new URLSearchParams(location.search), sel = f.querySelector('[data-motivo]'), mot = f.querySelector('[name=motivo]');
  if (sel) {
    if (q.get('motivo')) sel.value = q.get('motivo');
    mot.value = sel.value;
    sel.addEventListener('change', function () { mot.value = sel.value; });
  }
  var tema = f.querySelector('[name=tema]');
  if (tema && q.get('tema') && tema.tagName === 'INPUT') tema.value = q.get('tema');
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var msg = f.querySelector('.form-msg'), bt = f.querySelector('button[type=submit]');
    if (!f.nombre.value.trim() || !f.contacto.value.trim()) { msg.textContent = 'Escribe tu nombre y un teléfono o correo.'; return; }
    if (!f.acepto.checked) { msg.textContent = 'Marca la casilla de privacidad.'; return; }
    var datos = {}; new FormData(f).forEach(function (v, k) { datos[k] = v; });
    bt.disabled = true; msg.textContent = 'Enviando…';
    fetch('/contacto/enviar.php', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(datos) })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (d.ok) { f.reset(); msg.textContent = '¡Recibido! Te contestamos lo antes posible.'; }
        else { msg.textContent = d.error || 'No se ha podido enviar. Escríbenos por WhatsApp.'; }
        bt.disabled = false;
      })
      .catch(function () { msg.textContent = 'No hay conexión. Escríbenos por WhatsApp.'; bt.disabled = false; });
  });
});

/* AcademiAmable · cuenta de alumnado: alta, entrada, perfil, inscripciones y progreso sincronizado.
   Solo habla con el servidor si la persona tiene cuenta (o está en Mi área). */
(function () {
  if (!window.AA) return;
  var API = '/api/?a=';
  var LSK = 'aa-cuenta';
  var tieneCuenta = function () { try { return localStorage.getItem(LSK) === '1'; } catch (e) { return false; } };
  var marcar = function (si) { try { si ? localStorage.setItem(LSK, '1') : localStorage.removeItem(LSK); } catch (e) {} };
  var caja = document.querySelector('[data-cuenta]');
  var estado = { usuario: null, inscripciones: [] };
  var CAT = {};
  try { JSON.parse(document.getElementById('aa-cat').textContent).forEach(function (f) { CAT[f.slug] = f; }); } catch (e) {}
  var CURSO = null;
  try { CURSO = JSON.parse(document.getElementById('aa-curso').textContent); } catch (e) {}

  function api(accion, datos) {
    var op = datos ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(datos), credentials: 'same-origin', keepalive: true } : { credentials: 'same-origin' };
    return fetch(API + accion, op).then(function (r) {
      return r.json().catch(function () { return { ok: false, error: 'El servidor no responde bien. Inténtalo en un rato.' }; });
    }, function () { return { ok: false, error: 'No hay conexión. Inténtalo otra vez.' }; });
  }

  /* --- Progreso sincronizado --- */
  var tSubir = null;
  function subir() {
    if (!estado.usuario) return;
    clearTimeout(tSubir);
    tSubir = setTimeout(function () { api('progreso', { datos: window.AA.prog }); }, 1500);
  }
  function alEntrar(d) {
    estado.usuario = d.usuario; estado.inscripciones = d.inscripciones || [];
    marcar(true);
    if (d.progreso) { window.AA.mezclar(d.progreso); }
    window.AA.guardar();
    window.AA.alGuardar = subir;
    subir();
    if (d.usuario.prefs && Object.keys(d.usuario.prefs).length) window.AA.ponerPrefs(d.usuario.prefs);
    autoInscribir();
    pendiente();
  }
  // Si ha hecho alguna lección del curso gratis, queda apuntado a él.
  function autoInscribir() {
    if (!CURSO || !estado.usuario) return;
    var hecho = CURSO.ids.some(function (i) { return window.AA.prog.lecciones[i]; });
    var ya = estado.inscripciones.some(function (x) { return x.formacion === CURSO.slug; });
    if (hecho && !ya) api('inscribir', { formacion: CURSO.slug, tipo: 'inscrito' }).then(function (r) { if (r.ok) { estado.inscripciones = r.inscripciones; pintar(); } });
  }
  // Apuntarse o pedir aviso que quedó pendiente al darse de alta (?apuntar=slug&tipo=aviso)
  function pendiente() {
    var q = new URLSearchParams(location.search), s = q.get('apuntar');
    if (!s) return;
    api('inscribir', { formacion: s, tipo: q.get('tipo') === 'aviso' ? 'aviso' : 'inscrito' }).then(function (r) {
      if (r.ok) { estado.inscripciones = r.inscripciones; pintar(); history.replaceState(null, '', location.pathname); }
    });
  }

  /* --- Botones de las fichas: Apuntarme / Avísame --- */
  document.querySelectorAll('[data-apuntar]').forEach(function (b) {
    b.addEventListener('click', function (ev) {
      var slug = b.dataset.apuntar, tipo = b.dataset.tipo || 'inscrito', msg = document.querySelector('[data-apuntar-msg]');
      if (!estado.usuario) {
        if (tipo === 'aviso') { ev.preventDefault(); location.href = '/mi-aprendizaje/?apuntar=' + encodeURIComponent(slug) + '&tipo=aviso#cuenta'; }
        return; // «Empezar» sin cuenta: sigue al curso
      }
      if (tipo === 'aviso') ev.preventDefault();
      api('inscribir', { formacion: slug, tipo: tipo }).then(function (r) {
        if (r.ok && tipo === 'aviso' && msg) msg.textContent = 'Hecho: te avisaremos a tu correo y lo verás en Mi área.';
      });
    });
  });

  /* --- Mi área --- */
  function vista(n) {
    if (!caja) return;
    ['cargando', 'fuera', 'nueva', 'dentro'].forEach(function (k) { var el = caja.querySelector('[data-c-' + k + ']'); if (el) el.hidden = k !== n; });
  }
  function li(f, extra) {
    var c = CAT[f.formacion] || { t: f.formacion, url: '/formacion/', mod: '', area: '' };
    return '<li><a href="' + c.url + '">' + esc(c.t) + '</a> <span class="pill">' + esc(c.mod) + '</span> <span class="mis-area">' + esc(c.area) + '</span>' + (extra || '') +
      ' <button type="button" class="enlace" data-quitar="' + esc(f.formacion) + '">Quitar</button></li>';
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pintar() {
    if (!caja || !estado.usuario) return;
    var u = estado.usuario;
    caja.querySelectorAll('[data-u-nombre]').forEach(function (x) { x.textContent = u.nombre; });
    caja.querySelectorAll('[data-u-email]').forEach(function (x) { x.textContent = u.email; });
    caja.querySelector('[data-c-verificar]').hidden = !!u.verificado;
    caja.querySelector('[data-equipo]').hidden = !u.equipo;
    var ins = estado.inscripciones.filter(function (x) { return x.tipo === 'inscrito'; });
    var avs = estado.inscripciones.filter(function (x) { return x.tipo === 'aviso'; });
    caja.querySelector('[data-mis-inscritos]').innerHTML = ins.map(function (f) {
      var extra = '';
      if (CURSO && f.formacion === CURSO.slug) {
        var n = CURSO.ids.filter(function (i) { return window.AA.prog.lecciones[i]; }).length;
        var pc = Math.round(100 * n / CURSO.ids.length);
        extra = '<span class="barra peq mis-barra" role="progressbar" aria-valuenow="' + pc + '" aria-valuemin="0" aria-valuemax="100" aria-label="Progreso"><i style="width:' + pc + '%"></i></span> <span class="mis-pc">' + n + ' de ' + CURSO.ids.length + ' lecciones</span>';
      }
      return li(f, extra);
    }).join('');
    caja.querySelector('[data-mis-avisos]').innerHTML = avs.map(function (f) { return li(f); }).join('');
    caja.querySelector('[data-sin-inscritos]').hidden = ins.length > 0;
    caja.querySelector('[data-sin-avisos]').hidden = avs.length > 0;
    var fp = caja.querySelector('[data-f-perfil]');
    ['nombre', 'apellidos', 'telefono', 'municipio', 'provincia', 'entidad'].forEach(function (k) { if (fp[k]) fp[k].value = u[k] || ''; });
    fp.perfil.value = u.perfil || 'particular';
    fp.comunicaciones.checked = !!u.comunicaciones;
    fp.querySelectorAll('[name=intereses]').forEach(function (c) { c.checked = (u.intereses || []).indexOf(c.value) >= 0; });
  }
  function datosForm(f) {
    var d = {};
    Array.prototype.forEach.call(f.elements, function (el) {
      if (!el.name) return;
      if (el.type === 'checkbox') {
        if (el.name === 'intereses') { d.intereses = d.intereses || []; if (el.checked) d.intereses.push(el.value); }
        else d[el.name] = el.checked;
      } else d[el.name] = el.value;
    });
    return d;
  }
  function enviar(f, accion, extra, ok) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var msg = f.querySelector('.form-msg'), bt = f.querySelector('button[type=submit]');
      var falta = Array.prototype.filter.call(f.querySelectorAll('[required]'), function (x) { return x.type === 'checkbox' ? !x.checked : !x.value.trim(); })[0];
      if (falta) { msg.textContent = 'Falta: ' + (falta.closest('label, .campo').querySelector('b') || falta.closest('label')).textContent.replace(/\(obligatorio\)/, '').trim() + '.'; falta.focus(); return; }
      var d = datosForm(f); if (extra) extra(d);
      bt.disabled = true; msg.textContent = 'Un momento…';
      api(accion, d).then(function (r) {
        bt.disabled = false;
        if (!r.ok) { msg.textContent = r.error || 'No se ha podido.'; return; }
        msg.textContent = ''; ok(r, f, msg);
      });
    });
  }

  if (caja) {
    // Pestañas alta / entrar (con flechas)
    var tabs = caja.querySelectorAll('[role=tab]');
    function tab(n) {
      tabs.forEach(function (t) {
        var si = t.dataset.tab === n; t.setAttribute('aria-selected', si); t.tabIndex = si ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !si;
        if (si) t.focus();
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { tab(t.dataset.tab); });
      t.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); tab(tabs[(i + 1) % tabs.length].dataset.tab); } });
    });
    caja.querySelectorAll('[data-ver-clave]').forEach(function (b) {
      b.addEventListener('click', function () {
        var i = b.previousElementSibling, ver = i.type === 'password';
        i.type = ver ? 'text' : 'password'; b.textContent = ver ? 'Ocultar' : 'Ver'; b.setAttribute('aria-pressed', ver);
      });
    });
    enviar(caja.querySelector('[data-f-alta]'), 'alta', null, function (r) {
      alEntrar(r); pintar(); vista('dentro');
      caja.querySelector('[data-c-verificar]').hidden = false;
      caja.querySelector('.hola').focus && caja.querySelector('[data-c-dentro]').scrollIntoView();
    });
    enviar(caja.querySelector('[data-f-entrar]'), 'entrar', null, function (r) { alEntrar(r); pintar(); vista('dentro'); });
    enviar(caja.querySelector('[data-f-recuperar]'), 'recuperar', null, function (r, f, msg) { msg.textContent = 'Si hay una cuenta con ese correo, te hemos mandado un enlace. Mira también en «correo no deseado».'; });
    enviar(caja.querySelector('[data-f-perfil]'), 'perfil', function (d) { if (d.guardar_prefs) d.prefs = window.AA.prefs; }, function (r, f, msg) { estado.usuario = r.usuario; pintar(); msg.textContent = 'Guardado.'; });
    enviar(caja.querySelector('[data-f-clave]'), 'clave', null, function (r, f, msg) { f.reset(); msg.textContent = 'Contraseña cambiada.'; });
    enviar(caja.querySelector('[data-f-borrar]'), 'borrar', null, function () { marcar(false); estado.usuario = null; window.AA.alGuardar = null; vista('fuera'); });
    var tokenNueva = new URLSearchParams(location.search).get('recuperar');
    enviar(caja.querySelector('[data-f-nueva]'), 'nueva_clave', function (d) { d.token = tokenNueva; }, function (r) { history.replaceState(null, '', location.pathname); alEntrar(r); pintar(); vista('dentro'); });
    caja.querySelector('[data-salir]').addEventListener('click', function () {
      api('salir', {}).then(function () { marcar(false); estado.usuario = null; window.AA.alGuardar = null; vista('fuera'); });
    });
    caja.querySelector('[data-reenviar]').addEventListener('click', function () {
      var m = caja.querySelector('[data-reenviar-msg]');
      api('reenviar', {}).then(function (r) { m.textContent = r.ok ? 'Enviado.' : (r.error || 'No se ha podido enviar.'); });
    });
    caja.addEventListener('click', function (e) {
      var b = e.target.closest('[data-quitar]'); if (!b) return;
      api('desinscribir', { formacion: b.dataset.quitar }).then(function (r) { if (r.ok) { estado.inscripciones = r.inscripciones; pintar(); } });
    });
  }

  /* --- Arranque --- */
  var q = new URLSearchParams(location.search);
  if (caja && q.get('recuperar')) { vista('nueva'); return; }
  var verificar = q.get('verificar');
  var arranque = verificar ? api('verificar', { token: verificar }).then(function (r) {
    history.replaceState(null, '', location.pathname);
    var a = document.createElement('p'); a.className = 'aviso ' + (r.ok ? 'ok' : ''); a.setAttribute('role', 'status');
    a.textContent = r.ok ? 'Correo confirmado. ¡Gracias!' : r.error;
    if (caja) caja.prepend(a);
  }) : Promise.resolve();
  if (!caja && !tieneCuenta()) return;
  arranque.then(function () { return api('yo'); }).then(function (r) {
    if (r.ok && r.usuario) { alEntrar(r); pintar(); vista('dentro'); }
    else {
      marcar(false); vista('fuera');
      if (caja && q.get('apuntar')) {
        var a = document.createElement('p'); a.className = 'aviso'; a.textContent = 'Date de alta o entra en tu cuenta y te apuntamos a «' + ((CAT[q.get('apuntar')] || {}).t || 'la formación') + '».';
        caja.querySelector('[data-c-fuera]').prepend(a);
      }
    }
  });
})();
