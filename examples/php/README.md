# PHP HTTP 200 Login Failure Example

This fixture demonstrates an API client receiving an HTML login page with a 200 OK status.

## Usage

1. Start the server:
   ```bash
   php -S 127.0.0.1:8080 examples/php/server.php
   ```

2. Run the release check (Expect exit code 0 for /products):
   ```bash
   python3 release_check.py --port 8080 --ready /health --work /products --require-key products
   ```

3. Run the release check (Expect exit code 1 for /login):
   ```bash
   python3 release_check.py --port 8080 --ready /health --work /login --require-key products
   ```

4. Stop the server with `Ctrl+C`.
