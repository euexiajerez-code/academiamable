<?php
// Formulario de contacto y de formación a medida de AcademiAmable.
// Guarda una copia en contacto/datos/mensajes.jsonl (no está en GitHub ni se sirve) y avisa por correo.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
const DESTINO = 'proyectos@euexiarural.com';
function salir($c, $d) { http_response_code($c); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }
function campo($in, $k, $max) { $v = trim(strip_tags((string)($in[$k] ?? ''))); $v = preg_replace("/[\r\n]+/u", ($max > 300 ? "\n" : ' '), $v); return mb_substr($v, 0, $max); }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') salir(405, ['ok' => false]);
$in = json_decode(file_get_contents('php://input'), true) ?: $_POST;
if (!empty($in['web'])) salir(200, ['ok' => true]);            // trampa para robots
$d = [
  'fecha' => date('c'), 'motivo' => campo($in, 'motivo', 60), 'nombre' => campo($in, 'nombre', 80),
  'contacto' => campo($in, 'contacto', 120), 'entidad' => campo($in, 'entidad', 120), 'personas' => campo($in, 'personas', 20),
  'tema' => campo($in, 'tema', 160), 'mensaje' => campo($in, 'mensaje', 3000),
];
if (mb_strlen($d['nombre']) < 2 || mb_strlen($d['contacto']) < 5) salir(400, ['ok' => false, 'error' => 'Escribe tu nombre y un teléfono o correo para contestarte.']);
if (empty($in['acepto'])) salir(400, ['ok' => false, 'error' => 'Marca la casilla de privacidad para poder contestarte.']);
$dir = __DIR__ . '/datos'; $reg = $dir . '/mensajes.jsonl';
$ipd = hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . date('Y-m-d')); $n = 0;
if (is_file($reg)) foreach (file($reg, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) as $l) { $x = json_decode($l, true); if ($x && ($x['ipd'] ?? '') === $ipd) $n++; }
if ($n >= 10) salir(429, ['ok' => false, 'error' => 'Has enviado muchos mensajes hoy. Escríbenos por WhatsApp.']);
$d['ipd'] = $ipd;
if (!is_dir($dir)) mkdir($dir, 0750, true);
file_put_contents($reg, json_encode($d, JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX);
$txt = "Nuevo mensaje desde academiamable.es\n\n";
foreach (['motivo' => 'Motivo', 'nombre' => 'Nombre', 'contacto' => 'Teléfono o correo', 'entidad' => 'Entidad', 'personas' => 'Personas', 'tema' => 'Tema', 'mensaje' => 'Mensaje'] as $k => $t) if ($d[$k] !== '') $txt .= "$t: {$d[$k]}\n";
$cab = "From: AcademiAmable <no-responder@academiamable.es>\r\nContent-Type: text/plain; charset=UTF-8\r\n";
if (filter_var($d['contacto'], FILTER_VALIDATE_EMAIL)) $cab .= "Reply-To: {$d['contacto']}\r\n";
@mail(DESTINO, '=?UTF-8?B?' . base64_encode('AcademiAmable: ' . ($d['motivo'] ?: 'mensaje') . ' de ' . $d['nombre']) . '?=', $txt, $cab);
salir(200, ['ok' => true]);
