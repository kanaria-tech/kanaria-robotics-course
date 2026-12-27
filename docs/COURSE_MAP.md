# Course map

53 decks: the 39 original ones and 14 new ones (**bold**). Short names for the slides: `source/lib/course_map.json`.

| Part | Lectures |
| --- | --- |
| A The body | **A0 Maths and Python for robots**, A1, A2 (2 parts), A3 (2), A4 (2), A5 (2), **A6 Feedback and stability** |
| B Robot types | B1 (2), B2 (2), **B3 Touch and contact**, **B4 Whole-body motion** |
| C Software and autonomy | **C0 Seeing without a network** (taught directly before C3), C1 (2), C2 (2), C3 (2), C4 (2), C5 (2), C6 (2), **C7 Optimal motion**, **C8 Deciding under uncertainty**, **C9 Self-driving cars** |
| D Learning robots | **D0 How machines learn**, D1 (2), D2 (2), D3 (2), D4 (2), **D5 Learning on the job**, **D6 Programs written by AI** |
| E People and systems | E1 (2), E2, E3, E4, E5, **E6 Robot security**, **E7 Medical and wearable robots**, **E8 Build your own robot** |

## What the new lectures take over

A lecture that exists today keeps a short plain version and points to the new lecture for the rest.

| New | Main topics | Takes over from |
| --- | --- | --- |
| A0 | Units, arrows, sine and cosine, tables of numbers (matrices), slopes, spread and chance, a loop that improves a guess, first Python | Everybody may expect A0. Still, each deck explains its own words again in one line |
| A6 | Coming back, overshoot, delay and gain, which disturbances can be rejected, motor limits, robustness. Go deeper: state space, poles, Bode, Lyapunov, LQR | LQR and stability parts of A2.9; delay limits in A1.3, B1.4, B2.3 |
| B3 | Pushing, sliding, slip, jamming, finding a hole by touch, letting go and trying again | Longer parts on contact in A3.7, B2.3, D1.2 |
| B4 | Moving base and arm together, balance, stepping, opening a door, humanoids, task priorities | Whole-body parts of B1.3, B1.6 |
| C7 | What "best" means, limits, trajectory optimisation, local minima, replanning and MPC | MPC part of A2.9, optimisation part of C5.5 |
| C8 | Two equal halls, value of a measurement, exploration, next best view, when to ask for help. Go deeper: MDP, POMDP, belief space | Hints in C3, C5, C6 |
| C9 | From driver assistance to no driver: sensors, prediction of others, planning in traffic, rules, proof of safety, end-to-end driving | Single slides in A1, C3, C5, D3, E3 |
| C0 | Pictures as numbers, light, thresholds, cleaning, shape and direction of a thing, circles and lines, measuring and inspecting, when a network is needed | Nothing. C3.G2 (gradients, corners) and C3.5 (names, boxes, masks) stay where they are |
| D0 | Learning a rule from examples, error, gradient step, neuron, image to decision, why training results mislead | First explanations of networks in C3.1, D1, D2 |
| D5 | Which failures to record, corrections by a person, forgetting, is the new version better | Ends of D2.9, D3.9, D4.6 |
| D6 | How a checker walks through a program, labels for frames and units, why no checker is perfect, more walls, contracts, number of scenes, programs that fail together, monitor, library of skills, all ways through a program, text that gives orders, reading a benchmark |
| D6 | A language model writes the program that calls the skills of the robot: what goes wrong, checks before anything moves, where it may run, repair, state of the art | Short sentences in C6.6 and C6.G19 stay and point to it |
| E6 | Who sent this command, permissions, network, updates, loss of trust, incident | Security lines in C1, D4.6, E3 |
| E7 | Surgery robots, remote control with touch, rehabilitation, exoskeletons, prostheses (care robots stay in E2.5) | Single slides in A1, E2, E5 |
| E8 | From idea to demo: choose, buy or print, wire, program, test, show. Project over the whole course | Exercise and project hints in E4, E5 |

## Numbers

- Topic numbers stay as they are during the revision, even where they are not in teaching order (A2.1, A2.7, A2.2 ...). At the end one script renumbers the whole course so that number and order agree. So always write a topic exactly like `A2.7`, never "topic 7" or "the seventh topic".
- E3.5 "Can the protection itself fail?" is a new topic. The number was free before.

## Reading order for a newcomer

A1, A0, C2_1, A3_1, B1_1, A3_2, A4, A5, A2, A6, B1_2, C1, D0, C2_2, C0, C3, C4_1, C5, C4_2, C7, C6, C8, C9, B2_1, D1, B2_2, B3, B4, D2_2, D2_1, D3, D5, D6, D4, E1, E2, E3, E6, E7, E4, E5, E8.
The project of E8 starts in the first week.

## Go deeper items that specialists expect

Minimum list, from the coverage review. The helper of each deck checks it, and adds or drops items with a reason.

| Deck | Items |
| --- | --- |
| A2_1 | Rotation groups, axis-angle and exponential map, screw axes and product of exponentials, twists and wrenches, singular values and manipulability, damped inverse kinematics, null space |
| A2_2 | Lagrange and Newton-Euler, inertia matrix, computed torque, polynomial trajectories and time scaling, anti-windup |
| A3 | Noise models and Allan variance, camera model with four numbers and distortion, calibration as least squares, response time on CAN |
| A4_2 | Closed linkages, mobility count, parallel robots and their singular positions |
| B1_1 | Wheel constraint equations for any vehicle, slip, odometry error growth |
| B1_2 | Hybrid models and gait stability, zero-moment and capture point, quadrotor equations and control allocation |
| B2_2 | Operational space, impedance and passivity, redundancy |
| C1 | Execution and callback timing, quality of service in detail, real-time parts |
| C2_2 | Identification, sensitivity, identifiability, domain randomisation |
| C0 | Filters as weighted sums, the automatic threshold, thin edges, shrink and grow as sets, second moments, votes for lines and circles, templates, noise of the hue, lens and flash, guard bands, thin lines |
| C3_1 | Gradients and matching, homography, epipolar geometry, triangulation error, training a network for masks |
| C3_2 | Derivation of the Kalman filter, unscented filter, particle filter sample size, consistency tests, following one thing: scores and correlation filters |
| C4_2 | Factor graphs, IMU preintegration, observability, error-state filter, covariance conventions in ROS |
| C5_1 | Heuristic consistency, completeness, asymptotic optimality, narrow passages |
| C5_2 | Continuous collision checking, time-optimal speed profile and its conditions |
| C6_2 | Task and motion planning with sampling, planning languages, belief about effects |
| D1_2 | Force closure, soft and deformable objects |
| D2_1 | Bellman equation, temporal differences, policy gradient, PPO clipping with both signs, SAC, offline learning |
| D2_2 | Why errors add up (DAgger bound), diffusion policy, inverse reinforcement learning |
| D3 | Action representations, flow matching, cross-embodiment data, evaluation statistics |
| D4 | Quantisation mathematics, scheduling, binary networks and neuromorphic chips |
| E1 | Consensus on graphs, covariance intersection, conflict-based search |
| E2 | Intent inference, user studies and their statistics |
| E3 | Required and achieved performance level, architectures, common-cause failure, safety case, EU law with article numbers |
| E4 | Electrical drawing and protection, FMEA and fault trees, reliability numbers |

Small additions: a comparison of first-try and final success (C6_1), designing for people with different abilities (E2), environmental cost over the life of a robot and "when a robot is the wrong answer" (E5), a data sheet for a robot dataset (D2_2).
