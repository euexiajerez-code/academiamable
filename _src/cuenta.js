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
