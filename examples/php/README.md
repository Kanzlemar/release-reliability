# PHP HTTP 200 Login-Page Failure Example

This minimal PHP fixture demonstrates the case where an API client receives HTTP 200 OK with an HTML sign-in page instead of expected JSON data.

## Running the Example

1. Start the PHP built-in server:
   ```bash
   php -S 127.0.0.1:8080 examples/php/server.php
   ```

2. In another terminal, run `release_check.py` against the routes:

   - Healthy `/health` route (expected exit code `0`):
     ```bash
     python release_check.py --port 8080 --ready /health --work /health
     ```

   - Healthy `/products` route requiring the `products` JSON key (expected exit code `0`):
     ```bash
     python release_check.py --port 8080 --ready /health --work /products --require-key products
     ```

   - The `/login` route returning HTML 200 (expected exit code `1` due to missing key / invalid JSON):
     ```bash
     python release_check.py --port 8080 --ready /health --work /login --require-key products
     ```

3. Stop the PHP server with `Ctrl+C`.
