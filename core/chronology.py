"""
Cosmic Chronology System (CCS)

Core chronological calculations.

Reference epoch:
J2000.0 = 2000-01-01 12:00:00 TT

This module calculates elapsed time from the reference epoch.
"""

from datetime import datetime

# CCS reference epoch in Terrestrial Time (TT)
J2000_EPOCH_TT = datetime(2000, 1, 1, 12, 0, 0)

# Nominal length of one Julian day in SI seconds
SECONDS_PER_DAY = 86400


def elapsed_days_from_j2000(timestamp_tt: datetime) -> float:
    """
    Calculate elapsed Julian days since J2000.0.

    The input must be a datetime expressed in TT.
    Time-scale conversion is handled separately.
    """

    if not isinstance(timestamp_tt, datetime):
        raise TypeError("timestamp_tt must be a datetime object")

    if timestamp_tt.utcoffset() is not None:
        raise ValueError(
            "timestamp_tt must be a naive datetime representing TT"
        )

    elapsed = timestamp_tt - J2000_EPOCH_TT

    return elapsed.total_seconds() / SECONDS_PER_DAY


