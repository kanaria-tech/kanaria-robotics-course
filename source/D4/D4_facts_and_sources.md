# D4 facts (checked 25 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

## Computers
- Jetson Orin family (nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin.md): Orin Nano 8GB / Nano Super kit: 67 TOPS (sparse INT8, claim), 1024-core GPU, 6-core A78AE 1.7 GHz, 8 GB, 102 GB/s, 7-25 W. Orin NX 16GB: 157 TOPS, 16 GB, 102.4 GB/s, 10-40 W. AGX Orin 64GB: 275 TOPS (same as the developer kit), 64 GB, 204.8 GB/s, 15-60 W. The 248 TOPS in the table belong to the AGX Orin Industrial (15-75 W).
- Jetson Thor (…/jetson-thor.md): T5000 2070 TFLOPS FP4 (sparse), 14-core Neoverse-V3AE, 128 GB, 273 GB/s, 40-130 W. T4000 1200 TFLOPS FP4 (sparse), 12-core, 64 GB, 273 GB/s, 40-70 W. -> different units: FP4 sparse vs INT8 sparse: not comparable.
- Raspberry Pi AI HAT+ 2 (raspberrypi.com news, 15 Jan 2026): Hailo-10H, 40 TOPS INT4 (20 TOPS INT8, page of Hailo), 8 GB own RAM, vision about equal to the 26 TOPS AI HAT+. Price $130 in January 2026, $200 on the page of the maker on 26 Dec 2026.
- Raspberry Pi prices rose three times in 2026 because of memory (raspberrypi.com/news/more-memory-driven-price-rises; tomshardware "third price hike of the year"). -> no prices on slides.
- STM32N6 (st.com stm32n6-series): Cortex-M55 800 MHz, Neural-ART NPU 1 GHz, up to 600 GOPS (claim; 288 multiply-and-add per clock x 2 x 1 GHz = 576), 4.2 MB RAM, 3 TOPS per watt (claim). ST model card st_yoloxn d033_w025, 416 x 416, INT8: 21.3 ms on the STM32N6570-DK.
## Detector on Jetson
- docs.ultralytics.com/guides/nvidia-jetson: Orin Nano Super, JetPack 7.2, YOLO26n, 640 px, COCO val2017, inference only (no pre/post): PyTorch 23.12 ms/0.403; ONNX 12.58/0.404; TensorRT FP32 6.80/0.404; FP16 3.80/0.404; INT8 3.18/0.385.
## Real time
- PREEMPT_RT merged in mainline Linux 6.12 (Nov 2024): heise.de/-9935651, itsfoss.com/news/linux-kernel-6-12
- Giacomossi and others, arXiv 2604.19275 version 2, Table 4 (this is the version that was read; arXiv names the ETFA paper doi 10.1109/ETFA68377.2026.11724768 as journal reference, that one was not read): Raspberry Pi 5, Ubuntu 24.04, 6.8.0 standard vs realtime, 250 Hz task (4000 us), stress-ng, 10,000 cycles, maximum latency (us): OTHER 8626/9015; FIFO p99 1848/224; DEADLINE with a budget of 800 us 443/197. Core isolated, throttling off, 2.4 GHz fixed.
## Binary networks
- XNOR-Net arXiv 1603.05279: weights binary 32x less memory; both binary "58x" fewer time in convolution (claim of paper, CPU); binary-weight AlexNet 2.9 % below full precision.
- ReActNet arXiv 2003.03488 table: top-1 ImageNet, OPs = BOPs/64 + FLOPs: XNOR-Net(ResNet-18) 51.2 %, Bi-RealNet-18 56.4, Real-to-Binary 65.4, ReActNet-A 69.4 (0.87e8 OPs), ReActNet-C 71.4. ReActNet-A: first and last layer stay real-valued.
- BitNet b1.58 2B4T arXiv 2504.12285: 2 billion weights {-1,0,+1}, 8-bit activations, 0.4 GB (non-embedding), 29 ms per token on a laptop CPU (i7-13800H, 8 threads); average score 54.19 vs 55.23 Qwen2.5 1.5B (2.6 GB).
## Neuromorphic
- Hala Point (intel newsroom): 1.15 billion neurons, 128 billion synapses, 1,152 Loihi 2, max 2,600 W, six rack units. Research system.
- Drone, Paredes-Valles et al., arXiv 2303.08778 / Science Robotics 2024: 28.8k neurons, five layers, 200 Hz on Loihi, 27 uJ per inference.
- Open Neuromorphic hardware guide: Speck (SynSense) 328K neurons with event camera on the chip; SpiNNaker 2 153 Arm cores; Akida digital; Innatera Pulsar mixed-signal.
## Updates
- RAUC, SWUpdate, Mender: A/B slots, signed bundles, health check, automatic fall back (proteanos.com/doc/ota-updates-rauc-swupdate-mender-2026).
## Used here
- YOLOX (Apache-2.0) nano/tiny/s ONNX files, github.com/Megvii-BaseDetection/YOLOX release 0.1.1rc0; ONNX Runtime 1.29.0, onnx 1.24.0
## Added
- Energy per operation, 45 nm, Horowitz, ISSCC 2014 ("Computing's energy problem"): checked through gist.github.com/V0XNIHILI/2b6fa61e...; pdf gwern.net/doc/cs/hardware/2014-horowitz-2.pdf
- Mars Pathfinder 1997: cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html (Mike Jones' report of David Wilner's talk); corrected by Glenn Reeves, leader of the flight software, 15 Dec 1997: retis.santannapisa.it/~giorgio/mars/reeves.html (seen before landing but not repeatable; repeated in the lab in less than 18 hours; one global option for all select() locks; collected data not lost)
## Measured here (all on ONE core of a shared cloud server, Xeon 2.3 GHz, two cores, never a Jetson)
- d4/m1.json YOLOX float/int8; m2.json small networks on scikit-learn digits; m3.json pipeline; m4.json picture size; m5/m6 monitoring; bench.txt dot products; jit.txt 1 kHz loop; ex1.json, ex2.json Webots
## Part 1, second measurement (26 Dec 2026, Apple M5 Pro, one core, other programs running)
- Detectors with 8 bits: nano 9.4 to 10.0 ms, tiny 13.9 to 23.6, s 48.2 to 84.8: slower than with 32 bits. On the server they are faster (21.3 to 20.4, 55.6 to 22.6, 188.8 to 72.4). So "8 bits are faster" depends on the computer and the engine.
- Long sums, billion products per second (median of three runs): 32-bit decimals 20, 16-bit decimals 43, 8-bit whole numbers 83.
- Timer: the raw data (jitter) come from the shared server, a virtual machine with an ordinary Linux kernel, one run of 60 s each. They were not measured on a Mac.
- Exercise: all settings again in Webots; four settings with 20 other random orders of the pauses (falls: 80 ms every second 8 of 20, 120 ms every 2 s 10, 150 ms every 2 s 12, 120 ms every second 16; the final program, D4_part1_webots_variants.json).
## Part 1, after the audit (27 Dec 2026, D4_part1_numbers.json and D4_part1_detector_on_laptop.json)
- Blind detector, laptop, only weights rounded, average precision: nothing 67.7; the layer of the slide alone 11.8; the 30 depthwise layers 8.0; the other 83 layers 50.7; all layers 0.0; all layers with one ruler for each filter 68.8.
- Calibration with a whole-number zero point, first layer of YOLOX-tiny: 4 bits 19.3% to 3.4% at 41% of the largest value (step 1.669, z = 0, last mark 25.04; 3,526 of 5,191,680 values above it, one in 1,472); 8 bits 0.068% to 0.051% at 79%.
- 1,000 weights with 4 bits: 39.7 if all errors point in one direction, 1.86 in fact.
- Pupil: teacher answers against true labels, ten pairs: 0.48 points better, standard error 0.17 (7 better, 1 equal, 2 worse). The teacher itself learned from all 1,197 labels.
- Timer: the 7 late rounds with priority came in two groups (15.6 s and 43.0 s); 93% of all windows of 2 s show none.
- Safe limit for three jobs: 0.779763 (round down). Counterexample above it: 2,600/10,000, 3,275/12,600, 4,126/15,875.
- Digits: Alpaydin and Kaynak (1998), UCI, doi 10.24432/C50P49, CC BY 4.0.
## Part 1, after the second audit (27 Dec 2026, same two files)
- Real time, one wording everywhere: the moment of an answer counts as much as the answer; each answer has a deadline; it does not mean fast. Hard deadlines are kept every time, of firm and soft ones a few may be missed (Davis 1995, chapter 1).
- YOLOX-nano, memory: 2.98 MB for the file as it is, 2.29 MB if every sigmoid is joined with its multiplication (estimate, one byte for each number). Sides must be multiples of 32: 128, 192, 224 work, 104 and 208 do not.
- YOLOX-nano uses each of the 896,512 weights of its convolutions 583 times for one picture of 416 x 416.
- Chance in 30 pictures, laptop, 2,000 paired draws, 32 to 8 bits: nano -12.5 points (95%: -16.4 to -7.3), tiny -1.4 (-4.3 to 1.3), s -2.2 (-5.8 to 0.8). One object more or less is 0.9 points of recall, not of average precision.
- The blind detector (one ruler for each layer) draws 20 boxes on the laptop, all "banana" (threshold 0.30).
- Raspberry Pi 5: 8.626 to 0.224 ms = 38 times (kernel and priority).
- Falling robot of the slide: falls after 5.4 s; without the fifth pause it stands (9.6 degrees); with only the fifth pause it falls.
- No safe limit for lost rounds is known: 80 ms fell in 8 of 20 runs, 50 ms was tried in one run for each setting.
## Part 2, after the second audit (27 Dec 2026)
- ReActNet (arXiv 2003.03488, read again): table 1 (page 11) has 51.2, 56.4, 65.4, 69.4 and 71.4; the 72.4 of "the corresponding real-valued network" stand in table 2 (page 12). Section 5.1: two steps, first binary values and decimal weights, then both binary.
- Ultralytics (read again on 27 Dec 2026): table for the Orin Nano Super unchanged; 8-bit scales from COCO128; licence AGPL-3.0 or a paid one. YOLOX: Apache-2.0.
- Boxes, 300 views: clean 882 in all, 801 chairs, tables and plants (738 right, 63 wrong), mean score 66.6 of all and 69.1 of the three kinds; blur of 6 pixels 715, 685 (513 right, 172 wrong), 64.4 and 65.2. Right and wrong are counted only for the three kinds.
- Rare fault, 1 robot in 1,000: 110 robots show it in 10.4% of the releases, 1,000 robots in 63.2%. Robots that stand still on average: 0.91 with waves, 1 without.
- False alarms: 39.4 per evening is the mean (four independent signals, 1 in 100 each, 1,000 robots); 95% of the evenings lie between 28 and 51. One signal on two evenings in a row, 1 in 100 each: 0.1.
- First version of the program, clock on the wall: median 128.1 ms, 1 in 100 above 150.2 ms (load 36): 13 and 15 cm at 1 m/s. Processor time 109 ms.
- Sign networks: training with 64-bit numbers. The finished networks stored and calculated with 32 bits: 0 of 60,000 answers different (ten trainings), digits 0 of 72,000.
- Sign pictures: the third class is "neither left nor right"; 3,261 of its 20,000 test pictures are arrows up or down. 111 of the 60,000 test pictures are equal to a training picture, all of this class, 86 of them empty.
- Times of the sign reader: "lowest" and "highest" are the extremes of all 400 measurements (ten runs with 40 each). Ten runs again with load 5: 3.76, 0.75 and 0.48 microseconds (stored and shown: 5.27, 1.05 and 0.65 with load 26).
- C program of one neuron: n / 64 words forgets the last bits, (n + 63) / 64 does not. 420,000 random cases with n = 1 to 700: 131,359 wrong with the old loop, 0 with the new one.
- Batch normalisation divides by the root of (variance + 0.00001): the small number stands below the root.
