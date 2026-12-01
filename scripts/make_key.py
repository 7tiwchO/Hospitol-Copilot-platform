"""Generate V3 cryptographic keys (`EDGE_HMAC_KEY`, `DATA_ENCRYPTION_KEY`) and optionally write to `.env`."""

from __future__ import annotations

import argparse
import base64
import os
import secrets
from pathlib import Path


def new_keys() -> dict[str, str]:
    """Return fresh random 256-bit keys for IoT frame HMAC and AES-256-GCM database encryption."""
    return {
        "EDGE_HMAC_KEY": secrets.token_hex(32),
        "DATA_ENCRYPTION_KEY": base64.urlsafe_b64encode(os.urandom(32)).decode("ascii"),
    }


def write_env(env_path: Path, keys: dict[str, str]) -> list[str]:
    """Populate empty or missing keys in `env_path` without overwriting existing non-empty values."""
    lines = env_path.read_text(encoding="utf-8").splitlines() if env_path.exists() else []
    written: list[str] = []
    remaining = dict(keys)
    out: list[str] = []

    for line in lines:
        stripped = line.strip()
        replaced = False
        if stripped and not stripped.startswith("#") and "=" in line:
            k, _, v = line.partition("=")
            key_name = k.strip()
            if key_name in remaining:
                if v.strip() == "":
                    out.append(f"{key_name}={remaining.pop(key_name)}")
                    written.append(key_name)
                else:
                    remaining.pop(key_name)
                    out.append(line)
                replaced = True
        if not replaced:
            out.append(line)

    for k, v in remaining.items():
        out.append(f"{k}={v}")
        written.append(k)

    env_path.write_text("\n".join(out) + ("\n" if out else ""), encoding="utf-8")
    return written


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description="Generate EDGE_HMAC_KEY and DATA_ENCRYPTION_KEY")
    ap.add_argument("--write", action="store_true", help="Write missing/empty keys into .env")
    ap.add_argument("--env", default=str(root / ".env"), help="Target .env file path")
    args = ap.parse_args()

    keys = new_keys()
    if args.write:
        env_path = Path(args.env)
        if not env_path.exists() and (root / ".env.example").exists():
            env_path.write_text((root / ".env.example").read_text(encoding="utf-8"), encoding="utf-8")
        added = write_env(env_path, keys)
        print(f"Updated {env_path}: {', '.join(added) if added else 'no empty keys to update'}")
    else:
        for k, v in keys.items():
            print(f"{k}={v}")


if __name__ == "__main__":
    main()
