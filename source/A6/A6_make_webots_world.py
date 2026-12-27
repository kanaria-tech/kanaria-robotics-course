"""Writes the world of the exercise A6_three_loads: three equal arms side by side on one rack. The arm is the one of A2, part 2
(1.2 kg, centre of mass 0.30 m from the joint, inertia about the joint 0.128 kg m2, joint friction 0.1 Nms/rad).

    source/.venv/bin/python source/A6/A6_make_webots_world.py

The boxes in the hands are almost invisible at the start (1 mm). The program of the exercise gives them size and weight."""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'webots_exercises' / 'A6_three_loads' / 'worlds' / 'three_loads.wbt'
PLACES = (0.0, 0.72, 1.44)  # metres, the three joints
HEIGHT = 0.62


def look(r, g, b, rough=0.6, name='', extra=''):
    return f'appearance {name}PBRAppearance {{ baseColor {r} {g} {b} roughness {rough} metalness 0 {extra}}}'


def shape(appearance, geometry):
    return f'Shape {{ {appearance} geometry {geometry} }}'


def arm(i, x):
    first = i == 1
    dark = look(0.13, 0.19, 0.24, 0.5, 'DEF DARK ') if first else 'appearance USE DARK'
    orange = look(0.89, 0.34, 0.18, 0.5, 'DEF ORANGE ') if first else 'appearance USE ORANGE'
    amber = look(0.95, 0.66, 0.23, 0.5, 'DEF AMBER ') if first else 'appearance USE AMBER'
    return f'''    Pose {{
      translation {x - 0.02:.3f} 0.075 {-HEIGHT / 2 + 0.035:.3f}
      children [
        {shape(dark, f'Box {{ size 0.08 0.05 {HEIGHT + 0.07:.2f} }}')}
      ]
    }}
    Pose {{
      translation {x} 0.035 0
      rotation 1 0 0 1.5708
      children [
        {shape('appearance USE DARK', 'Cylinder { height 0.05 radius 0.045 }')}
      ]
    }}
    DEF JOINT{i} HingeJoint {{
      jointParameters HingeJointParameters {{
        axis 0 -1 0
        anchor {x} 0 0
        dampingConstant 0.1
      }}
      device [
        RotationalMotor {{
          name "motor {i}"
          maxTorque 30
          maxVelocity 100
        }}
        PositionSensor {{
          name "angle {i}"
        }}
      ]
      endPoint DEF LINK{i} Solid {{
        translation {x} 0 0
        children [
          Pose {{
            translation 0.2 0 0
            children [
              {shape(orange, 'Box { size 0.4 0.022 0.036 }')}
            ]
          }}
          Pose {{
            rotation 1 0 0 1.5708
            children [
              {shape('appearance USE ORANGE', 'Cylinder { height 0.026 radius 0.032 }')}
            ]
          }}
          Pose {{
            translation 0.42 0 0
            children [
              {shape('appearance USE DARK', 'Box { size 0.05 0.05 0.012 }')}
            ]
          }}
          DEF PLACE{i} Pose {{
            translation 0.42 0 0.006
            children [
              {shape(amber, f'DEF BOX{i} Box {{ size 0.001 0.001 0.001 }}')}
            ]
          }}
        ]
        name "link {i}"
        physics DEF MASS{i} Physics {{
          density -1
          mass 1.2
          centerOfMass [
            0.3 0 0
          ]
          inertiaMatrix [
            0.002 0.02 0.02
            0 0 0
          ]
        }}
      }}
    }}
    DEF LINE{i} Pose {{
      translation {x} 0.045 0
      children [
        Pose {{
          translation 0.29 0 0
          children [
            {shape(look(0.18, 0.62, 0.36, 1), 'Box { size 0.5 0.002 0.01 }')}
          ]
        }}
      ]
    }}
'''


world = f'''#VRML_SIM R2027a utf8

WorldInfo {{
  info [
    "Introduction to Robotics, lecture A6: one controller, three loads"
    "Three equal arms, the arm of lecture A2, part 2: 1.2 kg, centre of mass 0.30 m from the joint."
    "The program puts the loads into the hands and pushes the arms. This world was written by source/A6/A6_make_webots_world.py."
  ]
  title "A6 - One controller, three loads"
  basicTimeStep 2
  coordinateSystem "ENU"
}}
Viewpoint {{
  fieldOfView 0.62
  orientation 0 0 1 1.5708
  position 0.94 -3.42 0.6
}}
Background {{
  skyColor [
    0.86 0.9 0.93
  ]
  luminosity 0.7
}}
DirectionalLight {{
  ambientIntensity 0.35
  direction 0.4 0.7 -1
  intensity 1.6
}}
DEF FLOOR Solid {{
  translation 0.9 0 -0.01
  children [
    {shape(look(0.36, 0.42, 0.47, 0.9), 'Box { size 2.6 0.7 0.02 }')}
  ]
  name "floor"
}}
DEF ARMS Robot {{
  translation 0 0 {HEIGHT}
  children [
{''.join(arm(i + 1, x) for i, x in enumerate(PLACES))}  ]
  name "three arms"
  controller "hold"
  supervisor TRUE
  window "course_panel"
}}
'''
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(world, encoding='utf-8')
print(OUT)
