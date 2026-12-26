<?php
// Minimal PHP example for the HTTP 200 login-page failure
// Start: php -S 127.0.0.1:8080 examples/php/server.php

$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);

if ($path === '/health') {
    http_response_code(200);
    header('Content-Type: application/json');
    echo json_encode(['status' => 'healthy']);
} elseif ($path === '/products') {
    http_response_code(200);
    header('Content-Type: application/json');
    echo json_encode(['products' => [['id' => 1, 'name' => 'Sample Product']]]);
} elseif ($path === '/login') {
    http_response_code(200);
    header('Content-Type: text/html');
    echo '<!DOCTYPE html><html><head><title>Sign In</title></head><body><h1>Please Sign In</h1></body></html>';
} else {
    http_response_code(404);
    header('Content-Type: application/json');
    echo json_encode(['error' => 'Not Found']);
}
