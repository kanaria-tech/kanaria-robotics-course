# A3 facts (checked 25 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

- Livox Mid-360: 40 m @10%, 70 m @80%, blind 0.1 m, 360x59 deg, 200,000 pts/s, 10 Hz, distance random error <=2 cm (ONE standard deviation, no largest error) @10 m, target 80%, 25 degC; <=3 cm @0.2 m; angle <0.15 deg (1 s), 265 g, 6.5 W, PTPv2/GPS sync, IP67. livoxtech.com/mid-360/specs
- RealSense D435i: active stereo, 0.3-3 m ideal, min ~28 cm, <2% at 2 m, depth 1280x720 to 90 fps, 87x58 deg, global shutter depth / rolling RGB, IMU. realsenseai.com
- LDS-02 (TurtleBot3): 160-8000 mm, 2.3 kHz, accuracy +-10 mm (160-300 mm) and +-3% (300-6000 mm), precision +-5% (6000-8000 mm), 5 Hz class, 131 g, 25,000 lux, life 1000 h. LDS-03 since 2025: .05-12 m, 4 kHz (fixed), 10 Hz and 0.9 deg (footnotes, read 27 Dec 2026: both may vary by product), +-10 mm up to 1 m, +-20 mm beyond, 60,000 lux, 10,000 h. emanual.robotis.com (the page says that this e-Manual will be removed in July and has moved to ROBOTIS Docs)
- u-blox ZED-F9P: RTK 0.01 m + 1 ppm CEP (half of the positions are better than the WHOLE sum: 2 cm at 10 km), convergence <10 s, both depend on atmosphere, baseline, antenna, multipath (product summary UBX-17005151 R17, page 2), up to 20-25 Hz
- GPS smartphone 4.9 m open sky (gps.gov); orbit 20,180 km, 11 h 58
- UWB Qorvo DWM3000: 10 cm; <15 cm 2D, <30 cm 3D; channel 5 (6.5 GHz), 9 (8 GHz)
- BMI088: gyro +-1 deg/s zero offset, 0.014 deg/s/rtHz, TCO .015 deg/s/K; accel zero-g offset 20 mg, noise 160 (x, y) and 190 (z) ug/rtHz; gyro g-sensitivity 0.1 deg/s per g (table 5, typical); 16 bit; ranges 125..2000 deg/s, 3..24 g; bias stability <2 deg/h (Mouser text)
- IMX636 event sensor: 1280x720, <100 us latency at 1000 lux, >120 dB, 25% contrast, up to 1 G events/s, 
- XL430-W250: 12 bit contactless absolute encoder, 4096/rev, TTL half duplex multidrop bus, 9600 bps-4.5 Mbps, 258.5:1
- HC-SR04: 2-400 cm, 15 deg, 40 kHz 8 cycles, 3 mm, >60 ms cycle, us/58 = cm
- EtherCAT: 100 axes every 100 us, 1000 IO in 30 us, distributed clocks << 1 us, 100 Mbit/s, on the fly (ethercat.org)
- PTP: software stamps tens of us, hardware stamps tenths of a us (Oracle Linux docs); NTP ms. The protocol does not decide this alone: chrony also gives NTP packets hardware stamps, directive hwtimestamp (chrony.conf 4.6)
- CAN, 8 data bytes, 11-bit identifier: 135 bits is an upper limit (24 stuff bits); with the fixed bits of the frame at most 23 are possible (A3_part2_model.py, can_stuff_bits)
