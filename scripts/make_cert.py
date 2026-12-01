"""Generate a self-signed TLS certificate (`server.crt` + `server.key`) for local HTTPS (TLS 1.3)."""

from __future__ import annotations

import argparse
import ipaddress
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable, Optional


def make_cert(cert_dir: Path | str, hosts: Optional[Iterable[str]] = None) -> tuple[Path, Path]:
    """Create `server.crt` and `server.key` in `cert_dir` if absent; reuse existing pair otherwise."""
    out_dir = Path(cert_dir)
    crt_path = out_dir / "server.crt"
    key_path = out_dir / "server.key"
    if crt_path.exists() and key_path.exists():
        return crt_path, key_path

    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID

    out_dir.mkdir(parents=True, exist_ok=True)
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

    san_entries: list[x509.GeneralName] = []
    seen: set[str] = set()
    for raw in ["localhost", "127.0.0.1", "::1", *(hosts or [])]:
        h = (raw or "").strip()
        if not h or h in seen:
            continue
        seen.add(h)
        try:
            san_entries.append(x509.IPAddress(ipaddress.ip_address(h)))
        except ValueError:
            san_entries.append(x509.DNSName(h))

    subject = issuer = x509.Name([
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Hospital Copilot (HackCure)"),
        x509.NameAttribute(NameOID.COMMON_NAME, "localhost"),
    ])
    now = datetime.now(timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(issuer)
        .public_key(private_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))
        .not_valid_after(now + timedelta(days=825))
        .add_extension(x509.SubjectAlternativeName(san_entries), critical=False)
        .add_extension(x509.BasicConstraints(ca=True, path_length=0), critical=True)
        .add_extension(
            x509.KeyUsage(
                digital_signature=True,
                content_commitment=False,
                key_encipherment=True,
                data_encipherment=False,
                key_agreement=False,
                key_cert_sign=True,
                crl_sign=False,
                encipher_only=False,
                decipher_only=False,
            ),
            critical=True,
        )
        .add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False)
        .add_extension(x509.SubjectKeyIdentifier.from_public_key(private_key.public_key()), critical=False)
        .sign(private_key, hashes.SHA256())
    )

    key_path.write_bytes(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        )
    )
    crt_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    return crt_path, key_path


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description="Generate a self-signed TLS certificate for Hospital Copilot")
    ap.add_argument("--dir", default=str(root / "dashboard" / "certs"), help="Output certificate directory")
    ap.add_argument("--host", action="append", default=[], help="Additional SAN hostname or IP (repeatable)")
    args = ap.parse_args()
    crt, key = make_cert(Path(args.dir), args.host)
    print(f"Certificate ready: {crt} / {key}")


if __name__ == "__main__":
    main()
