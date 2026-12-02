#!/usr/bin/env python3
"""
TOTP Generator using pyotp

Generates Time-based One-Time Passwords from a Base32-encoded shared secret.
Usage:
    echo BASE32_SECRET | python3 totp_pyotp.py [time_step] [digits] [digest]
Example:
    echo JBSWY3DPEHPK3PXP | python3 totp_pyotp.py 30 6 sha1
"""

import sys
import pyotp


def main():
    args = sys.argv[1:]

    try:
        time_step = int(args[0]) if len(args) > 0 else 30
        digits = int(args[1]) if len(args) > 1 else 6
        digest = args[2].lower() if len(args) > 2 else 'sha1'
    except (ValueError, IndexError):
        print("Usage: echo BASE32_SECRET | python3 totp_pyotp.py [time_step] [digits] [digest]")
        sys.exit(1)

    try:
        for line in sys.stdin:
            secret = line.strip()
            if not secret:
                continue

            totp = pyotp.TOTP(secret, interval=time_step, digits=digits, digest=digest)
            print(totp.now())

    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
