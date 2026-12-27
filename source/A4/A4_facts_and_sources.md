# A4 facts (checked 25 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

- XL430-W250-T: stall torque 1.0 Nm @9 V (1.0 A), 1.4 Nm @11.1 V (1.3 A), 1.5 Nm @12 V (1.4 A); no load 47/57/61 rpm; 258.5:1; 57.2 g; cored motor; manual: stall torque = maximum momentary torque, real use closer to the N-T graph. https://emanual.robotis.com/docs/en/dxl/x/xl430-w250/
- MIT Mini Cheetah actuator: B. Katz, thesis 2018, low-cost modular actuator, 12-DoF quadruped, 360 deg backflip. https://dspace.mit.edu/handle/1721.1/118671
- Robotiq 2F-85: opening 85 mm, 20-235 N, 20-150 mm/s, 925 g, payload friction grasp 5 kg; formula W = 2 F mu / SF, SF 2.4, example 130 N, mu 0.3 -> 32.5 N; "a safety factor to be determined by the robot integrator". Robotiq instruction manual for cobots, 23 June 2021, chapter 5 (Specifications), blog.robotiq.com/hubfs/support-files/2F-85_2F-140_General_PDF_20210623.pdf, read 27 Dec 2026. The old address assets.robotiq.com does not exist any more
- Shadow Dexterous Hand E: 24 joints, 20 motors (20 DoF), tendon pairs with force sensors, distal joints coupled, 4.3 kg with forearm, up to 4 kg power grasp. shadowrobot.com ..2025/09/shadow_dexterous_hand_e_technical_specification.pdf
- Harmonic Drive: single stage 50:1 to 320:1 (company page), zero backlash between mating teeth, efficiency up to 90%, three elements, accuracy within one arc-minute. (this page no longer opens; see `harmonicdrive_gears` and `harmonicdrive_page`)
- Hydraulic Atlas retired, electric Atlas shown 17 April 2024. https://bostondynamics.com/blog/electric-new-era-for-atlas/

## Added at the end
- MIT Mini Cheetah actuator (B. Katz, thesis 2018, dspace.mit.edu/handle/1721.1/118671): 6:1 single planetary stage, 480 g, peak 17 Nm, continuous 6.9 Nm, 40 rad/s at 24 V, current loop 40 kHz, motor from the drone market, robot did a 360 degree backflip
- Nabtesco cycloidal gears (nabtesco.de/en/technology/cycloidal-gears): hysteresis loss < 1 arcmin, up to 500 % of rated torque in emergency stops, 30:1 to > 300:1
- Festo fluidic muscle DMSP (ftp.festo.com .../2018/EN/DMSP_EN.PDF): size 20: 1500 N at 6 bar, shortening at most 25 %
- Franka Hand data sheet found but not read: no numbers used

## Part 1, revision of 26 Dec 2026 (full references: `lib/references.d/`)
- Strain wave gear: the maker's page (harmonicdrive.de, reference `harmonicdrive_gears`) gives 30:1 to 160:1 in one stage. The older line above (50:1 to 320:1, up to 90 %) is no longer used in part 1. Efficiencies come from `garcia2020`.
- Heat: the insulation ages, it does not melt at the limit. 10 °C more halve its life (`medinger2000`), limit 125 °C (`maxon_ec60`).
- Real motor for data sheet and Go deeper: maxon EC 60 flat, 24 V, 411678 (`maxon_ec60`). Planetary gears: maxon GP 42 C (`maxon_gp42`).
- MIT Cheetah: one planetary stage of 5.8:1 (page of the MIT Biomimetics lab). The ratio 6:1 of the Mini Cheetah and the 40 kHz current loop come only from the thesis, which could not be read; part 1 does not use them.
- All numbers of the delivery robot: `A4_part1_numbers.py`.

## Part 1, second audit, 27 Dec 2026
- Strain wave gear, difference of the teeth: the patent (US 2,906,143, C. W. Musser, 29 September 1959, reference `musser1959`, text read at Google Patents) says that the difference "should be equal to or a multiple of the number of places at which the strain gear is deflected". For the oval with two lobes it names two. A larger multiple is possible, but "many of the advantages of strain wave gearing are sacrificed".
- Effective current: it gives only the average temperature. 10 A for 2 s and 11 s of rest are 3.9 A effective, and the winding reaches 142 °C. So the lecture gives no share of the time constant as a safe limit any more. Quick upper limit for the hottest moment: average temperature + heat of one cycle / C (tested in `A4_part1_numbers.py` with 300 cycles made by chance).
- Reserve of voltage: always with 21 V, the almost empty battery of seven lithium cells. Reserves and allowed values are rounded down, needed values up.
- Exercise: the map shows the measured speed on the ramp beside each green dot. A run that arrives is not always inside the calculated window (26 to 42 for 1 m/s on an endless ramp).
