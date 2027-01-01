# CCS Time Scales and Their Relationships

**Document:** `docs/TIME_SCALES.md`  
**Status:** Research draft 0.2 (reconstructed from the reviewed draft and research notes)  
**Prepared:** 2026-12-31  
**Project:** Cosmic Chronology System (CCS)

> This document is a CCS research and development reference. It is not an official international time standard, does not redefine time, and does not replace the authoritative publications of the BIPM, IERS, IAU, NIST, or other standards bodies.

## 1. Purpose and scope

CCS must distinguish the time scales used to realize atomic time, civil time, terrestrial rotation, and astronomical reference systems. A timestamp is not scientifically interpretable unless its time scale, epoch, representation, and relevant uncertainty are known.

This document records the principal relationships and data requirements for the first CCS time-scale layer. It also records unresolved policy and implementation questions. It does not prescribe a complete conversion algorithm or claim that all historical and future UTC intervals are already supported by the CCS software.

The central design principle is to preserve the identity and provenance of each time scale rather than treating all date-time values as interchangeable.

## 2. International Atomic Time (TAI)

International Atomic Time (TAI) is a continuous atomic time scale calculated by the Bureau International des Poids et Mesures (BIPM) from data supplied by timing laboratories and their clocks.

Important distinctions:

- TAI is a computed international reference time scale, not the reading of one individual atomic clock.
- Laboratories maintain local realizations such as UTC(k). These are related to, but are not identical by definition to, international TAI.
- TAI is continuous; it does not insert leap seconds.
- The SI second is the unit used for its rate. The realization of TAI and the uncertainty of its relationship to laboratory realizations are metrological matters.

CCS should retain the distinction between TAI, UTC(k), and UTC in its data model and documentation.

## 3. Coordinated Universal Time (UTC)

UTC is the internationally coordinated civil time scale. Its historical relationship to atomic time has changed.

### 3.1 Historical UTC before 1972

The UTC system used from 1961 through 1971 was not simply the modern leap-second system with a different starting offset. It included changes to the rate of UTC relative to atomic time and discrete time steps, including fractional-second adjustments.

Consequently, a single integer-valued TAI−UTC offset is not sufficient to represent every interval in this period. Historical conversion requires authoritative records of the applicable frequency offsets, steps, reference epochs, and validity intervals.

The final transition into the modern UTC system included a step of −0.1077580 seconds. Historical BIH records document this transition and the preceding adjustments. CCS must model these records as interval-based historical data, not infer them from the modern leap-second table.

### 3.2 Modern UTC from 1972

The modern UTC system began on 1972-01-01. At that transition, TAI−UTC was set to 10 seconds. Since then, UTC has been kept close to UT1 by inserting integral leap seconds when announced by the responsible international authorities.

A positive leap second is represented in UTC as the additional label `23:59:60` at the end of the designated UTC day. Software must not assume that every civil day contains exactly 86,400 UTC seconds.

As documented by IERS Bulletin C 72, dated 2026-07-06:

- No leap second was announced for the end of December 2026.
- UTC−TAI was −37 seconds from 2017-01-01 until further notice.

These are dated facts, not timeless constants. CCS must use versioned authoritative data rather than hard-code the current offset as a permanent rule.

### 3.3 UTC policy change effective in 2027

The 2026 General Conference on Weights and Measures adopted Resolution 5 concerning the future of UTC. The resolution provides for a continuous UTC system effective 2027-05-20 and allows the magnitude of UT1−UTC to reach up to 3,600 seconds.

This is a policy change to the permitted relationship between UTC and Earth-rotation time. It does **not** make UTC and UT1 the same time scale.

The resolution establishes the policy direction and effective date. CCS must not invent operational details that are not established by the authoritative implementation instructions. In particular, this document does not assume a post-transition TAI−UTC value, a particular realization procedure, or a software conversion rule beyond what the relevant authorities publish.

Before implementing post-transition UTC conversion, CCS must identify and archive the applicable official specifications, data products, and transition guidance.

### 3.4 Separate radio time-signal considerations

International arrangements for legacy radio time signals and dissemination systems are related to, but distinct from, the definition and implementation of UTC. ITU Resolution 655 (Rev. WRC-23) provides for a transition period for disseminating the increased UT1−UTC difference through radiocommunication systems until 2035, but no later than 2040, where existing equipment cannot be replaced earlier.

This is a dissemination-system transition, not a postponement of the BIPM UTC policy effective date of 2027-05-20. CCS must not confuse these separate timelines. Any support for a particular signal format must be documented as a separate dissemination interface.

## 4. Terrestrial Time (TT)

Terrestrial Time (TT) is a time scale used for geocentric astronomical applications. It is a coordinate time scale, not a civil time zone.

The defining origin condition is:

`TT - TAI = 32.184 s`

This difference is exact at the reference epoch 1977-01-01 00:00:00 TAI at the geocentre. It is an epoch condition, not a basis for treating every practical realization of TAI as an error-free TT series obtained by adding a constant to an arbitrary timestamp. The BIPM describes TAI as a realization of TT; the practical realization and its uncertainty must still be considered.

TT(BIPM) is an independent, retrospective realization of TT produced by the BIPM using additional frequency-standard evaluations. It is intended for scientific applications requiring high long-term stability and accuracy. It is not a different definition of TT and should not be confused with simply adding 32.184 seconds to an arbitrary local clock reading.

For CCS:

- Store the declared time scale with each input and result.
- Record whether a value is conventional TT, a named realization such as TT(BIPM), or an approximation.
- Do not claim that a Python `datetime` object intrinsically carries TT semantics.
- Document the realization, epoch, data source, and uncertainty when a result depends on a practical realization.

## 5. Universal Time (UT1) and Earth orientation

UT1 is a time scale related to the rotation angle of the Earth. Because Earth's rotation is not perfectly uniform, UT1 does not advance at a perfectly uniform rate relative to atomic time.

The difference UT1−UTC is monitored and published through the International Earth Rotation and Reference Systems Service (IERS), along with other Earth-orientation parameters (EOP).

EOP products can include values such as:

- UT1−UTC or related UT1−TAI quantities;
- polar motion coordinates;
- celestial pole offsets and other parameters, depending on the product and series.

CCS must use the appropriate IERS product for the calculation being performed and retain the product identity, release or issue date, validity interval, units, conventions, and uncertainty information.

### 5.1 DUT1 is not the full UT1−UTC data product

DUT1 denotes the UT1−UTC quantity disseminated for time-signal users. IERS Bulletin D specifies this dissemination at a precision of ±0.1 seconds. It is useful for practical time dissemination, but it is not a substitute for the higher-precision Earth-orientation data used in scientific calculations.

CCS must not treat a Bulletin D DUT1 value as if it were a full-precision IERS Earth-orientation value. The data product and its stated precision must be explicit.

## 6. Core relationships

The following relationships are useful, provided the relevant time scales and epochs are explicit:

- At the defining reference epoch, TT - TAI = 32.184 s exactly. Practical calculations must identify the time-scale realization and its limitations.
- For modern UTC intervals, TAI−UTC is obtained from the applicable authoritative UTC history and leap-second data.
- UT1−UTC is obtained from the applicable IERS Earth-orientation data, not inferred from a fixed offset.
- For any interval, conversion must use the correct historical or future policy regime.

A useful conceptual relationship is:

`UT1 = UTC + (UT1 - UTC)`

This is an expression of the relationship, not a claim that UT1−UTC is constant or that UTC and UT1 are interchangeable.

For CCS calculations, a conversion chain must state each intermediate scale. A result should never silently pass through an unspecified local time zone or assume that a naive date-time value is UTC, TAI, or TT without an explicit documented convention.

## 7. J2000.0 and the current CCS engine

The current CCS engine uses the J2000.0 reference epoch:

- J2000.0 = 2000-01-01 12:00:00 TT
- Julian Date at the reference epoch = 2451545.0 TT
- One nominal Julian day = 86,400 SI seconds

The current function `elapsed_days_from_j2000` calculates elapsed days from a Python `datetime` value interpreted by convention as TT.

Python's standard `datetime` type does not intrinsically identify a time scale. The current engine therefore uses a naive `datetime` as a documented TT input convention and rejects timezone-aware values to avoid silently mixing civil time-zone semantics with TT.

This is a limited first calculation layer. It does not yet:

- convert UTC, TAI, TT, or UT1;
- validate that an input timestamp is truly TT;
- represent leap-second labels such as 23:59:60;
- model the pre-1972 UTC rate adjustments;
- apply IERS Earth-orientation data;
- propagate input or model uncertainty.

The engine's numeric output resolution must not be mistaken for the accuracy of the input timestamp or the accuracy of a time-scale realization.

## 8. Precision, accuracy, resolution, and uncertainty

CCS documentation and code must use metrological terms carefully.

- **Measurement precision** concerns the closeness of agreement among repeated measurements under specified conditions. It is not synonymous with accuracy.
- **Measurement accuracy** concerns the closeness of agreement between a measured value and a true quantity value. Accuracy is a qualitative concept and is not itself a numerical uncertainty.
- **Measurement uncertainty** is a non-negative parameter characterizing the dispersion of quantity values attributed to a measurand, based on the information used.
- **Numerical resolution** describes the smallest change represented or distinguishable by a digital representation or calculation. It does not establish measurement accuracy.

A floating-point result with many decimal places does not imply that the source timestamp is known to that precision.

When CCS combines data from multiple sources, it must document uncertainty contributions, correlations where relevant, assumptions, and the method used to propagate uncertainty. It must not combine uncertainty values as if they were independent unless independence is justified.

Terminology should follow the International Vocabulary of Metrology (VIM) and relevant BIPM/JCGM guidance.

## 9. Historical and future data requirements

A reliable CCS conversion layer will require versioned, traceable source data.

### 9.1 Historical UTC data

For 1961–1971, preserve the historical UTC frequency offsets and discrete steps, with their reference epochs and validity intervals. Preserve original source documents or stable references, transcription notes, units, and independent checks.

For 1972 onward, preserve the leap-second history and the authoritative TAI−UTC relationship applicable to each interval.

### 9.2 Earth-orientation data

For UT1-related calculations, preserve the relevant IERS EOP series and identify whether values are observed, rapid, predicted, or final. Record interpolation and extrapolation methods as explicit algorithm choices.

### 9.3 Future UTC policy and data

For the 2027 transition and later periods, CCS must wait for and follow authoritative operational specifications. Do not extrapolate future offsets or infer implementation details from policy statements alone.

### 9.4 Data provenance and integrity

Every imported dataset should record, as applicable:

- issuing organization and product name;
- original URL or publication identifier;
- publication, retrieval, and version dates;
- covered time interval and validity conventions;
- units, sign conventions, reference system, and time scale;
- checksum or other integrity evidence where available;
- transformation, parsing, and correction history;
- known limitations and uncertainty.

Raw source data should be preserved separately from normalized or transformed data so results can be reproduced and audited.

## 10. Proposed CCS implementation principles

The following are proposed engineering principles, not international standards.

Proposed implementation order, reflecting the staged strategy recorded in CCS Issue #1:

1. Implement modern UTC behavior from 1972 onward, including the authoritative historical leap-second record.
2. Expand support to the 1961–1971 UTC frequency adjustments and fractional-second steps after the source records have been transcribed and independently verified.
3. Handle the continuous UTC policy effective 2027-05-20 only after the relevant operational specifications and authoritative data products are available.
4. Research appropriate time scales and source data for chronology preceding the introduction of UTC in 1961 as a separate historical layer.

1. **Explicit scale identity:** Every time value must identify its time scale or clearly state that it is unresolved.
2. **No silent conversion:** Conversion functions must declare source and target scales and fail clearly when required data are unavailable.
3. **Historical regime awareness:** UTC conversion must distinguish the pre-1972 system, the modern post-1972 system, and the 2027 policy transition.
4. **Versioned source data:** Conversion results must be traceable to exact data releases and validity intervals.
5. **Uncertainty-aware outputs:** Where source uncertainty is available and relevant, preserve it rather than discarding it.
6. **Reproducibility:** Given the same software version, source data, parameters, and inputs, a calculation should be reproducible.
7. **Separation of layers:** Keep time-scale definitions, source-data ingestion, conversion algorithms, astronomical models, and user-facing representations logically distinct.
8. **Fail visibly:** Missing, conflicting, expired, or unsupported data must produce an explicit error or qualified result, never a fabricated conversion.

## 11. Open research and implementation questions

The following questions remain open and must be resolved through authoritative research before implementation:

- What complete operational specifications and realization procedures apply to UTC from 2027-05-20?
- What authoritative data products will provide the post-transition relationships needed by CCS?
- How should the 1961–1971 UTC history be encoded, independently checked, and tested at every interval boundary?
- Which TT realization is appropriate for each intended CCS use case, and how should its uncertainty be represented?
- Which IERS EOP series should be used for historical, near-real-time, and predictive calculations?
- Which interpolation methods are scientifically appropriate for each EOP parameter and application?
- How should uncertainty and correlations be represented across time-scale conversion chains?
- Which external services and software libraries will support the post-2027 policy, and how will CCS verify their behavior?

These are research questions, not assumptions to be filled with guessed constants.

## 12. Authoritative references

The following primary sources informed this draft. CCS should retain dated copies or stable identifiers for the exact editions used during implementation.

1. **BIPM, 27th General Conference on Weights and Measures, Resolution 5 (2026), “On the use and future development of UTC.”**  
   https://www.bipm.org/en/cgpm-2026/resolution-5

2. **Bureau International de l'Heure (BIH), Annual Report 1973.** Historical UTC adjustments and transition records.  
   https://webtai.bipm.org/ftp/pub/tai/annual-reports/bih-annual-report/BIH_1973.pdf

3. **BIPM, Annual Report 1989.** Historical account of the UTC transition and final 1972 step.  
   https://webtai.bipm.org/ftp/pub/tai/annual-reports/bipm-annual-report/annual_report_1989.pdf

4. **IERS, Bulletin C 72 (2026-07-06).** Leap-second announcement and UTC−TAI status applicable at the time of publication.  
   https://datacenter.iers.org/data/html/bulletinc-072.html

5. **BIPM, Time Department: UTC.**  
   https://www.bipm.org/en/time-department/utc

6. **BIPM, Time Department: Terrestrial Time (TT).**  
   https://www.bipm.org/en/time-department/tt

7. **IERS, Time and Earth-orientation services.**  
   https://www.iers.org/iers/en/dataproducts/tools/webservices/webservice-time

8. **ITU, Resolution 655 (Rev. WRC-23).** Relevant to certain legacy time-signal dissemination arrangements; separate from the UTC definition and policy.  
   https://www.itu.int/en/ITU-R/terrestrial/fmd/Documents/WRC_23_Resolutions/E/RES_655%28REV.WRC-23%29-E.pdf

9. **JCGM, International Vocabulary of Metrology (VIM) and related publications.**  
   https://www.bipm.org/en/committees/jc/jcgm/publications

10. **BIPM, CCTF Recommendation 3 (2017), on the realization of TAI and its relationship to TT.**  
    https://www.bipm.org/en/committees/cc/cctf/21-2017/resolution-3

11. **IERS, Bulletin D product metadata, DUT1 dissemination precision.**  
    https://datacenter.iers.org/productMetadata.php?id=17

## 13. Document status and limitations

This is a reconstructed research draft based on the reviewed Draft 0.2 decisions and the primary-source research recorded for CCS Issue #1. It is intended to establish a transparent research baseline for review and future implementation.

It does not establish an official CCS time standard, complete all time-scale conversion rules, or certify compatibility with future UTC implementations. All policy-sensitive and data-sensitive claims must be rechecked against current authoritative publications before software implementation.

Changes to this document should preserve source provenance, explain scientific or technical reasoning, and be reviewed independently before adoption into the CCS main branch.
