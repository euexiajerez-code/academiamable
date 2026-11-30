<?php
// AcademiAmable · API de cuentas. Se llama como /api/?a=ACCION (GET o POST con JSON).
require __DIR__ . '/lib.php';
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

$a = $_GET['a'] ?? '';
$post = $_SERVER['REQUEST_METHOD'] === 'POST';
$in = $post ? lee_json() : [];
$db = db();

function inscripciones(int $uid): array {
  $q = db()->prepare('SELECT formacion, tipo, fecha FROM inscripciones WHERE usuario_id = ? ORDER BY fecha DESC'); $q->execute([$uid]);
  return $q->fetchAll();
}
function progreso(int $uid) {
  $q = db()->prepare('SELECT datos FROM progreso WHERE usuario_id = ?'); $q->execute([$uid]);
  $r = $q->fetchColumn();
  return $r ? json_decode($r) : null; // como objetos: {} vacío sigue siendo {}
}
function datos_perfil(array $in, bool $alta): array {
  $p = [
    'nombre' => limpia($in['nombre'] ?? '', 60), 'apellidos' => limpia($in['apellidos'] ?? '', 80),
    'telefono' => limpia($in['telefono'] ?? '', 20), 'municipio' => limpia($in['municipio'] ?? '', 80),
    'provincia' => limpia($in['provincia'] ?? '', 40), 'entidad' => limpia($in['entidad'] ?? '', 120),
    'perfil' => isset(PERFILES[$in['perfil'] ?? '']) ? $in['perfil'] : 'particular',
    'intereses' => json_encode(array_values(array_intersect(array_keys(AREAS), (array)($in['intereses'] ?? [])))),
    'comunicaciones' => empty($in['comunicaciones']) ? 0 : 1,
  ];
  if (mb_strlen($p['nombre']) < 2) error('Escribe tu nombre.');
  if ($p['telefono'] !== '' && !preg_match('/^[0-9 +()-]{6,20}$/', $p['telefono'])) error('El teléfono no parece correcto.');
  return $p;
}
function valida_clave(string $c): void {
  if (mb_strlen($c) < 8) error('La contraseña tiene que tener al menos 8 letras o números.');
  if (mb_strlen($c) > 200) error('La contraseña es demasiado larga.');
}
function entra(array $u): void {
  sesion(); session_regenerate_id(true); $_SESSION['uid'] = (int)$u['id'];
  db()->prepare('UPDATE usuarios SET ultimo_acceso = ? WHERE id = ?')->execute([ahora(), $u['id']]);
}
function respuesta_yo(?array $u): void {
  if (!$u) salir(200, ['ok' => true, 'usuario' => null]);
  salir(200, ['ok' => true, 'usuario' => publico($u), 'progreso' => progreso((int)$u['id']), 'inscripciones' => inscripciones((int)$u['id'])]);
}

switch ($a) {
  case 'yo':
    respuesta_yo(usuario());

  case 'alta':
    if (!$post) error('Método no permitido.', 405);
    limite('alta', 5, 3600);
    if (!empty($in['web'])) salir(200, ['ok' => true]); // trampa para robots
    $email = strtolower(limpia($in['email'] ?? '', 120));
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) error('Escribe un correo electrónico válido.');
    $clave = (string)($in['clave'] ?? ''); valida_clave($clave);
    if (empty($in['acepto'])) error('Tienes que aceptar la política de privacidad para darte de alta.');
    $p = datos_perfil($in, true);
    $q = $db->prepare('SELECT id FROM usuarios WHERE email = ?'); $q->execute([$email]);
    if ($q->fetch()) error('Ya hay una cuenta con ese correo. Entra con tu contraseña o recupérala.');
    $t = ahora();
    $db->prepare('INSERT INTO usuarios (email, hash, nombre, apellidos, telefono, municipio, provincia, perfil, entidad, intereses, comunicaciones, creado, actualizado)
                  VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)')
       ->execute([$email, password_hash($clave, PASSWORD_DEFAULT), $p['nombre'], $p['apellidos'], $p['telefono'], $p['municipio'], $p['provincia'],
                  $p['perfil'], $p['entidad'], $p['intereses'], $p['comunicaciones'], $t, $t]);
    $u = $db->query('SELECT * FROM usuarios WHERE id = ' . (int)$db->lastInsertId())->fetch();
    entra($u);
    $enviado = correo_verificar($u);
    salir(200, ['ok' => true, 'usuario' => publico($u), 'correo' => $enviado, 'progreso' => null, 'inscripciones' => []]);

  case 'entrar':
    if (!$post) error('Método no permitido.', 405);
    limite('entrar', 10, 900);
    $email = strtolower(limpia($in['email'] ?? '', 120));
    $q = $db->prepare('SELECT * FROM usuarios WHERE email = ?'); $q->execute([$email]);
    $u = $q->fetch();
    if (!$u || !password_verify((string)($in['clave'] ?? ''), $u['hash'])) error('El correo o la contraseña no coinciden.', 401);
    if (password_needs_rehash($u['hash'], PASSWORD_DEFAULT))
      $db->prepare('UPDATE usuarios SET hash = ? WHERE id = ?')->execute([password_hash((string)$in['clave'], PASSWORD_DEFAULT), $u['id']]);
    entra($u);
    respuesta_yo($u);

  case 'salir':
    sesion(); $_SESSION = []; session_destroy();
    salir(200, ['ok' => true]);

  case 'perfil':
    if (!$post) error('Método no permitido.', 405);
    $u = exige_usuario(); $p = datos_perfil($in, false);
    $prefs = json_encode((object)array_intersect_key((array)($in['prefs'] ?? []), array_flip(['facil', 'oir', 'grande', 'contraste', 'pasos', 'pictos'])));
    $db->prepare('UPDATE usuarios SET nombre=?, apellidos=?, telefono=?, municipio=?, provincia=?, perfil=?, entidad=?, intereses=?, comunicaciones=?, prefs=?, actualizado=? WHERE id=?')
       ->execute([$p['nombre'], $p['apellidos'], $p['telefono'], $p['municipio'], $p['provincia'], $p['perfil'], $p['entidad'], $p['intereses'], $p['comunicaciones'], $prefs, ahora(), $u['id']]);
    respuesta_yo(usuario());

  case 'clave':
    if (!$post) error('Método no permitido.', 405);
    $u = exige_usuario(); limite('clave', 10, 900);
    if (!password_verify((string)($in['actual'] ?? ''), $u['hash'])) error('La contraseña actual no es correcta.');
    valida_clave((string)($in['nueva'] ?? ''));
    $db->prepare('UPDATE usuarios SET hash=?, actualizado=? WHERE id=?')->execute([password_hash((string)$in['nueva'], PASSWORD_DEFAULT), ahora(), $u['id']]);
    salir(200, ['ok' => true]);

  case 'recuperar':
    if (!$post) error('Método no permitido.', 405);
    limite('recuperar', 5, 3600);
    $email = strtolower(limpia($in['email'] ?? '', 120));
    $q = $db->prepare('SELECT * FROM usuarios WHERE email = ?'); $q->execute([$email]);
    if ($u = $q->fetch()) {
      $t = token_nuevo((int)$u['id'], 'recuperar', 2);
      correo($u['email'], 'Cambia tu contraseña de AcademiAmable',
        "Hola, {$u['nombre']}:\n\nPara poner una contraseña nueva, abre este enlace:\n\n" . SITIO . "/mi-aprendizaje/?recuperar=$t\n\n" .
        "El enlace vale 2 horas. Si no lo has pedido tú, no hagas nada: tu contraseña sigue igual.\n\nAcademiAmable · Asociación Euexia Rural");
    }
    salir(200, ['ok' => true]); // misma respuesta exista o no la cuenta

  case 'nueva_clave':
    if (!$post) error('Método no permitido.', 405);
    limite('nueva_clave', 10, 900);
    valida_clave((string)($in['clave'] ?? ''));
    $uid = token_usa((string)($in['token'] ?? ''), 'recuperar');
    if (!$uid) error('El enlace ya no vale. Pide otro desde «¿Has olvidado tu contraseña?».');
    $db->prepare('UPDATE usuarios SET hash=?, verificado=1, actualizado=? WHERE id=?')->execute([password_hash((string)$in['clave'], PASSWORD_DEFAULT), ahora(), $uid]);
    $u = $db->query('SELECT * FROM usuarios WHERE id = ' . (int)$uid)->fetch();
    entra($u);
    respuesta_yo($u);

  case 'verificar':
    if (!$post) error('Método no permitido.', 405);
    $uid = token_usa((string)($in['token'] ?? ''), 'verificar');
    if (!$uid) error('El enlace ya no vale. Entra en tu cuenta y pide otro.');
    $db->prepare('UPDATE usuarios SET verificado=1 WHERE id=?')->execute([$uid]);
    salir(200, ['ok' => true]);

  case 'reenviar':
    if (!$post) error('Método no permitido.', 405);
    $u = exige_usuario(); limite('reenviar', 3, 3600);
    salir(200, ['ok' => correo_verificar($u)]);

  case 'progreso':
    if (!$post) error('Método no permitido.', 405);
    $u = exige_usuario();
    $raw = json_decode(file_get_contents('php://input')); // sin «true», para no convertir {} en []
    $j = (is_object($raw) && isset($raw->datos) && is_object($raw->datos)) ? json_encode($raw->datos, JSON_UNESCAPED_UNICODE) : false;
    if (!$j || strlen($j) > 300000) error('Progreso no válido.');
    $db->prepare('INSERT INTO progreso VALUES (?,?,?) ON CONFLICT(usuario_id) DO UPDATE SET datos=excluded.datos, actualizado=excluded.actualizado')
       ->execute([$u['id'], $j, ahora()]);
    salir(200, ['ok' => true]);

  case 'inscribir':
    if (!$post) error('Método no permitido.', 405);
    $u = exige_usuario();
    $f = preg_replace('/[^a-z0-9-]/', '', (string)($in['formacion'] ?? ''));
    $tipo = ($in['tipo'] ?? '') === 'aviso' ? 'aviso' : 'inscrito';
    if ($f === '') error('Formación desconocida.');
    $db->prepare('INSERT INTO inscripciones VALUES (?,?,?,?) ON CONFLICT(usuario_id, formacion) DO UPDATE SET tipo=excluded.tipo')->execute([$u['id'], $f, $tipo, ahora()]);
    salir(200, ['ok' => true, 'inscripciones' => inscripciones((int)$u['id'])]);

  case 'desinscribir':
    if (!$post) error('Método no permitido.', 405);
    $u = exige_usuario();
    $db->prepare('DELETE FROM inscripciones WHERE usuario_id=? AND formacion=?')->execute([$u['id'], (string)($in['formacion'] ?? '')]);
    salir(200, ['ok' => true, 'inscripciones' => inscripciones((int)$u['id'])]);

  case 'exportar':
    $u = exige_usuario();
    header('Content-Disposition: attachment; filename="mis-datos-academiamable.json"');
    echo json_encode(['cuenta' => publico($u), 'inscripciones' => inscripciones((int)$u['id']), 'progreso' => progreso((int)$u['id'])], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE);
    exit;

  case 'borrar':
    if (!$post) error('Método no permitido.', 405);
    $u = exige_usuario();
    if (!password_verify((string)($in['clave'] ?? ''), $u['hash'])) error('La contraseña no es correcta.');
    $db->prepare('DELETE FROM usuarios WHERE id=?')->execute([$u['id']]);
    sesion(); $_SESSION = []; session_destroy();
    salir(200, ['ok' => true]);

  case 'equipo':
    $u = exige_usuario();
    if (!es_equipo($u)) error('Solo para el equipo de la Academia.', 403);
    $us = $db->query('SELECT u.id, u.nombre, u.apellidos, u.email, u.telefono, u.municipio, u.provincia, u.perfil, u.entidad, u.intereses, u.comunicaciones, u.verificado, u.creado, u.ultimo_acceso, p.datos
                      FROM usuarios u LEFT JOIN progreso p ON p.usuario_id = u.id ORDER BY u.creado DESC')->fetchAll();
    $ins = $db->query('SELECT i.formacion, i.tipo, i.fecha, u.nombre, u.apellidos, u.email, u.telefono, u.comunicaciones FROM inscripciones i JOIN usuarios u ON u.id = i.usuario_id ORDER BY i.fecha DESC')->fetchAll();
    foreach ($us as &$x) {
      $d = $x['datos'] ? json_decode($x['datos'], true) : [];
      $x['lecciones'] = isset($d['lecciones']) ? count((array)$d['lecciones']) : 0;
      $x['certificados'] = isset($d['meta']['cert']) ? array_keys((array)$d['meta']['cert']) : [];
      unset($x['datos']);
    }
    salir(200, ['ok' => true, 'usuarios' => $us, 'inscripciones' => $ins, 'perfiles' => PERFILES, 'areas' => AREAS]);

  default:
    error('Acción desconocida.', 404);
}
