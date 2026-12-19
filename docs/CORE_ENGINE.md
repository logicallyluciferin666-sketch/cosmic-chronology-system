# CCS Core Chronology Engine

## 1. Purpose

The core chronology engine provides the initial mathematical foundation for the Cosmic Chronology System (CCS).

Its first function calculates elapsed Julian days from the J2000.0 reference epoch using datetime values representing Terrestrial Time (TT).

## 2. Reference Epoch

CCS uses the following reference epoch:

- Epoch: J2000.0
- Date: 2000-01-01
- Time: 12:00:00 TT
- Julian Date: 2451545.0 TT

This is an astronomical reference epoch, not the beginning of the universe or midnight in UTC.

## 3. Calculation

The engine calculates elapsed days using:

    elapsed_days = (timestamp_tt - J2000_EPOCH_TT) / 86400

Where:

- `timestamp_tt` is the input datetime representing TT.
- `J2000_EPOCH_TT` is the reference epoch.
- `86400` is the nominal number of SI seconds in one Julian day.

Negative results represent dates before the reference epoch. Positive results represent dates after it.

## 4. Time Representation

Python's standard `datetime` object does not independently identify astronomical time scales such as TT, TAI, or UTC.

The current implementation therefore uses a convention:

- Input datetimes must be timezone-naive.
- A naive datetime is interpreted as representing TT.
- Timezone-aware datetimes are rejected.
- Conversion between UTC, TAI, and TT is not yet implemented.

The engine cannot independently verify that an input actually represents TT.

## 5. Precision and Limitations

The current implementation uses Python's datetime arithmetic and floating-point output.

Python datetime supports microsecond-level resolution.

The engine currently:

- Calculates elapsed time from J2000.0.
- Supports dates before and after the reference epoch.
- Rejects non-datetime input.
- Rejects timezone-aware datetime input.
- Does not perform time-scale conversion.
- Does not calculate astronomical cycles.
- Does not establish an official international time standard.

Calculation precision should not be confused with the accuracy of the source timestamp.

## 6. Testing

The automated test suite currently verifies:

- Zero elapsed days at the reference epoch.
- One and two Julian days.
- Half a Julian day.
- Dates before J2000.0.
- Invalid text input.
- Rejection of timezone-aware input.
- Half-second precision.

Tests are run with:

    python -m unittest discover -s tests -v

## 7. Future Development

Planned extensions include:

1. Time-scale conversion and validation.
2. Historical UTC and leap-second handling.
3. TAI and TT integration.
4. Astronomical cycle calculations.
5. Independent scientific verification.

Each extension must document its assumptions, data sources, precision, and limitations.
