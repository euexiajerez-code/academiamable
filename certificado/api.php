<?php
// Certificados de AcademiAmable: emitir (POST) y comprobar (GET ?c=CODIGO).
// El registro se guarda solo en el servidor, en certificado/datos/emitidos.jsonl (no está en GitHub).
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

const CURSOS = ['iniciacion-ia' => ['titulo' => 'IA sin miedo', 'horas' => 9]];
$dir = __DIR__ . '/datos';
$reg = $dir . '/emitidos.jsonl';

function salir($code, $data) { http_response_code($code); echo json_encode($data, JSON_UNESCAPED_UNICODE); exit; }
function limpia($s) { $s = trim(preg_replace('/\s+/u', ' ', strip_tags((string)$s))); return mb_substr($s, 0, 80); }
function busca($reg, $codigo) {
  if (!is_file($reg)) return null;
  foreach (file($reg, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) as $l) {
    $d = json_decode($l, true);
    if ($d && hash_equals($d['codigo'], $codigo)) return $d;
  }
  return null;
}

if ($_SERVER['REQUEST_METHOD'] === 'GET') {
  $c = strtoupper(preg_replace('/[^A-Za-z0-9-]/', '', $_GET['c'] ?? ''));
  if (!preg_match('/^AA-[A-Z0-9]{4}-[A-Z0-9]{4}$/', $c)) salir(400, ['ok' => false, 'error' => 'Código con formato incorrecto.']);
  $d = busca($reg, $c);
  if (!$d) salir(404, ['ok' => false, 'error' => 'No hay ningún certificado con ese código.']);
  salir(200, ['ok' => true, 'codigo' => $d['codigo'], 'nombre' => $d['nombre'], 'curso' => $d['curso_titulo'], 'horas' => $d['horas'], 'fecha' => $d['fecha']]);
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') salir(405, ['ok' => false]);
$in = json_decode(file_get_contents('php://input'), true) ?: [];
$nombre = limpia($in['nombre'] ?? '');
$curso = $in['curso'] ?? '';
if (mb_strlen($nombre) < 3) salir(400, ['ok' => false, 'error' => 'Escribe tu nombre y apellidos.']);
if (!isset(CURSOS[$curso])) salir(400, ['ok' => false, 'error' => 'Curso desconocido.']);
// Límite sencillo: 5 certificados por IP y día.
$ipd = hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . date('Y-m-d'));
$n = 0;
if (is_file($reg)) foreach (file($reg, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) as $l) { $d = json_decode($l, true); if ($d && ($d['ipd'] ?? '') === $ipd) $n++; }
if ($n >= 5) salir(429, ['ok' => false, 'error' => 'Has pedido muchos certificados hoy. Prueba mañana.']);
$alf = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
do {
  $c = 'AA-'; for ($i = 0; $i < 8; $i++) { $c .= $alf[random_int(0, strlen($alf) - 1)]; if ($i === 3) $c .= '-'; }
} while (busca($reg, $c));
$d = ['codigo' => $c, 'nombre' => $nombre, 'curso' => $curso, 'curso_titulo' => CURSOS[$curso]['titulo'],
      'horas' => CURSOS[$curso]['horas'], 'fecha' => date('Y-m-d'), 'ipd' => $ipd];
if (!is_dir($dir)) mkdir($dir, 0750, true);
if (file_put_contents($reg, json_encode($d, JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX) === false) salir(500, ['ok' => false, 'error' => 'No se ha podido guardar. Inténtalo más tarde.']);
salir(200, ['ok' => true, 'codigo' => $c, 'nombre' => $nombre, 'curso' => $d['curso_titulo'], 'horas' => $d['horas'], 'fecha' => $d['fecha']]);
