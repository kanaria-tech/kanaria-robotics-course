# E4: facts and where they were read (27 December 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

The entries of the sources are in `lib/references.d/E4.json` and `lib/references.json`. All own numbers are printed by `E4_numbers.py`.

- **Ariane 501** (`ariane1996`): first flight on 4 June 1996. The backup system failed first, the active one 0.05 s later, about 37 s after the start; conversion of a 64-bit number to a 16-bit signed integer; system taken over from Ariane 4; the requirements did not contain the path of Ariane 5; the function had no purpose after the start.
- **Later costs more** (`stecklein2004`, whole paper read): requirements 1, design 3 to 8, building 7 to 16, integration and test 21 to 78, operation 29 to more than 1,500. Three ways of estimation: five spacecraft (operation 29), one aircraft programme with 231 errors (157 to 186), an invented satellite with 24 invented errors (1,615).
- **Field robots** (`carlson2004`): 6 to 20 hours between failures, 13 studies, depends on the definition of a failure.
- **Free computing time** (`nasa_margins`): NASA Goddard, 50% early in a project, 30% at launch, counted as a part of the limit.
- **Hard disks** (`backblaze2026q3`): third quarter 2026, 369,682 disks, 32,898,129 disk days, 1,170 failures, annualised rate 1.30%.
- **Bathtub curve**: limits in `klutke2003`; six curves in `nasa_rcm2008`.
- **FMEA**: method `iec60812-2018`; ordinal marks `bowles2003`; action priority since 2019 `fmea2019` (protected, no table copied).
- **Law** (`eu2024-2847`, Annex I Part II; dates `eu_cra_page`): machine-readable parts list, at least the top-level dependencies; main duties from 11 December 2027, reports since 11 September 2026.
- **Scope of the law**: Article 2 of the regulation: products made available on the EU market whose use includes a data connection to a device or network; medical devices and motor vehicles with laws of their own are excluded. "Made available" means supplied in the course of a commercial activity, in return for payment or free of charge (`eu_cra_summary`, read on 27 December 2026). So "sold in the EU" is too narrow.
- **Touching a robot** (`osha1910_147`): the common sentence of the course, as in A5.7 and E3: arm down on a support, power disconnected, checked; an emergency stop is not enough.
- **Fuses**: no values, as in E8.3. The lecture gives only the largest steady currents of its example, with their assumptions (printed by `E4_numbers.py`). A qualified person chooses fuse and wire.
- **Licences** (`apache2` section 4, `osi_mit`, `osi_bsd3`, `gnu_gplfaq`, `choosealicense_none`): the texts were read on 27 December 2026. No legal advice.
- **USB 3 and 2.4 GHz** (`intel2012usb3`): mouse at 2, 3 and 5 feet; no answer with the receiver above the port with the USB 3 stick, OK with an extension cable on the other side.
- **Test methods** (`nist_responserobots`): 10, 20 or 30 repetitions, usual goal 80% success with 80% confidence.
- **Models**: replacement by age `barlow1960`; beta factor `mosleh1998`; exact bound `clopper1934`; limits of an MTBF `rausand2020`.
- **Dropped from the first version** because no source was found or it was not needed: chip shortage of 2021, "30 cm distance" for USB 3, licence of ROS 2 packages, death rate of children, "only research" as very common.
