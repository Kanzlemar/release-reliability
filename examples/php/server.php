<?php
// Usage: php -S 127.0.0.1:8080 examples/php/server.php
$path = $_SERVER['REQUEST_URI'];
if ($path === '/health') {
    http_response_code(200);
    echo 'OK';
} elseif ($path === '/products') {
    header('Content-Type: application/json');
    echo json_encode(['products' => ['item1', 'item2']]);
} elseif ($path === '/login') {
    http_response_code(200);
    echo '<html><body><h1>Sign In</h1></body></html>';
} else {
    http_response_code(404);
}