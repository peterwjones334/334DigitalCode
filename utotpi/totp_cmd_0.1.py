#!/usr/bin/env python3
"""
TOTP Generator Script

Generates Time-based One-Time Passwords (TOTP) from a shared Base32-encoded secret.
Usage:
    echo BASE32_SECRET | python3 totp.py [time_step] [digits] [digest]
Example:
    echo JBSWY3DPEHPK3PXP | python3 totp.py 30 6 sha1
"""

import base64
import hmac
import hashlib
import struct
import sys
import time


def hotp(key, counter, digits=6, digest='sha1'):
    """
    HMAC-based One-Time Password algorithm (HOTP)
    """
    try:
        digest_func = getattr(hashlib, digest.lower())
    except AttributeError:
        raise ValueError(f"Unsupported digest algorithm: {digest}")

    # Decode Base32 key (with padding fix)
    try:
        key_bytes = base64.b32decode(key.upper() + '=' * ((8 - len(key)) % 8))
    except base64.binascii.Error as e:
        raise ValueError(f"Invalid Base32 key: {e}")

    # Pack counter as 8-byte big-endian
    counter_bytes = struct.pack('>Q', counter)

    # Generate HMAC
    mac = hmac.new(key_bytes, counter_bytes, digest_func).digest()

    # Dynamic truncation to extract 31-bit code
    offset = mac[-1] & 0x0F
    binary = struct.unpack('>I', mac[offset:offset + 4])[0] & 0x7FFFFFFF

    # Compute final HOTP value
    return str(binary % (10 ** digits)).zfill(digits)


def totp(key, time_step=30, digits=6, digest='sha1'):
    """
    Time-based One-Time Password algorithm (TOTP)
    """
    counter = int(time.time() / time_step)
    return hotp(key, counter, digits, digest)


def main():
    # Parse command-line arguments
    args = sys.argv[1:]
    try:
        time_step = int(args[0]) if len(args) > 0 else 30
        digits = int(args[1]) if len(args) > 1 else 6
        digest = args[2] if len(args) > 2 else 'sha1'
    except (ValueError, IndexError):
        print("Usage: echo BASE32_SECRET | python3 totp.py [time_step] [digits] [digest]")
        sys.exit(1)

    # Read keys from stdin and generate TOTP
    try:
        for line in sys.stdin:
            key = line.strip()
            if key:
                print(totp(key, time_step, digits, digest))
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
