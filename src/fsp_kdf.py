"""
FSP-KDF v2 - Reference Key Derivation Function
Standard library only (Python 3.8+).
"""
import math
import struct
import hashlib

TAG = b"FSP-KDF-v2\x00"


def phi(p: int, C: float) -> float:
    """Angle at integer p with phase shift C."""
    gamma_val = math.factorial(p - 1)
    return math.pi * (gamma_val + 1) / p + C


def coordinates(p: int, C: float):
    """4D coordinates (y, z, w, v) satisfying y + z + w = -sech(p)."""
    ang = phi(p, C)
    s, c = math.sin(ang), math.cos(ang)
    ch = math.cosh(p)
    y = -(s ** 4) / ch
    z = -(c ** 4) / ch
    w = -(2.0 * s * s * c * c) / ch
    v = -(s * c) / ch
    return y, z, w, v


def f64(x: float) -> bytes:
    """Big-endian IEEE-754 double (8 bytes)."""
    return struct.pack(">d", float(x))


def key_material(p: int, C: float) -> bytes:
    """Canonical key material: TAG || f64(C) || f64(y,z,w,v)."""
    y, z, w, v = coordinates(p, C)
    return TAG + f64(C) + f64(y) + f64(z) + f64(w) + f64(v)


def derive_key(p: int, C: float, salt: bytes,
               iterations: int = 500_000, dklen: int = 32) -> bytes:
    """Derive a key using PBKDF2-HMAC-SHA256 over canonical material."""
    return hashlib.pbkdf2_hmac("sha256", key_material(p, C), salt,
                               iterations, dklen)
