<?php
$uri = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
if ($uri === '/health') {
    echo json_encode(['status' => 'ok']);
} elseif ($uri === '/products') {
    header('Content-Type: application/json');
    echo json_encode(['products' => ['item1', 'item2']]);
} elseif ($uri === '/login') {
    echo '<html><body><h1>Sign In</h1></body></html>';
} else {
    http_response_code(404);
}
