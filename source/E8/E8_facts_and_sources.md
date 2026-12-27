# E8 facts and sources (checked 27 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

Details of all references: `lib/references.d/E8.json` ("supports" says what was read). Everything that is not listed here was calculated in `E8_numbers.py` or simulated in Webots (`E8_webots_experiments.py`). Nobody has built Bookworm.

## Planning
- Long final papers (`buehler1994`, study 1, text read): 37 students were asked, the days are averages of the 33 who finished in time for the study: expected 33.9 days, worst case 48.6 days, needed 55.5 days. 11 of 37 (29.7%) were ready in the time that they had said. The paper calls the difference between 48.6 and 55.5 not significant. Factor 55.5 / 33.9 = 1.64; "multiply by 1.6" is our own rule for the course and not a result of the study. The study is about papers, not about robots and not about groups: slides and chapter say so.
- The weeks model (factor with median 1.3, one of ten above 2.3) is our own assumption.
- `kelley1959`: publication data checked with Crossref, text not opened. Used only for the word "critical path".

## Parts and prices (example pages, no advice to buy)
| Part | What the page says | Reference |
| --- | --- | --- |
| Gear motor 12 V with counter | 126 rpm and 46 mA without load, 4.2 kg cm (0.41 N m) and 1.0 A at stall, 99 g | `openimpulse_jga25`, copy of the page at a university |
| The same family | 12.90 US dollars without tax. The sheet itself says "updated 2026-11-11" (opened again on 27 December 2026; other copies with another date can exist) | `seeed_jga25` |
| Gear motor 12 V with counter | 120 rpm, 0.9 A and 4.8 kg cm at stall, 53.95 US dollars | `pololu_4885` |
| Advice of a maker | 25% or less of the stall current for a longer time; stall values are extrapolated | `pololu_25d` |
| Plastic gear motor 6 V | 250 rpm without load, 0.8 kg cm and 1.5 A at stall, for 3 to 6 V, no counter, 2.95 US dollars. A similar motor with a counter exists (6 V, 160 rpm). **The plastic motor of our shop is invented**: it allows 9 V and has a counter | `adafruit_3777`, also `dfrobot_fit0450` |
| Pair of wheels 80 mm | 11.95 US dollars | `pololu_3691` |
| Driver for one motor (two are needed), chip DRV8876 | 4.5 to 37 V, 1.3 A for a long time at room temperature without cooling, 3.5 A for less than a second, signals of 1.8 to 5.5 V, SLEEP is low by default, PMODE low: power on EN and direction on PH, limits the current (about 2 A when SLEEP has 5 V, less in proportion with a lower voltage; at 3.3 V about 1.3 A, our own estimate), 8.15 US dollars | `pololu_4036`, `ti_drv8876` |
| Driver for two motors, chip TB6612FNG | 1 A for each motor, 4.95 US dollars. **Not used any more**: a held motor of our list takes 1.05 A with a full battery, and 1.5 A for a moment when the program brakes hard | page of Pololu, item 713, not cited |
| Pack of three cells with protection board | 9 to 12.6 V, 3 A, 3 Ah | `tiger_pack12v`, `makers_pack12v` (used for our example, not cited) |
| AA cell | 1.5 V, 0.15 to 0.30 ohm when fresh, 23 g | `energizer_e91`, copy at a university |
| Distance sensors | 5 V, 2 cm to 4 m, 5.25 US dollars; 2.6 to 5.5 V, 4 cm to 4 m, 22.95 US dollars | `sparkfun_hcsr04`, `pololu_3415` |
| The same sound sensor, data sheet | more than 60 ms for one measurement cycle | data sheet linked at `sparkfun_hcsr04`, read on 27 December 2026 |
| MicroPython `time_pulse_us` | −1: the pulse did not end in time; −2: the pulse did not begin | `micropython_machine` |
| Microcontroller board | from 5 US dollars; signals fixed at 3.3 V | `pico2_page`, `pico2w_datasheet` |
| Small Linux computers | about 15 US dollars; 67.50 and 77.50 US dollars from 1 October 2026; 350 to 800 mA for the board alone; low voltage is reported below 4.63 V | `rpi_zero2w`, `notebookcheck_pi2026`, `rpi_power` |

The shop of the exercise has rounded prices in euros of our own, near these pages. "4.5 V: the computer starts again" is our round value for the example.

## Safety
- Fume of solder flux with rosin (`hse_indg249`): a common cause of asthma at work; rosin-free solder, ventilation, head out of the fume.
- 3D printers (`ul_3dprint2020`): very small particles, a ventilated room, nobody beside a running printer.
- Lithium packs (`govuk_ebike`, written for bicycles): only the charger of the pack, not while you sleep, no damaged packs. Charging only awake and in the room, never below 0 °C, everybody out when a pack smokes, storing it cool and about half full: the same words as in A5.3 (chapter A5_2), where the sources are. The number 112 for Türkiye and the European Union as there.
- No table of fuses or cable currents, on purpose (handover from E4). A qualified person looks at the electric part.
- Not checked: the rules of single schools and countries for work of people under 18. Slide and chapter say that our rules do not replace them.

## Tests
- Interval for 10 of 10 (74%) after `clopper1934`, rule of three after `hanley1983`. Calculated by us, the same values as in E4.G10.

## Licences and open hardware (an overview, no legal advice)
- `oshwa_definition` (version 1.0), `cern_ohl` (version 2: S, W, P), `choosealicense_cernohl` (texts of P, W and S, version 2, read there on 27 December 2026: all three want the notices and, on a changed design, a note with the date and a short description; S and W want the complete source or the place where it is, open for at least three years; W leaves out parts that only connect to the design), `choosealicense_none` (without a licence the author keeps the rights; laws and platforms know exceptions), `osi_mit`, `osi_bsd3`, `apache2`, `ccby4`: pages read.
- `openbot_site`: body files, parts lists and guides under the MIT licence, telephone as computer. `paull2017`: publication data and abstract.
- `ott2009`: standard book, not opened by us.

## After the course
- `robocup_site`, `robocupjunior` (up to 19 years, rescue also in simulation), `dha2026` (TEKNOFEST has many competitions; the dates change every year, so none is named).

## What we left out, and why
- "A robot costs 3.2 times its price in three years" and "a recording with 1,000 values per second" from the handover of E4: see `work/E8_sorting.md`.
- Statistics about the most frequent faults of student robots: we found no good source, and slide and chapter say that the order of the list means nothing.
- Lifetime of plastic gears: no source. The advice against plastic gears for 2 kg is marked as our judgement.
- Pages that refused a program or did not answer were not used: overlander.co.uk, phoronix.com, batterymart.com, newegg.com, robotis.us, andymark.com, quartzcomponents.com, st.robu.in, the wiki of ohwr.org, and the page of the maker for the AA cell (a copy at a university was read).
