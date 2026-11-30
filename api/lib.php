<?php
// AcademiAmable · cuentas de alumnado (PHP 8.0 + SQLite).
// Los datos viven en api/datos/academia.sqlite, que no está en GitHub y no se sirve por la web.

const SITIO = 'https://academiamable.es';
const CORREO_DE = 'AcademiAmable <no-responder@academiamable.es>';
// Correos del equipo con acceso al panel /equipo/ (deben verificar su cuenta).
const EQUIPO = ['proyectos@euexiarural.com', 'administracion@euexiarural.com'];
const PERFILES = ['particular' => 'Particular', 'profesional' => 'Profesional o autónomo', 'entidad' => 'Entidad, empresa o centro', 'docente' => 'Docente', 'familia' => 'Familia'];
const AREAS = ['ia' => 'Inteligencia artificial', 'tecnologia-persona' => 'Tecnología centrada en la persona', 'autismo' => 'Autismo'];

function db(): PDO {
  static $pdo = null;
  if ($pdo) return $pdo;
  $dir = __DIR__ . '/datos';
  if (!is_dir($dir)) mkdir($dir, 0750, true);
  $pdo = new PDO('sqlite:' . $dir . '/academia.sqlite', null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
  $pdo->exec('PRAGMA journal_mode = WAL; PRAGMA foreign_keys = ON; PRAGMA busy_timeout = 4000;');
  $pdo->exec('CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL, hash TEXT NOT NULL, nombre TEXT NOT NULL, apellidos TEXT DEFAULT "",
    telefono TEXT DEFAULT "", municipio TEXT DEFAULT "", provincia TEXT DEFAULT "", perfil TEXT DEFAULT "particular", entidad TEXT DEFAULT "",
    intereses TEXT DEFAULT "[]", prefs TEXT DEFAULT "{}", comunicaciones INTEGER DEFAULT 0, verificado INTEGER DEFAULT 0,
    creado TEXT NOT NULL, actualizado TEXT NOT NULL, ultimo_acceso TEXT)');
  $pdo->exec('CREATE TABLE IF NOT EXISTS progreso (usuario_id INTEGER PRIMARY KEY REFERENCES usuarios(id) ON DELETE CASCADE, datos TEXT NOT NULL, actualizado TEXT NOT NULL)');
  $pdo->exec('CREATE TABLE IF NOT EXISTS inscripciones (usuario_id INTEGER REFERENCES usuarios(id) ON DELETE CASCADE, formacion TEXT NOT NULL,
    tipo TEXT NOT NULL, fecha TEXT NOT NULL, PRIMARY KEY (usuario_id, formacion))');
  $pdo->exec('CREATE TABLE IF NOT EXISTS tokens (hash TEXT PRIMARY KEY, usuario_id INTEGER REFERENCES usuarios(id) ON DELETE CASCADE, tipo TEXT NOT NULL, caduca INTEGER NOT NULL)');
  $pdo->exec('CREATE TABLE IF NOT EXISTS intentos (clave TEXT NOT NULL, momento INTEGER NOT NULL)');
  // Limpieza de vez en cuando: tokens caducados, intentos viejos y cuentas sin uso en 3 años (lo dice la política de privacidad).
  if (random_int(1, 50) === 1) {
    $pdo->prepare('DELETE FROM tokens WHERE caduca < ?')->execute([time()]);
    $pdo->prepare('DELETE FROM intentos WHERE momento < ?')->execute([time() - 86400]);
    $pdo->prepare('DELETE FROM usuarios WHERE COALESCE(ultimo_acceso, creado) < ?')->execute([date('c', strtotime('-3 years'))]);
  }
  return $pdo;
}

function ahora(): string { return date('c'); }
function salir(int $code, array $d): void { http_response_code($code); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }
function error(string $msg, int $code = 400): void { salir($code, ['ok' => false, 'error' => $msg]); }
function limpia($s, int $max): string { $s = trim(preg_replace('/\s+/u', ' ', strip_tags((string)$s))); return mb_substr($s, 0, $max); }

function sesion(): void {
  if (session_status() === PHP_SESSION_ACTIVE) return;
  session_name('aa_sesion');
  session_set_cookie_params(['lifetime' => 60 * 60 * 24 * 60, 'path' => '/', 'secure' => !empty($_SERVER['HTTPS']), 'httponly' => true, 'samesite' => 'Lax']);
  ini_set('session.gc_maxlifetime', (string)(60 * 60 * 24 * 60));
  $dir = __DIR__ . '/datos/sesiones';
  if (!is_dir($dir)) mkdir($dir, 0750, true);
  session_save_path($dir);
  session_start();
}

function usuario(): ?array {
  sesion();
  if (empty($_SESSION['uid'])) return null;
  $q = db()->prepare('SELECT * FROM usuarios WHERE id = ?'); $q->execute([$_SESSION['uid']]);
  $u = $q->fetch();
  return $u ?: null;
}

function exige_usuario(): array { $u = usuario(); if (!$u) error('Tienes que entrar en tu cuenta.', 401); return $u; }
function es_equipo(array $u): bool { return $u['verificado'] && in_array(strtolower($u['email']), EQUIPO, true); }

function publico(array $u): array {
  return ['nombre' => $u['nombre'], 'apellidos' => $u['apellidos'], 'email' => $u['email'], 'telefono' => $u['telefono'],
          'municipio' => $u['municipio'], 'provincia' => $u['provincia'], 'perfil' => $u['perfil'], 'entidad' => $u['entidad'],
          'intereses' => json_decode($u['intereses'] ?: '[]', true), 'prefs' => json_decode($u['prefs'] ?: '{}') ?: new stdClass(),
          'comunicaciones' => (bool)$u['comunicaciones'], 'verificado' => (bool)$u['verificado'], 'creado' => $u['creado'], 'equipo' => es_equipo($u)];
}

// Límite de intentos: máximo $n por $seg segundos para una clave (IP + acción).
function limite(string $accion, int $n, int $seg): void {
  $clave = hash('sha256', $accion . '|' . ($_SERVER['REMOTE_ADDR'] ?? ''));
  $db = db(); $t = time();
  $db->prepare('DELETE FROM intentos WHERE momento < ?')->execute([$t - 86400]);
  $q = $db->prepare('SELECT COUNT(*) FROM intentos WHERE clave = ? AND momento > ?'); $q->execute([$clave, $t - $seg]);
  if ((int)$q->fetchColumn() >= $n) error('Demasiados intentos. Espera unos minutos y vuelve a probar.', 429);
  $db->prepare('INSERT INTO intentos VALUES (?, ?)')->execute([$clave, $t]);
}

function token_nuevo(int $uid, string $tipo, int $horas): string {
  $t = rtrim(strtr(base64_encode(random_bytes(24)), '+/', '-_'), '=');
  $db = db();
  $db->prepare('DELETE FROM tokens WHERE usuario_id = ? AND tipo = ?')->execute([$uid, $tipo]);
  $db->prepare('INSERT INTO tokens VALUES (?, ?, ?, ?)')->execute([hash('sha256', $t), $uid, $tipo, time() + $horas * 3600]);
  return $t;
}

function token_usa(string $t, string $tipo): ?int {
  $db = db(); $h = hash('sha256', $t);
  $q = $db->prepare('SELECT usuario_id, caduca FROM tokens WHERE hash = ? AND tipo = ?'); $q->execute([$h, $tipo]);
  $r = $q->fetch();
  if (!$r) return null;
  $db->prepare('DELETE FROM tokens WHERE hash = ?')->execute([$h]);
  return $r['caduca'] >= time() ? (int)$r['usuario_id'] : null;
}

function correo(string $para, string $asunto, string $texto): bool {
  $cab = 'From: ' . CORREO_DE . "\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";
  return @mail($para, '=?UTF-8?B?' . base64_encode($asunto) . '?=', $texto, $cab);
}

function correo_verificar(array $u): bool {
  $t = token_nuevo((int)$u['id'], 'verificar', 72);
  return correo($u['email'], 'Confirma tu cuenta de AcademiAmable',
    "Hola, {$u['nombre']}:\n\nGracias por darte de alta en AcademiAmable. Para confirmar tu correo, abre este enlace:\n\n" . SITIO . "/mi-aprendizaje/?verificar=$t\n\n" .
    "El enlace vale 3 días. Si no has sido tú, no hagas nada.\n\nUn saludo,\nAcademiAmable · Asociación Euexia Rural\nWhatsApp +34 639 924 211");
}

function lee_json(): array {
  $origen = $_SERVER['HTTP_ORIGIN'] ?? '';
  $host = preg_replace('/:\d+$/', '', strtolower($_SERVER['HTTP_HOST'] ?? ''));
  if ($origen && strtolower((string)parse_url($origen, PHP_URL_HOST)) !== $host) error('Origen no permitido.', 403);
  $in = json_decode(file_get_contents('php://input'), true);
  return is_array($in) ? $in : [];
}
