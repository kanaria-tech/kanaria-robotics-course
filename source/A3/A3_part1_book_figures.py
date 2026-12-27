"""A3, part 1: the figures of the book chapter. They are the pictures of the slides, or single frames of the animations, made smaller for print.
Run it after a picture has changed. The four *_book.pdf charts have the data of the charts in the deck."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from PIL import Image

OUT = os.path.join(os.path.dirname(ROOT), 'book', 'fig', 'A3_1')
P, A = 'pictures/A3_part1_', 'animations/A3_part1_'

# name in the book: (file, frame or None, box to cut out or None)
FIGURES = {
    'opening_crash.png': (A + 'opening_glass_door.gif', 78, None),
    'opening_stop.png': (A + 'opening_glass_door.gif', 0, None),
    'topic1_encoder.png': (A + 'slide07_topic1_enc.gif', 0, None),
    'topic1_discs.png': (P + 'slide08_topic1_discs.png', None, None),
    'topic1_odometry.png': (A + 'slide10_topic1_odo.gif', 0, None),
    'topic1_accelerometer.png': (A + 'slide11_topic1_acc.gif', 0, None),
    'topic1_imu.png': (P + 'topic1_imu_curves.png', None, None),
    'topic1_collision.png': (A + 'slide15_topic1_coll.gif', 0, None),
    'topic2_room_camera.jpg': (P + 'slide18_topic2_s_cam.jpg', None, None),
    'topic2_room_depth.jpg': (P + 'slide18_topic2_s_depth.jpg', None, None),
    'topic2_room_laser.png': (P + 'slide18_topic2_s_lidar.png', None, None),
    'topic2_room_ultrasonic.png': (P + 'slide18_topic2_s_sonar.png', None, None),
    'topic2_pixels.png': (P + 'slide19_topic2_pix.png', None, None),
    'topic2_cups_camera.jpg': (P + 'slide20_topic2_cups_cam.jpg', None, None),
    'topic2_cups_side.jpg': (P + 'slide20_topic2_cups_side.jpg', None, None),
    'topic2_light_good.jpg': (P + 'slide21_topic2_r_ok.jpg', None, None),
    'topic2_light_dark.jpg': (P + 'slide21_topic2_r_dark.jpg', None, None),
    'topic2_light_moving.jpg': (P + 'slide21_topic2_r_blur.jpg', None, None),
    'topic2_light_glare.jpg': (P + 'slide21_topic2_r_glare.jpg', None, None),
    'topic2_two_cameras.png': (A + 'topic2_two_cameras.gif', 0, None),
    'topic2_depth_holes.png': (P + 'topic2_depth_holes.png', None, None),
    'topic2_laser.png': (A + 'slide25_topic2_tof.gif', 0, None),
    'topic2_laser_list.png': (A + 'topic2_laser_list.gif', 0, None),
    'topic2_laser_plane.jpg': (P + 'slide26_topic2_slice.jpg', None, None),
    'topic2_laser_fooled.png': (P + 'topic2_laser_fooled.png', None, None),
    'topic2_ultrasonic.png': (A + 'slide28_topic2_sonar.gif', 81, None),
    'topic2_echo.png': (P + 'topic2_echo_curves.png', None, None),
    'topic2_doppler.png': (A + 'slide27_topic2_dop.gif', 0, None),
    'topic2_radar.png': (P + 'topic2_radar_map.png', None, None),
    'topic7_wrist.png': (P + 'topic7_wrist_curves.png', None, None),
    'topic7_wrist_sensor.png': (P + 'slide35_topic7_ft.png', None, None),
    'topic7_gel.png': (A + 'slide37_topic7_tac.gif', 0, None),
    'topic7_event.png': (A + 'slide38_topic7_event.gif', 0, None),
    'topic8_clock_wrong.png': (A + 'topic8_circles.gif', 118, None),
    'topic8_clock_right.png': (A + 'topic8_circles.gif', 0, None),
    'topic8_cloud.png': (P + 'topic8_position_cloud.png', None, None),
    'topic8_bands.png': (P + 'slide43_topic8_dopfig.png', None, None),
    'topic8_base.png': (P + 'topic8_correction.png', None, None),
    'topic8_uwb.png': (A + 'slide45_topic8_uwb.gif', 0, None),
    'exercise.png': (A + 'slide47_simulation_ex1.gif', 115, None),
    'G1_states.png': (P + 'G1_four_states.png', None, None),
    'G2_allan.png': (P + 'G2_allan.png', None, None),
    'G3_filters.png': (P + 'G3_two_filters.png', None, None),
    'G4_observer.png': (P + 'G4_observer.png', None, None),
    'G5_phase.png': (P + 'G5_phase.png', None, None),
    'G6_echoes.png': (P + 'G6_returns_and_model.png', None, None),
    'G7_radar.png': (P + 'G7_ramps.png', None, None),
    'G8_threshold.png': (P + 'G8_threshold.png', None, None),
    'G9_colours.png': (P + 'G9_shape_from_colours.png', None, None),
    'G10_sky.png': (P + 'G10_sky.png', None, None),
    'G10_waves.png': (P + 'G10_waves.png', None, None),
    'G10_messages.png': (P + 'G10_messages.png', None, None),
}

for name, (file, frame, box) in FIGURES.items():
    im = Image.open(file)
    if frame is not None:
        im.seek(frame)
    im = im.convert('RGBA')
    white = Image.new('RGBA', im.size, 'white')
    im = Image.alpha_composite(white, im).convert('RGB')
    if box:
        im = im.crop(box)
    if name.endswith('.jpg'):
        im.save(f'{OUT}/{name}', quality=90, dpi=(300, 300))
    else:  # a picture with smooth colours keeps all of them; the drawings need only 256
        few = im.getcolors(4096) is not None
        (im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) if few else im).save(f'{OUT}/{name}', optimize=True, dpi=(300, 300))
print(len(FIGURES), 'figures in', os.path.relpath(OUT, ROOT))
