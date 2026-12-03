#!/usr/bin/env python3
"""Tests for the redaction check.

  python3 -m unittest discover -s scripts -p "test_*.py"

Fixtures that must fail are built from pieces at run time, so this file never
holds a whole secret or a whole piece of customer data itself and passes the
check it tests.
"""
from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import redaction  # noqa: E402

ALLOWLIST, ALLOWLIST_ERRORS = redaction.load_allowlist(redaction.ROOT / redaction.ALLOWLIST)

MUST_FAIL = {
    "api-key": [
        "key = " + "sk" + "-ant-" + "a1B2c3D4e5F6g7H8i9J0k1L2",
        "aws " + "AK" + "IA" + "IOSFODNN7EXAMPL3",
    ],
    "token": [
        "token " + "gh" + "p_" + "A1b2C3d4" * 5,
        "slack " + "xo" + "xb-" + "1234567890-abcdefghij",
        "Authorization: Be" + "arer " + "eyJhbGciOiJIUzI1NiJ9.abc123def456",
    ],
    "private-key": ["-----BEGIN RSA " + "PRIVATE KEY-----"],
    "webhook": [
        "https://zeta.webhook." + "office.com/webhookb2/abc@def/IncomingWebhook/123/456",
        "https://prod-12.westus.logic." + "azure.com:443/workflows/abc123/triggers/manual/paths/invoke?sig=xyz",
        "https://hooks." + "slack.com/services/T000/B000/XXXXXXXX",
        "https://discord." + "com/api/webhooks/123456789/abcdefABCDEF",
    ],
    "password": [
        "pass" + "word=Hunter2Sunrise",
        '{"pass' + 'word": "Hunter2Sunrise"}',
    ],
    "email": ["Reach " + "jane.doe" + "@" + "gmail.com" + " for access"],
    "phone": [
        "Call (415) " + "867-" + "5309",
        "Mobile +91 " + "98765 " + "43210",
    ],
    "card": ["Card " + "4012 8888 " + "8888 1881"],
    "ssn": ["SSN " + "123-" + "45-" + "6789"],
    "account": ["Account " + "00123456" + "789012"],
    "aadhaar": [
        "Aadhaar " + "2345 " + "6789 " + "0124",
        "uid=" + "2345" + "6789" + "0124",
    ],
    "pan": ["PAN " + "ABC" + "PE" + "1234F"],
}

MUST_PASS = [
    "Write to " + "pat" + "@" + "example.com" + " or " + "ops" + "@" + "example.org",
    "Call (212) " + "555-" + "0123",
    "Test card " + "4242 4242 " + "4242 4242",
    "Authorization: Bearer <token>",
    "pass" + "word=<password>",
    "pass" + "word=${DB_PASSWORD}",
    "The user enters their password: it never leaves the device.",
    "Version 0.6.2, released 2026-12-03, entries F-025 to F-045.",
    "Card ending •••• 1881, account ending 9012.",
    "Get $100 and earn 3% APY on every dollar.",
    "https://github.com/prithvi-zeta/zero-clutter",
    "Card " + "4012 8888 " + "8888 1881" + "  redaction: allow published Visa test number",
    "Ref " + "2345 " + "6789 " + "0123",
    "Code " + "ABC" + "DE" + "1234F",
]


def scan(line: str) -> list[str]:
    return redaction.scan_text(line, "fixture.md", ALLOWLIST)


class MustFail(unittest.TestCase):
    def test_each_fixture_is_caught_as_its_type(self):
        for kind, lines in MUST_FAIL.items():
            for line in lines:
                with self.subTest(kind=kind, line=line[:12]):
                    found = scan(line)
                    self.assertEqual(len(found), 1, found)
                    self.assertIn(f": {kind} ", found[0])

    def test_inline_allow_without_reason_fails(self):
        line = "Card " + "4012 8888 " + "8888 1881" + "  redaction: " + "allow"
        found = scan(line)
        self.assertEqual(len(found), 1)
        self.assertIn("needs a reason", found[0])

    def test_number_that_fails_verhoeff_is_not_aadhaar(self):
        found = scan("Ref " + "2345 " + "6789 " + "0123")
        self.assertFalse(any(": aadhaar " in f for f in found), found)

    def test_part_of_a_longer_number_is_not_aadhaar(self):
        found = scan("Test card " + "4242 4242 " + "4242 4242")
        self.assertFalse(any(": aadhaar " in f for f in found), found)

    def test_card_that_fails_luhn_is_not_a_card(self):
        found = scan("Ref " + "4012 8888 " + "8888 1882")
        self.assertFalse(any(": card " in f for f in found), found)


class MustPass(unittest.TestCase):
    def test_test_data_and_prose_pass(self):
        for line in MUST_PASS:
            with self.subTest(line=line[:30]):
                self.assertEqual(scan(line), [])


class Output(unittest.TestCase):
    def test_message_has_file_line_type_and_masked_value(self):
        secret = "gh" + "p_" + "A1b2C3d4" * 5
        found = scan("line one\ntoken " + secret)
        self.assertEqual(found, ["fixture.md:2: token ghp_***"])
        self.assertNotIn(secret, found[0])

    def test_mask_keeps_four_characters(self):
        self.assertEqual(redaction.mask("abcdefgh"), "abcd***")


class Allowlist(unittest.TestCase):
    def test_shipped_allowlist_is_valid(self):
        self.assertEqual(ALLOWLIST_ERRORS, [])
        self.assertTrue(ALLOWLIST)

    def test_entry_without_reason_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            tmp = pathlib.Path(folder) / "allowlist.txt"
            tmp.write_text("email .*@corp\\.internal\nnope\n", encoding="utf-8")
            entries, errors = redaction.load_allowlist(tmp)
        self.assertEqual(entries, [])
        self.assertEqual(len(errors), 2)
        self.assertIn("needs a reason", errors[0])

    def test_repo_is_clean(self):
        self.assertEqual(redaction.scan_repo(), [])


if __name__ == "__main__":
    unittest.main()
