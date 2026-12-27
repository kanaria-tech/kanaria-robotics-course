# C1 facts (checked 25 Dec 2026)

> Working notes of the authors. The list of sources that counts is in `source/lib/references.json` and `source/lib/references.d/`; the lists on the slides and in the book are made from it.

- ROS 2 Lyrical Luth: released 22 May 2026, LTS, support to May 2031, Ubuntu 26.04 and Windows 11 tier 1; pairs with Gazebo Jetty; AsyncNode (rclpy), Callback Group Events Executor (rclcpp, about 10-15% less CPU by the announcement), circular bag recording, zero-copy GPU buffers; next: Makoa Mata-mata, May 2027. https://discourse.openrobotics.org/t/ros-2-lyrical-luth-released/55021
- Dates: Jazzy 23 May 2024 - 31 May 2029; Kilted 23 May 2025 - 31 Dec 2026; Humble 23 May 2022 - 31 May 2027. https://endoflife.date/ros-2
- Fast DDS is the default middleware ("11 years"): https://discourse.openrobotics.org/t/ros-2-lyrical-luth-and-11-years-of-fast-dds-as-ros-2-default-middleware/55062 ; verified locally: rclpy.get_rmw_implementation_identifier() = rmw_fastrtps_cpp
- Zenoh: apt ros-<distro>-rmw-zenoh-cpp, RMW_IMPLEMENTATION=rmw_zenoh_cpp, router `ros2 run rmw_zenoh_cpp rmw_zenohd`, no multicast by default, port 7447, routers of two machines connected in a config file. https://github.com/ros2/rmw_zenoh
- ros2_control: controller manager default 100 Hz, read-update-write, tries SCHED_FIFO 50, real-time kernel recommended. https://control.ros.org/rolling/doc/ros2_control/controller_manager/doc/userdoc.html ; new in Lyrical: https://discourse.openrobotics.org/t/ros2-control-in-lyrical-luth-whats-new/59593
- micro-ROS boards: RP2040 264 kB RAM, ESP32 520 kB, Teensy 4 1024 kB, Portenta H7 8 MB, STM32L4 128 kB, Crazyflie 192 kB; "tens of kilobytes of RAM". `microros_hw`
- Espressif component (Nov 2026): Humble to Lyrical and Rolling, UDP/Wi-Fi or UART, agent on the PC, default limits 1 node, 2 publishers, 2 subscriptions, 1 service server, 1 client. https://developer.espressif.com/blog/2026/11/introducing-micro-ros-component/
- PX4: uORB topics become ROS 2 topics through uXRCE-DDS client + agent, `MicroXRCEAgent udp4 -p 8888`, serial 921600. https://docs.px4.io/v1.18/en/middleware/uxrce_dds.html
- MAVLink 2: 12 bytes minimum packet, 10 header + 2 checksum, optional 13 signature, max 280. https://mavlink.io/en/guide/serialization.html
- Docker official images: ros:lyrical, lyrical-ros-core, lyrical-ros-base, lyrical-perception, jazzy, humble. https://hub.docker.com/_/ros
- Unitree robots talk DDS (CycloneDDS 0.10.2), ROS 2 messages work directly. https://github.com/unitreerobotics/unitree_ros2
- docs.ros.org refused automated reading: not used as a source of details.
## Measured here with a real ROS 2 Lyrical (RoboStack packages, 2 busy cores, Python nodes)
- QoS trap: publisher best effort + subscriber reliable: warning "offering incompatible QoS ... RELIABILITY", no message.
- /scan 10.0 Hz, 1.50 kB per message, 15.2 KB/s
- executor: 10 Hz timer + 0.35 s callback: longest gap 351 ms (one group), 102 ms (two groups, two threads). Measured again on 26 Dec 2026, see below: 355 and 105 ms. The slides use the new numbers.
- late subscriber: volatile gets nothing, transient local gets the map
- tf: "Lookup would require extrapolation into the future" for now + 0.1 s
- bag of 21.6 s: 1.2 MiB, 2,253 messages, mcap. Replay with other limits: 1.5 m after 15.3 s, 1.0 m after 17.0 s, counted from the first scan by the time stamps.
- age of a message (median ms) 1 kB / 100 kB / 0.92 MB / 2.76 MB, best effort: Fast DDS 0.82/0.92/3.7/6.8, Cyclone 0.87/0.94/2.6/6.5, Zenoh 1.0/1.3/3.8/15; arrived of 60 at 2.76 MB: 8, 29, 54 (no tuning at all, busy machine)
- ros2_control: second diff_drive controller refused: "command interface 'left_wheel_joint/velocity' is currently claimed by another controller"
- pytest: min([nan, 0.5, 3.1]) = nan in Python, must_stop fails; after fix 4 passed in 0.01 s
## Part 1, measured on 26 Dec 2026 (ROS 2 Lyrical, RoboStack, Fast DDS, macOS, Python); results in C1_part1_measurements.json, all numbers in C1_part1_numbers.py
- executor, 20 s each: longest gap of a 100 ms timer beside a 350 ms job once per second: one worker 355 ms, two workers and one group 456 ms (calculated: 100 + 350 = 450 ms), two workers and two groups 105 ms, the same with a job in pure Python 120 ms
- queue of a reader that needs 150 ms for a scan every 100 ms: age 956 / 450 / 50 ms for depth 10 / 5 / 1, one third lost each time. The queue grows by 3.3 messages per second. The age grows by 0.33 s per second (calculated: 0.05 s in each 0.15 s; measured 0.35). The rule (N - 1/2) T needs two rhythms that are not coupled
- tf2: 0 of 69 lookups answered with one worker, 80 of 80 with a thread for the listener; interpolation error 0.075 / 1.874 / 46.33 mm at 50 / 10 / 2 entries per second; exact height of the arc 0.075 / 1.874 / 46.33 mm, upper bound v |w| T^2 / 8: 0.075 / 1.875 / 46.88 mm
- sizes: LaserScan with 360 distances 1,504 bytes, Twist 52, TransformStamped 100, Image 1280 x 720 2,764,860 bytes
- replay of 218 scans: speed 4: 218, 218, 218 received; speed 20: 218, 218, 198. Why 20 scans were missing was NOT measured (a full queue, or the search for each other at the start). The program counted the times from the first scan that arrived; since 27 Dec 2026 part1_replay_check.py prints recorded stamps, the first and last scan and every hole (tested without ROS, not run yet with ROS 2)
- quality of service: 38 pairs of settings with a real writer and a real reader, 1.5 s each; the same answers as qos_check_compatible of rclpy (part1_after_audit.py match)
- asking a service in a callback, one worker: call() 0 answers; await call_async with the client in the standard group 0 answers; with a group of its own 6 of 6; call_async with a second callback 6 of 6 (part1_after_audit.py wait)
- safety stop of C1.G1 with nan, inf and silence: part1_G1_safety_stop_test.py
- the bag of 1.2 MB (2,253 messages) and the bag of 1,356 kB are two recordings of the same kind of drive; the presets were measured with the second one
- exercise in Webots, read from its own bag (recordings/as_delivered.jsonl, version of 27 Dec 2026): scan 0.16 s old when the navigator reads it; scans 0.662 m (drive) and 0.563 m (stop), the robot drives 16 cm after this scan, 40 cm left; map with a pose 0.16 s too new: 5.9 cm on average, 26 % of the points more than 10 cm wrong, 19 cm in the 13 scans of the turn, 4.1 cm in the 93 others (C1_part1_numbers.py). Older numbers (0.600 m, 0.499 m, 30 cm, 22 cm, 4.6 cm) belong to an earlier version of the exercise: do not use them
- exercise, run again in Webots on 27 Dec 2026 after the report was corrected: WATCHDOG 0.05: stands after 15.3 s, 46 cm before the box; WATCHDOG 0.3 and LASER_DIES_AT 6.0: 6.3 s; VISION_TIME 2.0 and WATCHDOG 0.3: 51.3 s; VISION_TIME 0.6, LASER_DIES_AT 1.5, WATCHDOG 0.3: 1.9 s; VISION_TIME 0.6: crash after 9.6 s, and its replay fits only up to 1.1 s
- all recordings and measurements with ROS 2 were made with an earlier robot.py (last angle pi instead of 179 degrees, new time stamp on an old position, the arrow base_link to laser_link published twice). It was corrected on 27 Dec 2026. Not run yet with ROS 2, tested without ROS: 360 beams, the same distances as before
- rosdistro, lyrical/distribution.yaml, commit 2470d29dd396f23948c76950fd7a530473216dc7 (24 Dec 2026): 1,931 packages in 663 repositories with a released version; a repository without a list of packages counts as one. https://github.com/ros/rosdistro
- diff_drive_controller (Lyrical, read 27 Dec 2026): the speed command has the type TwistStamped; cmd_vel_timeout, default 0.5 s, compared with the time stamp of the command. https://control.ros.org/lyrical/doc/ros2_controllers/diff_drive_controller/doc/userdoc.html
- docs.ros.org refuses automated reading; its source text on GitHub was read instead (https://github.com/ros2/ros2_documentation)
- read on 27 Dec 2026, branch lyrical (addresses in lib/references.d/C1_1.json and C1_2.json):
  - order: from one writer a reader never gets an older message after a newer one, with every setting (design.ros2.org/articles/qos.html). So "best effort is safer for a stop" is wrong: reliable can delay a stop, best effort can lose it
  - ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST limits only the search; an address in ROS_STATIC_PEERS on either side still connects; Zenoh does not read both variables (page "Improved dynamic discovery", rmw_fastrtps_shared_cpp/src/participant.cpp)
  - rclpy takes a message out of its queue when the callback has its turn, not at the look (executors.py)
  - tf2: only a question newer than the newest entry has to wait (cache.cpp of geometry2)
  - rosbag2: the ring deletes the oldest file when a new one begins (sequential_writer.cpp), so 10 files of 60 s hold 9 to 10 minutes; --repeat-transient-local topic=number writes the last messages again at the start of every file and into a snapshot (README of rosbag2)
  - services and actions are recorded only if introspection is switched on in the client and in the server, "contents" for the data (page "Recording and playing back data")
## Part 2, measured and calculated on 26 Dec 2026 (ROS 2 Lyrical, RoboStack, macOS laptop, no real-time system); results in C1_part2_measurements*.json, all numbers in C1_part2_numbers.py
- Wi-Fi, ping to the router, 10 per second, 1,500 sent: 1,499 back, median 16 ms, 99% below 207, worst 406; the same inside the laptop 0.06 and 2.2 ms
- empty loop, 100 Hz, 100,000 rounds: normal thread median 2.0 ms, worst 9.8 ms (worst of the first 100 / 1,000 / 10,000 rounds 2.5 / 3.5 / 5.8); thread with priority median 0.009, worst 0.222 ms
- ros2_control with mock wheels: 0.2 m/s and 0.5 rad/s give 2.5 and 5.5 rad/s; wheels stand 511 to 526 ms after the last command (20 times, limit 500 ms); a second controller for the same wheels is refused; statistics of the loop 100.2 per second on average, 90.8 to 111.1
- twist_mux, its output: first order of the navigator 327 to 369 ms (median 349) after the last order of the joystick, 20 tries (limit 0.3 s, orders every 50 ms); locked: 0 messages pass
- own driver part2_two_wheels: board silent, read() returns ERROR, hardware "unconfigured", controllers "inactive"
- chip program with rclc on the laptop, no motor: the order "speed 0" comes after 302 to 322 ms (19 times)
- packets of the search, Fast DDS, first 12 s, one computer, idle traffic subtracted: 607 / 1,751 / 5,729 / 16,235 for 2 / 4 / 8 / 16 programs; all found within 0.7 s
- artificial loss in Cyclone DDS (XmitLossiness), 300 messages: scan, small picture (60 kB), raw picture (922 kB); best effort and reliable; see the file
- age on one computer, 400 messages of each size, nothing tuned: Fast DDS delivers 0 of 400 above its shared memory of 512 kB, Cyclone DDS 0 of 400 at 2.76 MB, Zenoh all. The older numbers above (60 messages, loaded machine) are not used any more.
- best effort writer with reliable reader: Fast DDS and Cyclone DDS 0 of 60, Zenoh 60 of 60
- memory 10 / 28 / 70 MB for Python without ROS, a C++ node, a Python node; first message after 0.008 s without ROS and 0.17 s as a Python node
- the exercise C1_2_bad_radio, 200 runs for each setting without Webots: C1_part2_bad_radio_many_runs.json
- serial frame: 300,000 damaged frames of each kind (C1_part2_numbers.py); reader: 20,000 frames, 17,103 undamaged, 17,103 accepted, 0 wrong (C1_ros2_programs/part2_serial_frame.py)
- launch test: 3 tests, 7.5 s, passed; with the one-line error of C1.7 put back into the node the box test fails (C1_ros2_programs/part2_launch_test.py)
- losses in groups: calculated with a model of two states and confirmed by simulation: 63.3 / 94.7 / 98.6% (45 pieces, 1%), 50.3 / 93.3 / 99.2% (686 pieces, 0.1%)
- scan, best effort, 20% lost: longest gap 701 ms, 22 gaps above 250 ms in 30 s
- MAVLink heartbeat built by hand is equal to the one of pymavlink 2.4.50
- not run: Docker, the pipeline on GitHub, Zenoh between two computers, micro-ROS on a chip, PX4, cyclictest
## Part 2, facts from pages read on 26 Dec 2026 (addresses in lib/references.d/C1_2.json)
- ros2_control parameters: update_rate 100, thread_priority 50, lock_memory (only with a real-time kernel), cpu_affinity none, overruns.manage true
- Cyclone DDS: heartbeat 100 ms, lease 10 s, pieces of 1,344 bytes, multicast 239.255.0.1
- Linux 6.12, net/ipv4/ip_fragment.c: ipfrag_time 30 s, ipfrag_high_thresh 4 MB (4,194,304 bytes). The ROS 2 page names 256 kB (older systems). An unfinished packet of 64 kB costs 129,736 bytes with the notes of Linux, so 32 fill the memory; ten raw pictures per second at 0.1% loss fill it in about 5 s (calculated)
- REP 117: nan is a failed measurement, +inf nothing within reach, -inf too near to measure
- RFC 9119: multicast on Wi-Fi is not confirmed, is sent at a low rate, losses of 5% and more are not unusual
- PX4 v1.18: COM_OF_LOSS_T 1.0 s; COM_OBL_RC_ACT default 0 = position mode, 3 return, 4 land, 5 hold; offboard needs a stream of setpoints (MAVLink) or OffboardControlMode (ROS 2), a heartbeat is not enough. MAVLink: heartbeat about 1 per second, gone after four or five missing
- DeMarinis and others, "Scanning the Internet for ROS", ICRA 2019: more than 100 open ROS 1 computers
- dropped because no source was found or could be read: "DDS standard since 2004", "micro-ROS needs some tens of kilobytes"
