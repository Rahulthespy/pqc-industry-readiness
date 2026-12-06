import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import tls_pqc_probe as probe


SAMPLE_OUTPUT = """Connection established
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
Negotiated TLS1.3 group: X25519MLKEM768
Verification: OK
Verified peername: example.com
"""


class TlsProbeTests(unittest.TestCase):
    def test_parse_openssl_brief_output(self):
        parsed = probe.parse_output(SAMPLE_OUTPUT)
        self.assertEqual(parsed["protocol_version"], "TLSv1.3")
        self.assertEqual(parsed["negotiated_group"], "X25519MLKEM768")
        self.assertEqual(parsed["certificate_verification"], "OK")
        self.assertEqual(parsed["verified_hostname"], "example.com")

    def test_version_gate(self):
        self.assertTrue(probe.openssl_version_supported("OpenSSL 3.5.0 1 Jan 2026"))
        self.assertTrue(probe.openssl_version_supported("OpenSSL 4.0.0 1 Jan 2027"))
        self.assertFalse(probe.openssl_version_supported("OpenSSL 3.4.1 1 Jan 2026"))
        self.assertFalse(probe.openssl_version_supported("LibreSSL 3.3.6"))

    def test_command_enforces_tls_group_and_authentication(self):
        command = probe.build_command("openssl", "example.com", 443, "X25519MLKEM768")
        self.assertIn("-verify_return_error", command)
        self.assertIn("-verify_hostname", command)
        self.assertIn("-tls1_3", command)
        self.assertNotIn("-keylogfile", command)
        self.assertNotIn("shell=True", command)

    def test_local_cli_integration_with_simulated_openssl(self):
        with tempfile.TemporaryDirectory() as directory:
            fake_openssl = Path(directory) / "openssl"
            output_path = Path(directory) / "evidence.json"
            fake_openssl.write_text(
                "#!/usr/bin/env python3\n"
                "import sys\n"
                "if sys.argv[1:] == ['version']:\n"
                "    print('OpenSSL 3.5.0 simulated test provider')\n"
                "else:\n"
                f"    print({SAMPLE_OUTPUT!r})\n",
                encoding="utf-8",
            )
            fake_openssl.chmod(0o755)
            result = subprocess.run([
                sys.executable,
                str(ROOT / "tools" / "tls_pqc_probe.py"),
                "example.com",
                "--openssl", str(fake_openssl),
                "--output", str(output_path),
            ], capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            evidence = json.loads(output_path.read_text())
            self.assertEqual(evidence["result"], "pass")
            self.assertEqual(evidence["observed_algorithm"], "X25519MLKEM768")
            self.assertNotIn("raw_output", evidence)
            self.assertNotIn("private_key", evidence)

    def test_hostname_validation_rejects_urls(self):
        result = subprocess.run([
            sys.executable,
            str(ROOT / "tools" / "tls_pqc_probe.py"),
            "https://example.com",
        ], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
