"""Check published Hebe line positions; does not fit or download spectra."""

from decimal import Decimal

REDSHIFT = Decimal("10.5862")
LINES_ANGSTROM = {"He II": 1640, "H-gamma": 4342}


def observed_microns(rest_angstrom: int, redshift: Decimal) -> Decimal:
    return Decimal(rest_angstrom) * (1 + redshift) / 10_000


if __name__ == "__main__":
    for line, rest in LINES_ANGSTROM.items():
        print(f"{line:7} {observed_microns(rest, REDSHIFT):.5f} um")
