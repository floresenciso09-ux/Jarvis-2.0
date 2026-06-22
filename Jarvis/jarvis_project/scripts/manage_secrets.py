"""Utility to manage encrypted `.env` files using Fernet.

Usage:
    python manage_secrets.py genkey --out secret.key
    python manage_secrets.py encrypt --key secret.key --in .env --out .env.enc
    python manage_secrets.py decrypt --key secret.key --in .env.enc --out .env
"""
import argparse
from config.secrets import generate_key, save_key, load_key, encrypt_file, decrypt_file


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd")

    gen = sub.add_parser("genkey")
    gen.add_argument("--out", default="secret.key")

    enc = sub.add_parser("encrypt")
    enc.add_argument("--key", required=True)
    enc.add_argument("--in", dest="infile", required=True)
    enc.add_argument("--out", dest="outfile", required=True)

    dec = sub.add_parser("decrypt")
    dec.add_argument("--key", required=True)
    dec.add_argument("--in", dest="infile", required=True)
    dec.add_argument("--out", dest="outfile", required=True)

    args = p.parse_args()
    if args.cmd == "genkey":
        k = generate_key()
        save_key(args.out, k)
        print(f"Key written to {args.out}")
    elif args.cmd == "encrypt":
        k = load_key(args.key)
        encrypt_file(args.infile, args.outfile, k)
        print(f"Encrypted {args.infile} -> {args.outfile}")
    elif args.cmd == "decrypt":
        k = load_key(args.key)
        decrypt_file(args.infile, args.outfile, k)
        print(f"Decrypted {args.infile} -> {args.outfile}")
    else:
        p.print_help()


if __name__ == "__main__":
    main()
