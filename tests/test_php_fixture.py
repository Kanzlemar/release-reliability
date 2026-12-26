import unittest
import subprocess
import time
import sys
from pathlib import Path

class TestPhpFixture(unittest.TestCase):
    def test_php_login_failure(self):
        server_path = Path(__file__).resolve().parents[1] / "examples/php/server.php"
        proc = subprocess.Popen(["php", "-S", "127.0.0.1:8081", str(server_path)], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1)
        try:
            cli = Path(__file__).resolve().parents[1] / "release_check.py"
            # Test /products (Success)
            res1 = subprocess.run([sys.executable, str(cli), "--port", "8081", "--ready", "/health", "--work", "/products", "--require-key", "products"], capture_output=True)
            self.assertEqual(res1.returncode, 0)
            # Test /login (Failure due to HTML instead of JSON)
            res2 = subprocess.run([sys.executable, str(cli), "--port", "8081", "--ready", "/health", "--work", "/login", "--require-key", "products"], capture_output=True)
            self.assertEqual(res2.returncode, 1)
        finally:
            proc.terminate()
