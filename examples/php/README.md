# PHP HTTP 200 Login Failure Example

This fixture demonstrates how an API client might receive a 200 OK status while actually receiving an HTML login page instead of the expected JSON.

## Running the server

1. Start the server:
   ```bash
   php -S 127.0.0.1:8080 examples/php/server.php
   ```
2. In another terminal, run the release check:
   ```bash
   # Expected exit code 0 (Success)
   python3 release_check.py --port 8080 --ready /health --work /products --require-key products

   # Expected exit code 1 (Failure: HTML returned instead of JSON)
   python3 release_check.py --port 8080 --ready /health --work /login --require-key products
   ```
3. Stop the server with `Ctrl+C`.