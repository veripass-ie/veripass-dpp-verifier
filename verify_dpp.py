#!/usr/bin/env python3
"""Zero-dependency verifier for EU Digital Battery Passports under Regulation (EU) 2023/1542
(Article 77, Article 78(g) cryptographic integrity, Annex XIII, and GS1 Digital Link Release 26.0).
Maintained by Cuandeoro Limited (CRO 813028 · https://veripass.ie/batteries/)."""
import argparse, hashlib, json, re, sys, urllib.parse, urllib.request

AI82_RE = re.compile(r'^[!"%&\'()*+,\-./0-9:;<=>?A-Z_a-z]{1,20}$')
GS1_PATH_RE = re.compile(r"^/01/(\d{14})(?:/10/([^/]+))?(?:/21/([^/]+))?(?:/passport\.json)?/?$")
DEMO_URL = "https://dpp.veripass.ie/01/05391234567892/10/DEMO-2027/passport.json"
DEMO_SHA256 = "e7a6c91bcb18b444ca7ce9c8f5be010912f5dd63e30f88a2ae40955a1d4d4737"


def gtin14_check_digit(body13: str) -> str:
    if len(body13) != 13 or not body13.isdigit():
        raise ValueError("GTIN body must be 13 digits")
    total = sum((3 if i % 2 == 0 else 1) * int(ch) for i, ch in enumerate(body13))
    return str((10 - (total % 10)) % 10)


def validate_gtin14(gtin: str) -> bool:
    return len(gtin) == 14 and gtin.isdigit() and gtin[-1] == gtin14_check_digit(gtin[:13])


def validate_gs1_digital_link(url: str) -> dict:
    parsed = urllib.parse.urlparse(url)
    m = GS1_PATH_RE.match(parsed.path)
    if not m:
        raise ValueError(f"Path does not match GS1 Digital Link /01/{{GTIN-14}}: {parsed.path}")
    gtin, batch, serial = m.group(1), m.group(2), m.group(3)
    if not validate_gtin14(gtin):
        raise ValueError(f"Invalid GTIN-14 Modulo-10 check digit: {gtin}")
    if batch is not None:
        batch = urllib.parse.unquote(batch)
        if not AI82_RE.match(batch):
            raise ValueError(f"Batch AI(10) violates GS1 character set 82: {batch!r}")
    if serial is not None:
        serial = urllib.parse.unquote(serial)
        if not AI82_RE.match(serial):
            raise ValueError(f"Serial AI(21) violates GS1 character set 82: {serial!r}")
    return {"gtin": gtin, "batch": batch, "serial": serial}


def canonical_json_bytes(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def verify_bytes(raw: bytes, expected_sha256: str | None = None) -> dict:
    digest = hashlib.sha256(raw).hexdigest()
    doc = json.loads(raw.decode("utf-8"))
    is_canonical = (canonical_json_bytes(doc) == raw)
    if expected_sha256 and digest.lower() != expected_sha256.lower():
        raise ValueError(f"SHA-256 mismatch: got {digest}, expected {expected_sha256.lower()}")
    fields = doc.get("fields") or {}
    return {
        "sha256": digest,
        "canonical_utf8": is_canonical,
        "gtin": doc.get("gtin"),
        "batch": doc.get("batch"),
        "model_name": doc.get("model_name"),
        "issuer": doc.get("issuer"),
        "published_at": doc.get("published_at"),
        "published_hash": doc.get("published_hash"),
        "public_field_count": len(fields),
    }


def fetch_and_verify(url: str = DEMO_URL, expected_sha256: str | None = None, timeout: int = 15) -> dict:
    gs1 = validate_gs1_digital_link(url)
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "veripass-dpp-verifier/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
    res = verify_bytes(raw, expected_sha256=expected_sha256)
    res["gs1_link"] = gs1
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify GS1 Digital Link & SHA-256 integrity of an EU Battery Passport.")
    ap.add_argument("url", nargs="?", default=DEMO_URL, help="GS1 Digital Link URL (defaults to Veripass DEMO-2027)")
    ap.add_argument("--expect-sha256", default=None, help="Expected SHA-256 hex digest of the public JSON payload")
    args = ap.parse_args(argv)
    exp = args.expect_sha256 or (DEMO_SHA256 if args.url == DEMO_URL else None)
    info = fetch_and_verify(args.url, expected_sha256=exp)
    print(json.dumps(info, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
