// C1 part 1: Go deeper, C1.G1 to C1.G8. Part 2 continues with C1.G9.
module.exports = async (H, U) => {
  const { D, X, A, src, fig, cites } = H;
  const { shell, pieces, key } = U;
  let s;
  D.deepOpener(
    [
      ['C1.G1', 'Complete nodes, and their stages of life', 'Two whole programs, managed nodes'],
      ['C1.G2', 'Designing a message', 'Bytes, rules for your own type, uncertainty, changes'],
      ['C1.G3', 'Inside services and actions', 'Three services and two topics, goal states, the deadlock'],
      ['C1.G4', 'Executors and the timing of callbacks', 'One round, callback groups, a bound, which executor'],
      ['C1.G5', 'Names, launch files, packages', 'Options at the start, a whole launch file, the commands'],
      ['C1.G6', 'tf2: waiting, interpolation, stamps', 'Why a lookup fails, how exact it is, moving fixed frames'],
      ['C1.G7', 'Bags in detail', 'MCAP, ring recording, clock, repeatable replay'],
      ['C1.G8', 'Quality of service in detail', 'All settings, request and offer, age of data, events'],
    ],
    `GO DEEPER
Eight items for readers who build and debug ROS 2 systems. They need Python and the main slides, nothing else.

In class, use an item only when somebody asks, or give one item to each group as homework. Every item has a violet button that leads back to the main slide.

Real-time scheduling, DDS, discovery and the network are in part 2 (C1.4, C1.5) and its Go deeper items, which start with C1.G9. Security is in E6.`,
  );

  // ──────────────── G1
  s = D.deep(
    'C1.G1',
    'Title only',
    'A complete node, from the first line to the last',
    null,
    `COMPLETE NODE
The file is C1/C1_ros2_programs/part1_G1_battery.py. Start it with: python part1_G1_battery.py. In a second terminal: ros2 topic echo /voltage. We ran it with ROS 2 Lyrical and ended it with SIGTERM: exit code 0.

If your release does not accept "with rclpy.init()", write rclpy.init() at the start and rclpy.shutdown() at the end.

Float32 has about seven digits, so echo prints 12.5600004196167.

THE SAME IN C++ is longer and needs less processor time. Nodes in both languages talk to each other without extra work.

In C++, rclcpp::Node can be made as a "component" and several of them can be loaded into one process. Messages between them can then be handed over without a copy (intra-process communication). In Python this does not exist.`,
  );
  D.code(
    s,
    `class Battery(Node):
    def __init__(self):
        super().__init__('battery')
        self.pub = self.create_publisher(
            Float32, 'voltage', 10)
        self.create_timer(1.0, self.tick)
        self.volts = 12.6

    def tick(self):
        self.volts -= 0.01
        self.pub.publish(
            Float32(data=self.volts))`,
    0.6, 1.35, 5.4, 3.35, 14,
  );
  D.code(
    s,
    `import rclpy
from rclpy.executors import (
    ExternalShutdownException)
from rclpy.node import Node
from std_msgs.msg import Float32

def main():
    try:
        with rclpy.init():
            rclpy.spin(Battery())
    except (KeyboardInterrupt,
            ExternalShutdownException):
        pass    # a normal end`,
    6.2, 1.35, 6.53, 3.35, 14,
  );
  key(s, ['You get two programs that you can start as they are, and the four states of a managed node.', 'Create publishers in **__init__**, once. A publisher that is made in a callback loses its first messages, because readers need time to find it.'], 0.6, 4.9, 5.4, 1.65, 16.5);
  key(s, ['The four **import** lines stand at the top of the file, **main()** is called at its end.', '**with rclpy.init()** starts ROS 2 and shuts it down, also after an error. Ctrl-C and the stop signal of a launch file are normal ends.'], 6.2, 4.9, 6.53, 1.65, 16.5);

  s = D.deep(
    'C1.G1',
    'Title only',
    'A safety stop that also hears the silence',
    null,
    `SAFETY STOP WITH A CHECK
The right block is the second half of the class, so its lines are indented. The complete file, with the import lines at the top (isnan, rclpy, Twist, Duration, ExternalShutdownException, Node, qos_profile_sensor_data, LaserScan) and with main() at the end, is C1/C1_ros2_programs/part1_G1_safety_stop.py. We tested it with a laser program that dies after 4 seconds: the commands change from 0.3 m/s to 0, and the log says "no scan" once per second. part1_G1_safety_stop_test.py sends nan, inf and silence and prints the commands.

SILENCE is noticed 0.3 to 0.4 s after the last call of on_scan, because the timer looks every 0.1 s. This is true only while the worker is free. A callback that keeps it busy delays the timer as well. self.last is the moment at which on_scan ran, not the moment at which the scan was measured or arrived. It comes from the own clock, so a wrong clock in the laser computer cannot hide the silence.

AN OLD SCAN counts as new here, whether the network brought it late or it waited for the worker. If the clocks of both computers are synchronised, compare the stamp as well: now minus scan.header.stamp. If this is more than your limit, for example 0.3 s, order a stop. A laser that repeats an old picture with a new stamp is found by neither of the two.

WHO ELSE MUST WATCH? When the scans stop, this node goes on sending: zeros. So a watchdog in the base driver stays quiet and does not see that the laser is dead. It finds only that this whole node is dead, or that the network is broken. Every node must watch its own input.

Twist OR TwistStamped? Our small robot listens to Twist. The drive controller in part 2 wants TwistStamped. Then the node needs three changes: import TwistStamped and create the publisher with it, write cmd.twist.linear.x, and set cmd.header.stamp = self.get_clock().now().to_msg() in both callbacks. If the type is wrong, no command arrives.

GOOD BEAMS: isnan (from the module math) removes only the beams that failed. Two special values stay in the list. "inf" means no echo: the way is free up to the range of the laser. "-inf" means too near to measure (rule REP 117 of ROS): it is smaller than every limit, so the robot stops. A TRAP: the test "r >= scan.range_min" looks tidy and removes nan as well, but it also throws away "too near". We tested this version with artificial scans: with a foot directly in front of the laser the node still ordered 0.3 m/s (test file, 8 to 10 s). Some drivers send 0.0 for a failed beam: then the robot stands still, and you see that you must translate the value. Check what your laser sends for glass, for black surfaces and for things that touch it. We tested min([nan, 2.0]) = nan and min([2.0, nan]) = 2.0 in Python: without the filter the result depends on the order.

BEAMS 160 TO 199 look ahead for a laser with 360 beams that begins at the back. For another one, calculate the numbers from angle_min and angle_increment.

Both callbacks are in the same group, so they never run at the same time, and self.last needs no lock. throttle_duration_sec keeps the log readable.

IMPROVEMENTS for a real robot
- Use all beams that see the width of the robot at the stopping distance.
- The limit should depend on the speed: distance = reaction time × speed + braking distance.
- Publish at a fixed rate from the timer, so that the watchdog in the driver sees a regular beat. But only with a check of the age of the scan, or the regular beat hides a dead laser.

None of this protects people, whatever the name of the node is. For people, use certified devices (E3).`,
  );
  D.code(
    s,
    `class SafetyStop(Node):
    def __init__(self):
        super().__init__('safety_stop')
        self.declare_parameter(
            'stop_at', 0.6)
        self.pub = self.create_publisher(
            Twist, 'cmd_vel', 10)
        self.create_subscription(
            LaserScan, 'scan', self.on_scan,
            qos_profile_sensor_data)
        self.last = self.get_clock().now()
        self.create_timer(0.1, self.on_check)`,
    0.6, 1.35, 5.7, 2.95, 14,
  );
  D.code(
    s,
    `    def on_scan(self, scan):
        self.last = self.get_clock().now()
        good = [r for r in scan.ranges[160:200]
                if not isnan(r)]
        limit = self.get_parameter(
            'stop_at').value
        cmd = Twist()
        if len(good) > 30 and min(good) > limit:
            cmd.linear.x = 0.3
        self.pub.publish(cmd)

    def on_check(self):
        age = self.get_clock().now() - self.last
        if age > Duration(seconds=0.3):
            self.pub.publish(Twist())   # stop
            self.get_logger().warning('no scan',
                throttle_duration_sec=1.0)`,
    6.45, 1.35, 6.28, 4.15, 14,
  );
  key(s, ['**on_check** runs every 0.1 s. If no scan has come for 0.3 s, it stops the robot.', '**good** leaves out beams that failed (nan). “Too near” (−inf) stays in: it stops the robot. Fewer than 31 good beams: stop.', 'A scan that is old when it arrives still counts as new.'], 0.6, 4.45, 5.7, 2.1, 16);
  key(s, 'The watchdog in the base driver is still needed: if this whole node dies, only the driver can notice it. **None of this protects people.**', 6.45, 5.65, 6.28, 0.9, 16);

  s = D.deep(
    'C1.G1',
    'Text left',
    'Managed nodes have four states',
    [
      'A plain node works from the moment it starts. A **managed node** (lifecycle node) waits for orders and always tells its state.',
      '**configure**: read parameters, open the device, reserve memory. **activate**: start to publish.',
      'A manager brings a robot up in order: first all drivers to Inactive, then all to Active. If one fails, the others stay silent.',
      'After an error, a node can go back to Unconfigured and try again without a new process.',
    ],
    `LIFECYCLE
The states and transitions are defined in the design document "Managed nodes". Four primary states: Unconfigured, Inactive, Active, Finalized. Between them are short transition states in which the callbacks on_configure, on_activate and so on run. If a callback reports an error, on_error decides whether the node goes back to Unconfigured or ends in Finalized.

COMMANDS: ros2 lifecycle nodes, ros2 lifecycle get /laser_driver, ros2 lifecycle set /laser_driver configure.

IN CODE: rclpy.lifecycle.LifecycleNode in Python, rclcpp_lifecycle::LifecycleNode in C++. A lifecycle publisher sends nothing while the node is Inactive.

Nav2 uses managed nodes and has a lifecycle manager that also checks with a "bond" whether they are still alive.

ros2_control has the same four states for hardware and for controllers (part 2).`,
  );
  await fig(s, A + 'C1_part1_G1_stages.png', 'State diagram of a managed node: Unconfigured, Inactive, Active and Finalized, with the transitions configure, activate, deactivate, cleanup and shutdown', {
    key: ['**When is it worth it?** Drivers and nodes that must start in order, or that must be switched off while the robot runs.', 'For a small node it is only more code.'].join(' '),
    src: `${cites('ros2_lifecycle_design')}.`,
  });

  // ──────────────── G2
  s = D.deep(
    'C1.G2',
    'Text left',
    'What one scan costs on the wire',
    [
      'You learn to calculate the size of a message, to write a good type of your own, and to say how uncertain a value is.',
      'On the wire, a message is its fields in order, each at an address that fits its size (coding **CDR**).',
      'A text costs its length plus 4 + 1 bytes, a list 4 bytes for its length. So “laser_link” needs 15 bytes, and one empty byte follows.',
      'A Twist has 52 bytes, a TransformStamped 100, a raw picture of 1280 × 720 pixels 2.76 million.',
    ],
    `BYTES
4 bytes for the coding, 8 for the stamp (two numbers of 4 bytes), 4 for the length of the text, 11 for "laser_link" with a zero at the end, 1 to fill up, 7 × 4 for the numbers, 4 for the length of ranges, 360 × 4, and 4 for the empty list "intensities". Together 1,504.

We checked it with rclpy.serialization.serialize_message on ROS 2 Lyrical: 1,504, 52, 100 and 2,764,860 bytes. ros2 topic bw shows 1.50 KB for the scan.

On top come the headers of RTPS, UDP and IP. A message larger than about 64 kB does not fit into one UDP packet and is split. If one piece is lost, the whole message is lost (part 2, C1.5).

CONSEQUENCE: large messages should stay inside one computer, where they can be passed through shared memory, or be compressed.

ALIGNMENT is measured from the start of the data after the 4 bytes of the coding. double needs a multiple of 8 in this coding (XCDR1).`,
  );
  await fig(s, A + 'C1_part1_G2_bytes.png', 'Drawing: one LaserScan message as a row of blocks: 4 bytes coding, 24 bytes stamp and frame, 28 bytes for seven numbers, 1,440 bytes for 360 distances, lengths; together 1,504 bytes', {
    key: 'The seven numbers around it cost 28 bytes. **They make the 1,440 bytes usable without a manual.**',
    src: 'Calculated, and measured with ROS 2 Lyrical.',
  });

  s = D.deep(
    'C1.G2',
    'Text right',
    'A message type of your own',
    [
      'First look for a ready one: **ros2 interface list**.',
      '**Header first**, if it is a measurement: stamp and frame.',
      '**Units in the comment**, SI units in the number.',
      '**Names for states** as constants. A reader need not guess what 2 means.',
      '**“Unknown” gets a field.** Do not send 0 or −1 as a secret sign.',
      'Keep commands and states apart: one topic for what is wanted, one for what is measured.',
    ],
    `YOUR OWN TYPE
The file is DoorSign.msg in a package of the type ament_cmake (or CMake) with rosidl_default_generators. A package for messages should contain nothing else. Then other people can use the types without your code.

After "colcon build", ros2 interface show mail_msgs/msg/DoorSign prints it.

WHY NO SECRET NUMBERS? A distance of 0.0 for "not measured" looks like an obstacle at the robot. nan is allowed in floating point fields and is used by several packages, but then the comment must say so, and every reader must check it.

ARRAYS: float32[] has any length, float32[36] is fixed, float32[<=100] has an upper bound. Types with only fixed fields can be exchanged through shared memory without a copy in some middlewares.

NOT INTO A MESSAGE: a text that must be parsed again, for example JSON in a std_msgs/String. No tool can plot it, and no type protects it.`,
  );
  D.code(
    s,
    `# DoorSign.msg: one sign, read by the vision node
std_msgs/Header header        # time and frame

uint8 STATE_UNKNOWN = 0
uint8 STATE_READ = 1
uint8 STATE_COVERED = 2
uint8 state                   # one of the names above

string room                   # "" if not read
geometry_msgs/Point position  # middle of the sign (m)
bool position_valid           # false: do not use it
float32 confidence            # 0 to 1, not calibrated`,
    0.6, 1.35, 7.1, 3.9, 14,
  );
  key(s, 'Two people with this file can write the two nodes at the same time, without another word.', 0.6, 5.5, 7.1, 1.0, 18);

  s = D.deep(
    'C1.G2',
    'Title only',
    'How sure is the value? And what if the type changes?',
    null,
    `COVARIANCE AND CHANGES
COVARIANCE: a table that says how much the values scatter, and together with which others. For a pose of three places and three angles it is 6 × 6 numbers, stored row by row in 36 numbers. The diagonal contains the squares of the standard deviations: 2 cm gives 0.0004 m².

THE COMMON MISTAKE: to leave the zeros of a new message. For sensor_msgs/Imu the comment in the file says: all zeros mean "covariance unknown", and −1 in the first element means "this value is not measured at all". A filter that takes the zeros literally would trust the value without limit. Fill in an estimate.

TYPE HASH: since Iron, every type has a hash made from its fields, for example RIHS01_64c1... for LaserScan (ros2 topic info -v). Writer and reader with different hashes do not talk. One field more is a different type.

CHANGING A TYPE: old recordings then need a conversion, and all computers of the robot must be updated together. So add a new type next to the old one, publish both for a while, then remove the old one.

The hash protects against different fields. It does not protect against a different meaning. A change from metres to centimetres keeps the hash.`,
  );
  D.table(
    s,
    [
      ['Covariance of an Imu message', 'It means'],
      ['numbers in the diagonal', 'squares of the standard deviations: 0.0004 for ± 0.02'],
      ['all nine numbers zero', '**unknown**, not “perfect”'],
      ['the first number is −1', 'this quantity is not measured by the sensor'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.4, 7.73], fs: 17, rowH: [0.48, 0.52, 0.52, 0.52] },
  );
  key(s, ['**A changed field makes a new type**', 'Each type has a **hash**, a fingerprint of its fields. Writer and reader with different hashes do not talk. **topic info -v** shows both.'], 0.6, 3.75, 5.95, 2.75, 17);
  key(s, ['**Change without an accident**', 'Leave the old type as it is and make a new one. Publish both for a while.', 'The hash does not notice a new meaning, for example centimetres instead of metres.'], 6.78, 3.75, 5.95, 2.75, 17);
  src(s, 'Rules for the covariance: comments in the file sensor_msgs/msg/Imu.msg. Hash read with ROS 2 Lyrical.');

  // ──────────────── G3
  s = D.deep(
    'C1.G3',
    'Text left',
    'An action is three services and two topics',
    [
      'You can predict what an action does when a message is lost, when two clients ask, and why a careless call blocks a node for ever.',
      '**send_goal**, **cancel_goal** and **get_result** are services. **feedback** and **status** are topics.',
      'Their names contain the part **_action** and are hidden. **--include-hidden-topics** at ros2 topic list shows the two topics.',
      'Each goal has an ID of its own. So one server can work for several clients.',
    ],
    `PARTS OF AN ACTION
Full names for the action /deliver: /deliver/_action/send_goal, /deliver/_action/cancel_goal, /deliver/_action/get_result, /deliver/_action/feedback, /deliver/_action/status.

CONSEQUENCES
- Feedback can get lost or come late without harm. The client asks for the result with a service. If the server dies, no answer comes: the client needs its own time limit.
- status is transient local, so a client that starts later sees the states of the goals.
- get_result is asked at the start and answered at the end of the job. The server keeps the result for some time afterwards.
- Another node can also cancel. cancel_goal can name one goal, or all goals up to a certain time.

SEVERAL GOALS: the server decides. Reject the new goal, queue it, or stop the old one in favour of the new one ("preempt"). Nav2 does the last. Write into the manual of your server what it does.

THE HIDDEN NAMES: ros2 topic list --include-hidden-topics shows feedback and status, ros2 service list --include-hidden-services shows the three services.

COMMANDS: ros2 action list, ros2 action info /deliver, ros2 action send_goal --feedback /deliver TYPE "{...}".`,
  );
  await fig(s, A + 'C1_part1_G3_parts.png', 'Drawing: client and server of an action, connected by the services send_goal, cancel_goal, get_result and the topics feedback, status', {
    key: 'Losing a feedback message does no harm. **The result is asked for with a service.** If no answer comes within a time limit, the client knows that something is wrong.',
    src: `${cites('ros2_actions_design')}.`,
  });

  s = D.deep(
    'C1.G3',
    'Text left',
    'A goal ends in one of three ways',
    [
      'A goal is ACCEPTED, then EXECUTING. It ends as **SUCCEEDED**, **ABORTED** (the server gave up) or **CANCELED** (somebody asked for it).',
      'After a cancel that the server has accepted, the state is CANCELING. The robot can still move, and this can last seconds.',
      'From there all three ends are possible: the robot can arrive or fail while it is stopping.',
      'The server may also refuse a cancel, or a goal. A refused goal never gets a state.',
    ],
    `GOAL STATES
The spelling in the code is CANCELED with one L. The arrows were compared with the table of transitions in rcl_action (goal_state_machine.c, Lyrical).

A ROBUST CLIENT handles five endings: rejected, succeeded, aborted, cancelled, and no answer because the server has died. For the last one use a timer: if no feedback has come for some seconds, check with wait_for_server or the graph whether the server still exists. An action has no time limit of its own.

A ROBUST SERVER
- checks goal_handle.is_cancel_requested in every step of its loop,
- brings the hardware into a safe state before it calls goal_handle.canceled(),
- always ends the goal in one of the three states. A goal that is never ended blocks the client,
- runs its long function in a callback group of its own, so that the cancel request can come in at all. In Python this needs a MultiThreadedExecutor or an async function.

The last point is the most common reason why "cancel does nothing".`,
  );
  await fig(s, A + 'C1_part1_G3_states.png', 'State diagram of a goal: accepted, executing, canceling, and the three final states succeeded, aborted, canceled', {
    key: '**“Cancel does nothing”?** Often the server works in its only callback, and the cancel request waits for the same worker.',
    src: `${cites('ros2_actions_design')}.`,
  });

  s = D.deep(
    'C1.G3',
    'Title only',
    'Ask without blocking: call_async',
    null,
    `THE DEADLOCK
Both versions were run with ROS 2 Lyrical and the lamp node: C1/C1_ros2_programs/part1_G3_ask_lamp.py, with the word "wrong" at the end for the left side.

LEFT: the timer calls "wrong". call() waits for the answer. The answer has arrived in the queue, but it needs the executor to be delivered, and the executor is waiting inside call(). Nothing moves any more: no timer, no subscription, no error message. Our test printed "call 1" and then nothing.

call(..., timeout_sec=5.0) ends the wait with a TimeoutError. The node was still blocked for five seconds, and it still got no answer.

RIGHT: call_async returns at once with a "future", a receipt for an answer that will come. When it is there, the executor calls on_answer.

OTHER WAYS OUT
- async def with "await self.client.call_async(...)", and the client in a callback group of its own. The group is needed: a waiting callback still occupies its group, and in the standard group the answer cannot come in. Our test: without the group 1 question and no answer, with it 6 questions and 6 answers (part1_after_audit.py).
- The client in a ReentrantCallbackGroup or a group of its own and a MultiThreadedExecutor. Then call() works, because a second worker delivers the answer.
- In C++ there is no synchronous call. rclcpp offers async_send_request with a callback.

ALSO CHECK service_is_ready() first. A request to a service that does not exist gets no answer, ever.`,
  );
  D.txt(s, '[[a|Blocks for ever]]', { x: 0.6, y: 1.25, w: 5.9, h: 0.4, fontSize: 19 });
  D.txt(s, '[[k|Goes on working]]', { x: 6.83, y: 1.25, w: 5.9, h: 0.4, fontSize: 19 });
  D.code(s, `def tick(self):          # a callback\n    r = self.client.call(request)\n    self.use(r)          # never reached`, 0.6, 1.7, 5.95, 2.2, 15);
  D.code(s, `def tick(self):\n    f = self.client.call_async(request)\n    f.add_done_callback(self.on_answer)\n\ndef on_answer(self, f):\n    self.use(f.result())`, 6.78, 1.7, 5.95, 2.2, 15);
  key(s, ['**Why?** The answer is there, but the executor must deliver it. The executor is waiting inside **call()**. Each waits for the other: a **deadlock**.', 'All other callbacks of the node stop as well, and there is no error message.'], 0.6, 4.1, 5.95, 2.35, 17);
  key(s, ['**call_async** returns at once with a **future**, a receipt for an answer that will come. The executor is free and later calls **on_answer**.', 'Ask **service_is_ready()** first. A request to a missing service never gets an answer.'], 6.78, 4.1, 5.95, 2.35, 17);
  src(s, `Both versions tested with ROS 2 Lyrical. Advice: ${cites('ros2_docs_sync')}.`);

  // ──────────────── G4
  s = D.deep(
    'C1.G4',
    'Text left',
    'The executor works in rounds',
    [
      'You can estimate how long a callback waits in the worst case, and choose the executor that fits.',
      'The standard executor asks the middleware which entries are ready. It gets only yes or no for each topic, no order of arrival and no number.',
      'Then it works off this list in a fixed order, at most one message per subscription. **Only after the last one does it look again.**',
      'There is no priority: you cannot mark a callback as more important.',
    ],
    `ONE ROUND
The order in rclpy (Lyrical, read in the source, executors.py): first tasks that are not finished, then the "waitables" of all nodes (action servers and clients, events of the quality of service), then node after node its timers, subscriptions, guard conditions, clients, services. Inside each kind: the order in which you created them. This is how this version is written, no promise for the next one.

rclcpp: the same idea. Casini and others (ECRTS 2019) analysed the executor of that time and showed that messages can wait for a full round behind callbacks with "lower" importance. Later versions changed details, for example the special role of timers.

WHEN IS THE MESSAGE TAKEN? In rclpy (Lyrical) only when its callback has its turn, not at the look. So two cases must be kept apart. A topic that was EMPTY at the look is not on the list: a message that comes now waits for the next round. A topic that IS on the list and has not had its turn yet delivers what is in its queue at that moment. With a queue of one this can be a message that is newer than the look.

WHY ONLY YES OR NO? The interface between ROS 2 and the middleware is a "wait set". It wakes up when something is ready and marks what is ready.

A CONSEQUENCE: messages of two topics can be processed in another order than they arrived. Do not build a program that needs the order "first /a, then /b". Compare stamps instead.

The newer events executors keep a queue in the order of arrival. See the last slide of this item.`,
  );
  await fig(s, A + 'C1_part1_G4_round.png', 'Drawing: one round of the standard executor: sleep, look once, work the list off; first the actions of all nodes, then node after node timers, topics, guards, clients, services', {
    key: 'Two nodes in one process with one executor **share the same worker and the same list**.',
    src: `${cites('casini2019', 'ros2_docs_executors')}. Order in Python: source code of rclpy, Lyrical.`,
  });

  s = D.deep(
    'C1.G4',
    'Text left',
    'Two workers help only if both jobs may run together',
    [
      'A **callback group** says which callbacks may run at the same time. In a **mutually exclusive** group (the standard) only one runs. In a **reentrant** group, any of them, even the same one twice.',
      'All callbacks of a node are in one group until you say otherwise. A second worker then has nothing to do.',
      'In Python the lock of the interpreter (GIL) also slows the second worker. Work in NumPy or PyTorch frees the lock.',
    ],
    `CALLBACK GROUPS
Two groups are one way: each job in a mutually exclusive group of its own. One reentrant group for both jobs also lets them run together, but then the same callback can overlap with itself.

CODE
group = MutuallyExclusiveCallbackGroup()
self.create_subscription(Image, 'image', self.on_image, 1, callback_group=group)
executor = MultiThreadedExecutor(num_threads=2)
executor.add_node(node); executor.spin()

Keep a reference to the group (self.group = ...). In C++ a group that goes out of scope is deleted, and its callbacks are never called.

THE FOUR MEASUREMENTS (20 seconds each): safety check every 100 ms, slow job 350 ms once per second.
One worker 355 ms. Two workers with one group 456 ms. Two workers with two groups 105 ms. The same with a slow job in pure Python 120 ms.

WHY 456, MORE THAN WITH ONE WORKER? Once per second both timers are due at the same moment. If the check goes first, the gap is 350 ms. If the slow job goes first, the last check was 100 ms ago, and the gap is 100 + 350 = 450 ms. This is the calculated value. 456 ms is the longest gap that we measured in 20 s: a real computer adds some milliseconds.

THE PICTURE shows 1.6 of the 20 seconds, and the longest gap does not fall into this part. The number on the right belongs to the whole measurement. With two workers the order changes by chance. With one worker it follows the order in which the timers were created: when we created the slow timer first, all gaps were 442 to 465 ms.

LOCKS: as soon as two groups share a variable, you need a lock or another safe way to exchange it.`,
  );
  await fig(s, A + 'C1_part1_G4_gaps.png', 'Measured time lines of four variants: one worker, longest gap 355 ms; two workers with both jobs in one group 456 ms; two workers with two groups 105 ms; the same with a slow job in pure Python 120 ms', {
    key: '**Why up to 456 ms?** Both timers were due, and the slow job went first. The last check was already 100 ms old: 100 + 350 = 450 ms, and some milliseconds of the computer.',
    src: 'Own measurement: ROS 2 Lyrical, Python, four times 20 seconds.',
  });

  s = D.deep(
    'C1.G4',
    'Title only',
    'How long can a callback wait?',
    null,
    `A BOUND
ASSUMPTIONS: the times C contain everything that the callback waits for; the executor itself and other programs of the computer cost no time; no actions and no unfinished tasks in the list. Further: one executor with one thread, the wait set executor, at most one message of each callback per round, and no older message of the same topic in front (queue depth 1). C_j is the longest run time of callback j.

WHY? The worst moment to arrive is right after the look. Then the whole current round must finish: at most every callback once. Then the executor looks again, and in the new round the callbacks that stand before us run first.

EXAMPLE: safety 1 ms, camera 350 ms, map 20 ms. The safety subscription was created last, so camera and map stand before it.
This round: 1 + 350 + 20 = 371 ms. Next round before us: 350 + 20 = 370 ms. Together 741 ms. For the camera to be on both lists, a new picture must be ready every time. With one picture per second this does not happen, and 371 ms is closer to the truth. If the safety subscription is created first: 371 ms in every case.

With a depth of N messages, an older message of the same topic costs one more round each.

For chains over several nodes, reservations and priorities of the operating system see Casini and others (2019), and part 2, C1.4 and its Go deeper items.

So this is an estimate for the design. A guarantee for a safety case needs bounds for the executor and the operating system too.

PRACTICE: measure. The age of the stamp when the callback starts is one line of code. Write its maximum into the log every minute.`,
  );
  H.formula(s, 'C1_part1_eq_wait', ['**w** is the longest wait of callback i.', '**C** is the longest run time of a callback j.', 'One worker, queue depth 1, no other load.'], 0.6, 1.35, 12.13, 1.6, { fs: 24, split: 6.6, size: 17 });
  D.table(
    s,
    [
      ['Callback', 'Longest run time', 'Before the safety check?'],
      ['camera', '350 ms', 'yes, created earlier'],
      ['map', '20 ms', 'yes, created earlier'],
      ['safety check', '1 ms', ''],
    ],
    { x: 0.6, y: 3.15, w: 7.2, colW: [1.9, 2.0, 3.3], fs: 16.5, rowH: [0.48, 0.48, 0.48, 0.48] },
  );
  key(s, ['This round: 350 + 20 + 1 = 371 ms', 'Next round, before us: 350 + 20 = 370 ms', '**Together at most 741 ms.** If the safety check is created first, the second line is 0.'], 8.0, 3.15, 4.73, 1.92, 16.5);
  key(s, '**What helps, in this order:** make the slow callback short, give it a group and a worker of its own, or move it into its own process. A faster computer comes last.', 0.6, 5.3, 12.13, 1.1, 17.5);
  src(s, `Own estimate for the standard executor. An analysis with chains and priorities, for the executor of 2019: ${cites('casini2019')}.`);

  s = D.deep(
    'C1.G4',
    'Title only',
    'Which executor?',
    null,
    `CHOOSING
rclcpp in Lyrical has SingleThreadedExecutor, MultiThreadedExecutor and the new EventsCBGExecutor. The release notes name 10 to 15 percent less processor load for the new one (read in December 2026). It keeps the events in the order in which they came. If the node cannot keep up, this list grows without a limit.

rclpy has SingleThreadedExecutor and MultiThreadedExecutor, and as experiments rclpy.experimental.EventsExecutor (since Kilted) and rclpy.experimental.AsyncNode (new in Lyrical), in which callbacks are asyncio functions.

"Experimental" means that names and behaviour may change. Do not use them in a product without a test.

A SEPARATE PROCESS is a simple and strong answer: a crash stays separate, the operating system can give priorities, Python has no common lock. It costs memory, and large messages must be copied or go through shared memory.

PRIORITIES: no executor in the table knows them. If the safety check must win, give it its own thread or process with a priority of the operating system (part 2, C1.4).

StaticSingleThreadedExecutor of older tutorials is gone: its idea went into the normal one.`,
  );
  D.table(
    s,
    [
      ['Choice', 'Order of the callbacks', 'Use it for'],
      ['**Single-threaded**', 'round by round, one worker', 'the first choice, short callbacks'],
      ['**Multi-threaded**', 'round by round, several workers', 'one slow callback in a group of its own'],
      ['**Events executor**, C++', 'in the order of arrival', 'many small callbacks, 10 to 15 % less load'],
      ['**AsyncNode**, Python, experimental', 'asyncio decides at each “await”', 'waiting for services or the web'],
      ['**A process of its own**', 'the operating system decides', 'heavy work, safety, unsafe libraries'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.9, 4.0, 4.23], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, 'None of them knows priorities. **If one callback must always win, give it its own thread or process** and let the operating system prefer it. Part 2 shows how.', 0.6, 5.2, 12.13, 1.2, 18);
  src(s, `${cites('lyrical_notes', 'ros2_docs_executors')}.`);

  // ──────────────── G5
  s = D.deep(
    'C1.G5',
    'Title only',
    'Names and numbers at the start of a node',
    null,
    `OPTIONS AT THE START
You can put the same program into another robot, another network and another set of numbers without touching its code.

Everything after --ros-args is read by ROS 2 and not by your program. := has a colon.

We tested the lines with the battery node: /robot1/battery and /robot1/power appeared in the lists, and a parameter file changed stop_at to 1.5.

KINDS OF NAMES
scan: relative, the namespace is put in front.
/scan: absolute, stays as it is.
~/state: private, becomes /safety_stop/state.

FRAMES HAVE NO NAMESPACE: two robots with a frame base_link in one tf tree get mixed up. robot_state_publisher has the parameter frame_prefix for this. Or give each robot its own /tf topic by remapping /tf:=tf and /tf_static:=tf_static.

DOMAIN: nodes with different ROS_DOMAIN_ID do not see each other. Numbers from 0 to 101 are safe on all systems. The reason is the calculation of the network ports (part 2). A number is no lock: everybody can choose the same one.

ROS_AUTOMATIC_DISCOVERY_RANGE has the values SUBNET (standard), LOCALHOST, OFF, SYSTEM_DEFAULT. It limits only how nodes SEARCH for each other. With LOCALHOST, an address in ROS_STATIC_PEERS still opens a connection to another computer, also if the address stands only on the other side. Zenoh does not read these two variables. Source: the page "Improved dynamic discovery" of the ROS 2 documentation (Lyrical), read in December 2026.`,
  );
  D.table(
    s,
    [
      ['You want to', 'Write at the start', 'Result'],
      ['put a node into a namespace', '**--ros-args -r __ns:=/robot1**', '/robot1/voltage'],
      ['rename a topic', '**--ros-args -r voltage:=power**', '/power'],
      ['rename the node', '**--ros-args -r __node:=battery_left**', '/battery_left'],
      ['set one parameter', '**--ros-args -p stop_at:=0.8**', ''],
      ['load a file with parameters', '**--ros-args --params-file lab.yaml**', ''],
      ['separate two groups in a lab', '**ROS_DOMAIN_ID=7** in front of the command', 'no contact'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 5.6, 2.53], fs: 17, rowH: [0.48, 0.52, 0.52, 0.52, 0.52, 0.52, 0.52] },
  );
  D.code(s, `safety_stop:            # lab.yaml\n  ros__parameters:      # two underscores\n    stop_at: 0.6`, 0.6, 5.15, 5.95, 1.35, 15);
  key(s, ['**scan** is relative: the namespace is put in front.', '**/scan** is absolute: it stays as it is.', '**~/state** is private: /safety_stop/state.'], 6.78, 5.15, 5.95, 1.35, 16.5);
  src(s, `Domain numbers 0 to 101 are safe on all systems: ${cites('ros2_docs_domain')}. Options tested with ROS 2 Lyrical.`);

  s = D.deep(
    'C1.G5',
    'Text right',
    'A launch file, complete',
    [
      'The function **generate_launch_description** returns a list of things to start.',
      '**ExecuteProcess** starts any command. **Node** starts a node of a package and takes parameters, names and remappings.',
      '**respawn=True** starts a node again after a crash.',
      'Arguments make one file fit two cases: **use_sim:=true** on the command line, read with **LaunchConfiguration**.',
      'There are also launch files in XML and YAML, with fewer lines.',
    ],
    `LAUNCH FILE
This is the file post.launch.py from the folder ros2_version of the exercise, unchanged. It was run with ROS 2 Lyrical in December 2026. After that we corrected robot.py, and the new version has not run with ROS 2 yet. The two .py files stand beside it and are started with python3. In a package you would write Node(package=..., executable=...) for them too.

RESPAWN does not repair anything. A driver that crashes every minute is started every minute, and the watchdog stops the robot every minute. Write the crash into a log and repair it.

ORDER: do not try to start nodes in order with waiting times. Use managed nodes (C1.G1), or let each node wait for what it needs: client.wait_for_service, a transform with a timeout, a transient local map.

EVENT HANDLERS can start or stop something when a process ends: RegisterEventHandler with OnProcessExit. Useful for tests: start the simulator, run the test, stop everything, return the result (part 2, C1.7).

INCLUDING another file: IncludeLaunchDescription. Large robots have a tree of such files. Keep it flat, otherwise no one finds where a parameter is set.`,
  );
  D.code(
    s,
    `from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

urdf = open('post.urdf').read()

def generate_launch_description():
    return LaunchDescription([
        ExecuteProcess(cmd=['python3', 'robot.py']),
        ExecuteProcess(cmd=['python3', 'safety_stop.py',
            '--ros-args', '-p', 'stop_at:=0.8']),
        Node(package='robot_state_publisher',
             executable='robot_state_publisher',
             parameters=[{'robot_description': urdf}]),
    ])`,
    0.6, 1.35, 7.1, 4.9, 14,
  );

  s = D.deep(
    'C1.G5',
    'Title only',
    'A package, and the commands around it',
    null,
    `PACKAGES
A package is a folder with a fixed form: package.xml with name, version and dependencies, the code, the launch files, the settings. A workspace is the folder that holds your packages. colcon builds them.

WHAT BEGINNERS FORGET
1. "source install/setup.bash" in every new terminal. Without it: "package not found".
2. To build again after a change. With --symlink-install, changed Python files need no new build.
3. To enter the new node under entry_points in setup.py.

rosdep reads package.xml and installs what is missing. So write every dependency into it.

MORE COMMANDS
ros2 topic pub --once /voltage std_msgs/msg/Float32 "{data: 12.6}": send one message by hand.
ros2 interface show sensor_msgs/msg/LaserScan: the form of a message with its comments.
ros2 param dump /safety_stop: all parameters as a file.
ros2 node info /safety_stop: all topics and services of a node.
ros2 doctor: checks the installation and the network.

The folder tree is shortened.`,
  );
  shell(
    s,
    `mail_ws/src/mail_robot/
  package.xml        name, dependencies
  setup.py           which nodes exist
  mail_robot/
    safety_stop.py
    navigator.py
  launch/robot.launch.py
  config/lab.yaml
  test/test_safety.py`,
    0.6, 1.35, 5.6, 2.95, 14,
  );
  shell(s, `$ rosdep install --from-paths src -y\n$ colcon build --symlink-install\n$ source install/setup.bash\n$ ros2 run mail_robot safety_stop`, 0.6, 4.5, 5.6, 1.7, 14);
  D.table(
    s,
    [
      ['I want to', 'Command'],
      ['start a node, a robot', '**ros2 run**, **ros2 launch**'],
      ['see and measure topics', '**ros2 topic** list, echo, hz, bw, info -v'],
      ['send one message', '**ros2 topic pub --once**'],
      ['ask, order', '**ros2 service call**, **ros2 action send_goal**'],
      ['see the form of a message', '**ros2 interface show**'],
      ['read and set parameters', '**ros2 param** get, set, dump'],
    ],
    { x: 6.45, y: 1.35, w: 6.28, colW: [2.6, 3.68], fs: 16, rowH: [0.48, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  D.txt(s, 'In every new terminal: **source install/setup.bash**. Without it, ROS 2 does not find your package.', { x: 6.45, y: 5.75, w: 6.28, h: 0.75, fontSize: 17 });

  // ──────────────── G6
  s = D.deep(
    'C1.G6',
    'Text left',
    'A callback that waits for tf2 can block tf2',
    [
      'You know why a lookup fails, how exact its answer is, and what to do with moving frames and wrong clocks.',
      'The transform often arrives some milliseconds after the scan. So **lookup_transform** has a timeout.',
      'But with one worker, the waiting callback keeps the listener from receiving. It waits for nothing.',
      'Give the listener a thread: **TransformListener(buffer, None, spin_thread=True)**. Or use an executor with several threads and separate groups.',
    ],
    `MEASURED
A node publishes scans ten times per second and the matching transform 40 ms later. on_scan calls lookup_transform with the stamp of the scan and a timeout of 0.1 s.

One worker: 0 of 69 questions were answered. Every one waited the full 0.1 s.
Listener with its own thread: 80 of 80, with a mean wait of 69 ms. (The 40 ms, plus the time until the next transform that is younger than the scan.)

CODE
self.buffer = Buffer()
self.listener = TransformListener(self.buffer, None, spin_thread=True)
...
try:
    t = self.buffer.lookup_transform('map', scan.header.frame_id, scan.header.stamp, timeout=Duration(seconds=0.1))
except TransformException as e:
    self.get_logger().warning(str(e)); return

WITHOUT WAITING
- Python: "t = await buffer.lookup_transform_async(...)" in an async callback. wait_for_transform_async gives a future. The listener needs a callback group that is not blocked by the waiting callback.
- C++: tf2_ros::MessageFilter keeps the scan in a queue and calls you when scan and transform are both there. This is the usual way in C++.
- Or: put the scan into a small list and process the scan before. You are one period late and never wait.

The arguments are "target frame, source frame". Read it as: give me the data of the source, expressed in the target.`,
  );
  await fig(s, A + 'C1_part1_G6_waiting.png', 'Two measured time lines: with one worker the callback waits 0.1 seconds and gives up, 0 of 69 scans used; with a thread for the listener the transform arrives while the callback waits, 80 of 80 scans used', {
    key: '**0 of 69** or **80 of 80**: the code of the callback is the same. Only the thread of the listener differs.',
    src: 'Own measurement: ROS 2 Lyrical, Python.',
  });

  s = D.deep(
    'C1.G6',
    'Text left',
    'Between two entries tf2 takes a straight line',
    [
      'tf2 finds the two entries around the asked time. The place is a **straight line** between them, the orientation an even turn (**slerp**, see A2.7).',
      'A robot in a curve drives an arc. Arc and line are **at most v·|ω|·T²/8** apart, with the speed v, the turning speed ω and the time T between two entries, if v and ω stay the same.',
      'At 2 entries per second this is 46 mm, at 20 half a millimetre, at 50 less than a tenth. A laser scatters by some millimetres.',
    ],
    `INTERPOLATION
s = (t − t0) / (t1 − t0), place = (1 − s) p0 + s p1, orientation = slerp(q0, q1, s). See cache.cpp in geometry2.

DERIVATION: an arc with radius r = v/|ω| and angle φ = |ω|T has the height r(1 − cos(φ/2)). This is the exact value. Because 1 − cos(x) is never more than x²/2, the height is at most r φ²/8 = v|ω|T²/8.

MEASURED with the real tf2, 4,000 moments, v = 1 m/s, ω = 1.5 rad/s. At 2 per second: measured 46.3 mm, exact 46.3 mm, bound 46.9 mm. At 10 per second: measured 1.87 mm, bound 1.88 mm. At 50 per second: 0.075 mm. The error of the angle is zero when the robot turns evenly.

ASSUMPTION: speed v (forwards, not negative) and turning speed ω stay the same between two entries. |ω| means: without its sign. For ω = 0 the robot drives straight on, and the line is exact.

SO: choose the rate from the error that you can accept. At 20 per second it is 0.47 mm for this robot, less than the scatter of its laser. A higher rate still helps in another way: the newest entry is younger, so fewer questions about a new scan have to wait.

A legged robot or a drone shakes much faster. There, the time constant of the shaking decides.

The buffer keeps ten seconds by default. Buffer(cache_time=Duration(seconds=30)) changes it. With many frames at 1000 per second the memory grows.`,
  );
  await fig(s, A + 'C1_part1_G6_chord.png', 'Drawing: a robot drives a curve between two entries; tf2 takes the straight line; the largest error is 46 millimetres at 2 entries per second, 1.87 at 10 and 0.075 at 50');
  D.card(s, 5.7, 4.65, 7.03, 1.8);
  D.eq(s, 'C1_part1_eq_lerp', 5.95, 4.7, { fs: 18, w: 6.5, h: 0.85 });
  D.eq(s, 'C1_part1_eq_chord', 5.95, 5.6, { fs: 18, w: 6.5, h: 0.75 });
  src(s, `${cites('geometry2', 'foote2013')}. Errors measured with tf2 in ROS 2 Lyrical.`, 5.7, 6.55, 7.03);

  s = D.deep(
    'C1.G6',
    'Title only',
    'Two moments in one question: the fixed frame',
    null,
    `MOVING FRAMES
The robot saw a cup two seconds ago. It has driven on. Where is the cup now, seen from the gripper?

A plain lookup answers for one moment: where was the camera, seen from the gripper, two seconds ago. That is a different question.

THE LONG FORM has two times and a fixed frame: target frame gripper at the time now, source frame camera at the time of the picture, connected through a frame that does not move in between, usually odom.

In words: gripper(now) from odom, times odom from camera(then).

WHY odom, not map? The map frame can jump between the two moments when the localisation corrects itself. For a few seconds odom is better. For minutes take map.

ASSUMPTION: the cup stands still in the fixed frame. For a moving thing you need its motion as well (tracking, C3).

The same call removes the distortion of a scan from a moving 3D laser ("deskewing"): every point gets its own source time.

Names of the methods, checked in ROS 2 Lyrical: lookup_transform_full in Python, an overload of lookupTransform in C++.`,
  );
  D.code(
    s,
    `t = self.buffer.lookup_transform_full(
        target_frame='gripper', target_time=now,     # wanted: where, and when
        source_frame='camera',  source_time=stamp,   # seen: where, and when
        fixed_frame='odom', timeout=wait)            # stood still in between`,
    0.6, 1.35, 12.13, 1.75, 16,
  );
  [
    ['camera, 2 s ago', 'The cup was seen here.', X.S],
    ['odom', 'Did not move. The cup stands still in it.', X.A],
    ['gripper, now', 'The answer is needed here.', X.T],
  ].forEach((r, i) => {
    const x = 0.6 + i * 4.32;
    D.card(s, x, 3.35, 3.49, 1.45);
    D.txt(s, r[0], { x: x + 0.2, y: 3.45, w: 3.1, h: 0.45, fontSize: 19, bold: true, color: r[2] });
    D.txt(s, r[1], { x: x + 0.2, y: 3.92, w: 3.15, h: 0.8, fontSize: 16.5 });
    if (i < 2) D.line(s, x + 3.53, 4.07, x + 4.28, 4.07, { arrow: true, w: 3, color: X.INK });
  });
  key(s, ['A plain lookup asks about **one** moment. If the robot has moved between seeing and grasping, it gives the wrong answer without an error.', 'For seconds take **odom** as the fixed frame, because **map** may jump. For minutes take **map**.'], 0.6, 5.05, 12.13, 1.4, 17.5);
  src(s, `Method tested in ROS 2 Lyrical. Source: ${cites('geometry2')}.`);

  s = D.deep(
    'C1.G6',
    'Title only',
    'When tf2 refuses: read the numbers in the message',
    null,
    `ERROR MESSAGES
Read the two times in the message and calculate the difference first. Its size tells the reason.

SMALL, up to about 0.1 s, future: the transform is still on its way. Timeout, or a listener with its own thread.
SECONDS, future or past: two clocks. Compare "date +%s.%N" on both computers, install chrony, or PTP for less than a millisecond (A3).
HOURS OR DAYS: a recording against the clock of today. MORE THAN A BILLION SECONDS: simulated time, which begins at 0, against the clock of today, which counts from 1970. In both cases: Set use_sim_time to true in ALL nodes, also in RViz, and play the bag with --clock.
"not part of the same tree": an arrow is missing. ros2 run tf2_tools view_frames.
"does not exist": misspelled frame, or its publisher has not started. Frame names have no slash at the beginning.
"Two or more unconnected trees": two roots.

THE TEN SECONDS are the memory of one listener, and it begins when the listener starts. A question succeeds only if every moving arrow on the way has entries around this moment.

STATIC FRAMES: /tf_static is transient local and sent once. Its transforms are valid for all times, also for the future. A frame that never moves belongs there. If you publish it on /tf at 10 per second, a lookup for a new scan has to wait until an entry has come that is as new as the scan. Questions about older moments, and for "the newest", are answered at once. /tf_static must have arrived once at the listener: before that, there is no answer either.

STAMP ZERO in lookup_transform means "the newest common time of all arrows on the way". Good for a display, wrong for a measurement.

"extrapolation into the past" right after the start: the scan is older than the first transform. Harmless. Leave the first scans out.`,
  );
  D.table(
    s,
    [
      ['What the message says', 'Likely reason', 'What to do'],
      ['into the future, by **less than 0.1 s**', 'the transform is still on its way', 'timeout, own thread for the listener'],
      ['into the future, by **some seconds**', 'two computers, two clocks', 'synchronise the clocks'],
      ['times differ by **hours or years**', 'recorded or simulated time against today', '**use_sim_time** in all nodes, --clock'],
      ['into the past, only at the start', 'scan older than the first entry', 'leave out the first scans'],
      ['**not part of the same tree**', 'one arrow is missing', '**view_frames**'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.3, 4.1, 3.73], fs: 17, rowH: [0.5, 0.62, 0.62, 0.62, 0.62, 0.62] },
  );
  key(s, '**Frames that never move belong on /tf_static.** They are sent once. When the listener has them, they are valid for every moment.', 0.6, 5.2, 12.13, 1.2, 18);
  src(s, `Messages produced with ROS 2 Lyrical. Source: ${cites('geometry2')}.`);

  // ──────────────── G7
  s = D.deep(
    'C1.G7',
    'Text left',
    'Inside an MCAP file',
    [
      'You can open a bag without ROS, keep only the last minutes, and repeat a replay with the same result.',
      'The file format is **MCAP**. Messages stand in **chunks**, in the order in which they were received. An index at the end tells where each topic and each second is (standard setting of ROS 2).',
      'The text of every message type is stored in the file. So a program can read it years later, without your package.',
      'If the robot loses power, the index is missing. **mcap recover** can rebuild it from the chunks.',
    ],
    `MCAP
Parts: magic bytes, header, data section with schemas, channels, chunks and message indexes, then the summary with statistics and the chunk index, footer, magic bytes.

Chunks and index are optional in the format. The preset fastwrite writes neither, to save work. Then a reader must go through the whole file, and mcap recover or ros2 bag convert adds the index later.

A bag is a folder: one or more .mcap files and metadata.yaml. ros2 bag reindex makes the yaml file again.

READ IT IN PYTHON WITHOUT ROS
pip install mcap mcap-ros2-support
from mcap_ros2.reader import read_ros2_messages
for m in read_ros2_messages('drive_0.mcap', topics=['/scan']): print(m.log_time_ns, m.ros_msg.ranges[180])

TWO TIMES are stored for each message: received (log time) and sent (publish time). Neither is the stamp of the measurement. For the analysis of a sensor use header.stamp.

COMPRESSION, measured with a second recording of the same kind, 1,356 kB: the preset zstd_fast gives 192 kB, zstd_small 152 kB. The scans are simulated and contain less noise than real ones, so real data shrink less. Compressed pictures do not shrink again.

SQLite was the standard format up to Humble.`,
  );
  await fig(s, A + 'C1_part1_G7_mcap.png', 'Drawing: an MCAP file from the first byte to the last: head, chunks with messages, index, end; a chunk contains schema, channel, messages and can be compressed', {
    key: 'Measured with a recording of 1,356 kB. The preset **zstd_fast** makes 192 kB of it, **zstd_small** 152 kB. Real scans contain more noise and shrink less.',
    src: `${cites('mcap_spec')}. Sizes: own measurement.`,
  });

  s = D.deep(
    'C1.G7',
    'Title only',
    'Record all day, keep the interesting minutes',
    null,
    `OPTIONS OF RECORD
Commands for a robot in daily use:

RING: ros2 bag record --all --max-bag-duration 60 --max-bag-files 11 --repeat-transient-local /tf_static=5. --max-bag-files is new in Lyrical.
WHY 11 FILES FOR TEN MINUTES? The newest file is not full. When it begins, the oldest one is deleted. Ten files would hold between nine and ten minutes.
WHY THE THIRD OPTION? /tf_static is sent once, at the start. It stands in the first file, and the ring deletes this file after eleven minutes. Then the scans have no place any more. The option writes the last messages of /tf_static again at the start of every file. Our robot has two writers of /tf_static, so one message is not enough: the number 5 gives room for five. Do the same for /map, or use --repeat-all-transient-local 5 for all such topics. It works for the snapshot too. Then test it: play one middle file alone and look at the tree of the frames. (Options read in the documentation and the source of rosbag2, Lyrical. We have not run the ring.)

SNAPSHOT, another mode and no part of the ring: ros2 bag record --all --snapshot-mode keeps the messages only in memory. The service /rosbag2_recorder/snapshot writes them to the disk. Call it from the node that notices the problem.
HOW LONG IS THE MEMORY? 100 MB if you change nothing. For our robot without a camera this is about half an hour, for one raw camera with 83 MB per second only 1.3 seconds. Set --max-cache-size in bytes, or --max-cache-duration in seconds.

SPLIT: --max-bag-size in bytes or --max-bag-duration in seconds. A file that is cut off by a power loss is then small.

WHAT ELSE CAN BE RECORDED: services (--all-services, or --services with names) and actions (--all-actions, or --actions with names). Both are seen only if "introspection" is switched on in the client and in the server. The setting is "contents": with "metadata" the times are recorded, but not the data. (Page "Recording and playing back data" of the ROS 2 documentation.)

LOST MESSAGES: the recorder reports them at the end and, new in Lyrical, on the topic events/rosbag2_messages_lost. Check this number before you trust a recording. If it is not zero: less data, a faster disk, or the preset fastwrite. This preset leaves out checksums, chunks and the index. It makes losses less likely, and it does not exclude them. Convert the file afterwards: ros2 bag convert.

QUALITY OF SERVICE: the recorder takes what the writers offer. For a mixture of offers, give it a file: --qos-profile-overrides-path.

Record /rosout too. And write the version of your software into the name of the bag.`,
  );
  D.table(
    s,
    [
      ['You want', 'Option of ros2 bag record'],
      ['the last ten minutes, on the disk', '**--max-bag-duration 60 --max-bag-files 11**'],
      ['the fixed frames in every file of this ring', '**--repeat-transient-local /tf_static=5**'],
      ['the last megabytes in memory, written on request', '**--snapshot-mode**, then call the service **snapshot**'],
      ['small files', '**--storage-preset-profile zstd_fast**'],
      ['less work while recording a lot of data', '**--storage-preset-profile fastwrite**, convert later'],
      ['requests, goals and results too', '**--all-services**, **--all-actions** (switch on introspection)'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [5.4, 6.73], fs: 17, rowH: [0.46, 0.53, 0.53, 0.53, 0.53, 0.53, 0.53] },
  );
  key(s, ['**On the disk:** start the ring in the morning, and stop it when something has happened. **In memory:** the node that notices the problem calls **snapshot**. 100 MB hold only 1.3 s of raw pictures.', 'Look at the number of lost messages before you trust a recording.'], 0.6, 5.2, 12.13, 1.2, 17.5);
  src(s, `${cites('rosbag2_readme')}. New in Lyrical: ${cites('lyrical_notes')}.`);

  s = D.deep(
    'C1.G7',
    'Title only',
    'Is a replay the same every time?',
    null,
    `REPEATABLE REPLAY
Two runs of the same bag are not the same run. The player sends the messages with real pauses, your computer has other work, and the executor takes the messages in rounds (C1.G4).

OUR TEST: the recording with 218 scans, played to a node that decides when to stop. Three times at 4 times the speed: all 218 scans, the same decisions. Three times at 20 times the speed: in one run 20 of the 218 scans did not arrive. We did not measure why. A queue that ran over is a likely reason, the search for each other at the start is another one. The decisions happened to be the same.

WHICH SCANS ARE MISSING? The number alone does not say it. The program part1_replay_check.py now prints the stamps of the first and last scan and every hole in between, and it gives the times as recorded stamps. (In our test it counted from the first scan that arrived. If the first scans are lost, such times are shifted. The new version was tested without ROS only.)

FOR A TEST THAT MUST GIVE THE SAME RESULT, do not use the player. Open the file with rosbag2_py or mcap, take the messages one after the other in the order of the file, and call the function of your node directly. No network, no executor, no clock. It is also much faster. Part 2 (C1.7) uses this for automatic tests.

This works only if your function takes the time from the messages. A program that calls time.time() inside gives a different result every day.

--message-order chooses between the order of arrival and the order of sending. --start-offset skips the first seconds. -r changes the speed. --remap /cmd_vel:=/cmd_vel_old keeps the old commands apart from the new ones. Forget it, and old and new commands are mixed on one topic.`,
  );
  D.table(
    s,
    [
      ['Speed of the replay', 'Scans received (of 218)', 'Stop decisions'],
      ['4 ×, three runs', '218, 218, 218', 'the same'],
      ['20 ×, three runs', '218, 218, [[a|198]]', 'the same, but by chance'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [4.0, 4.4, 3.73], fs: 18, rowH: [0.5, 0.6, 0.6] },
  );
  key(s, ['**With the player**', '**use_sim_time** in all nodes, and **--clock** at the player.', '**--remap /cmd_vel:=/cmd_vel_old**, otherwise old and new commands stand on one topic.', 'Count the received messages. If some are missing, look which ones: first, last or in between.'], 0.6, 3.3, 5.95, 3.1, 17);
  key(s, ['**Without the player**', 'Read the file in Python (**mcap** or **rosbag2_py**) and call your function for each message, in the order of the file.', 'No network, no executor, no clock: the same result every time, and faster than real time. This is how automatic tests work (C1.7).'], 6.78, 3.3, 5.95, 3.1, 17);
  src(s, 'Own test with ROS 2 Lyrical (part1_replay_check.py).');

  // ──────────────── G8
  s = D.deep(
    'C1.G8',
    'Title only',
    'All settings of a topic',
    null,
    `ALL POLICIES
You can set every quality of service policy, predict whether two nodes connect, and calculate the age of the data in a queue.

Column "compared": is this policy compared between writer and reader when they meet?

HISTORY AND DEPTH: keep last N, or keep all (up to the limits of the middleware). The writer has a queue too. For reliable topics it holds the messages that may have to be sent again.

LIFESPAN: a message older than this is thrown away, even if it is still waiting. Useful for commands: a "drive" that is older than 0.2 s must not arrive.

DEADLINE: the writer promises a message at least every T. If one is late, both sides can get an event.

LIVELINESS: how does the reader know that the writer is alive? ROS 2 says "system default" here, and the middleware decides. Fast DDS takes AUTOMATIC. AUTOMATIC: the process lives. MANUAL_BY_TOPIC: the writer must say so again and again, by publishing or by an own call. The second one also notices a node that hangs.

READY SETS: sensor data (best effort, volatile, last 5), system default (whatever the middleware does), services (reliable, volatile, last 10), parameters (last 1000). The standard for topics is reliable, volatile, last 10, no deadline.

CHANGE FROM OUTSIDE: a node that allows it (QoSOverridingOptions) reads parameters such as qos_overrides./scan.subscription.reliability.`,
  );
  D.table(
    s,
    [
      ['Setting', 'Question', 'Choices (standard in bold)', 'Compared?'],
      ['**Reliability**', 'May a message get lost?', '**reliable**, best effort', 'yes'],
      ['**Durability**', 'Does a late reader get the last ones?', '**volatile**, transient local', 'yes'],
      ['**History, depth**', 'How many may wait?', 'keep last N (**10**), keep all', 'no'],
      ['**Deadline**', 'How long between two messages?', '**none**, or a time', 'yes'],
      ['**Lifespan**', 'When is a message too old?', '**never**, or a time', 'no'],
      ['**Liveliness, lease**', 'How does the writer show that it lives?', '**automatic** *, by topic; a time', 'yes'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.6, 4.3, 3.73, 1.5], fs: 17, rowH: [0.48, 0.54, 0.54, 0.54, 0.54, 0.54, 0.54] },
  );
  D.code(s, `q = QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT,\n               deadline=Duration(seconds=0.3))\nself.create_subscription(LaserScan, 'scan', self.on_scan, q)`, 0.6, 5.35, 12.13, 1.15, 15);
  src(s, `* set by the middleware, here Fast DDS. ${cites('ros2_docs_qos')}.`);

  s = D.deep(
    'C1.G8',
    'Title only',
    'Request and offer: when do two nodes connect?',
    null,
    `REQUEST VERSUS OFFERED
We tested 38 pairs of settings with ROS 2 Lyrical and Fast DDS (part1_after_audit.py): a writer and a reader run for 1.5 seconds, and we look whether messages arrive. The function qos_check_compatible of rclpy gives the same answer for all of them.

THE RULE FOR TIMES: the writer must promise at least as often as the reader demands. "None" means "I promise nothing", and this is less than every number.

Tested: offer 0.3 s, demand 0.1 s: no. Offer none, demand 0.1 s: no. Offer 0.1 s, demand 0.3 s: yes. Offer 0.1 s, demand none: yes.

A TRAP: you add a deadline to your reader, to notice a dead laser. The laser driver promises none. The two do not connect at all, and your robot is blind because of a safety function. Check with topic info -v, or use an own timer as in C1.G1, which needs no promise of the driver.

THE MOST TOLERANT READER: best effort, volatile, no deadline, liveliness automatic, no lease. No writer is refused because of its settings (name and type must match too). The command line tools choose this way, by looking at the offers first.
THE MOST GENEROUS WRITER: reliable, transient local.

Zenoh as middleware (rmw_zenoh) does not refuse a mismatch in the same way as DDS. Test it again when you change the middleware (part 2).`,
  );
  D.table(
    s,
    [
      ['Setting', 'Connected, if the writer offers', 'Example that is refused'],
      ['**Reliability**', 'reliable, or best effort is wanted', 'best effort → reliable'],
      ['**Durability**', 'transient local, or volatile is wanted', 'volatile → transient local'],
      ['**Deadline**', 'at most the wanted time', 'none → 0.1 s,  0.3 s → 0.1 s'],
      ['**Liveliness**', 'at least the wanted kind', 'automatic → by topic'],
      ['**Lease**', 'at most the wanted time', 'none → 0.3 s'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 5.6, 4.33], fs: 17.5, rowH: [0.5, 0.6, 0.6, 0.6, 0.6, 0.6] },
  );
  key(s, ['[[a|A trap]]', 'You add a deadline to your reader, to notice a dead laser. The driver promises none, so the two do not connect. The robot is blind **because of** the safety function.'], 0.6, 5.0, 7.4, 1.45, 16.5);
  key(s, ['**Most tolerant reader:** best effort, volatile, no deadline, automatic, no lease. It accepts the settings of every writer.'], 8.2, 5.0, 4.53, 1.45, 16.5);
  src(s, `Rule: ${cites('ros2_docs_qos')}. All rows tested with ROS 2 Lyrical and Fast DDS.`);

  s = D.deep(
    'C1.G8',
    'Text left',
    'The age of data in a full queue',
    [
      'A writer has the period **T**. The reader needs longer than T for each message. After a while its queue of depth **N** is always full.',
      'The oldest message in it is between (N − 1)·T and N·T old when the reader takes it. If the two rhythms are not coupled, the average is in the middle.',
      'N = 10, T = 100 ms: calculated 950 ms, measured 956. N = 5: 450 and 450. N = 1: 50 and 50.',
      'How slow the reader is hardly matters for the age. It sets how many messages are lost.',
    ],
    `DERIVATION
The queue is full, a new message arrives every T and pushes out the oldest. So the N messages in it have the ages a, a + T, ..., a + (N − 1)T, where a is the age of the newest, between 0 and T. The reader takes the oldest: a + (N − 1)T. ASSUMPTION: the two rhythms are not coupled. Then a is spread evenly, on average T/2. Together (N − 1/2) T. With coupled rhythms, for example a reader that needs exactly 2 T and starts with the writer, a is always the same, and the age is somewhere between (N − 1) T and N T.

FILLING: the queue grows with the difference of the rates. Here 10 messages per second come in and 1/0.15 = 6.7 go out. 3.3 messages per second stay, so N = 10 is full after 3 seconds.
THE SLOPE OF THE CURVE is another number. Every 0.15 s the reader takes the next scan, and this one was measured only 0.10 s later than the scan before. So the age grows by 0.05 s in 0.15 s: one third of a second per second. After 3 seconds this is 1 s.

LOSS: 1 − 6.7/10 = one third of all scans, for every N.

THE WRITER'S QUEUE adds to this for reliable topics on a bad network: it keeps the messages that must be sent again.

SO WHY NOT ALWAYS 1? For a stream of which only the newest matters: yes. If two messages can arrive close together and both are needed, for example /tf from several writers, 1 is too short. tf2 uses 100.

A depth of 1 does not make the reader faster. It makes the data fresh.`,
  );
  await fig(s, A + 'C1_part1_G8_age.png', 'Measured curves: age of the scan when it is read, over 11 seconds, for a queue of depth 10 (rises to about 950 milliseconds), 5 (about 450) and 1 (about 50)');
  D.card(s, 5.7, 5.1, 7.03, 1.35);
  D.eq(s, 'C1_part1_eq_age', 5.85, 5.1, { fs: 24, w: 3.2, h: 1.35 });
  D.txt(s, 'N: depth of the queue. T: time between two messages. In a robot at 1 m/s, one second is one metre.', { x: 9.2, y: 5.1, w: 3.4, h: 1.35, fontSize: 16, valign: 'middle' });
  src(s, 'Own measurement: ROS 2 Lyrical, Python, scan every 0.10 s, reader 0.15 s.', 5.7, 6.55, 7.03);

  s = D.deep(
    'C1.G8',
    'Title only',
    'Let ROS 2 call you when something is wrong',
    null,
    `EVENTS
A subscription can have callbacks for events: deadline missed, liveliness changed, incompatible QoS, message lost, matched. A publisher has: deadline missed, liveliness lost, incompatible QoS, matched.

TESTED with C1/C1_ros2_programs/part1_G8_events.py and a laser program that promises a deadline of 0.3 s and dies after 2.5 s. The reader is called every 0.3 s from then on, until the program ends: "late: 1 times", "late: 2 times", ...

With a laser program that promises no deadline, the event incompatible_qos comes at once, and no data.

THE EVENT COMES THROUGH THE EXECUTOR. If the worker is busy, the event waits like every callback. So a deadline event does not replace a watchdog in the base driver.

WHICH WAY TO NOTICE SILENCE?
- own timer that checks the age (C1.G1): works with every writer, five lines.
- deadline: no own code for the time, but both sides must agree.
- liveliness with "manual by topic": also notices a node that hangs but still exists.
- in the base driver: the last line, always needed. But it hears only the silence of the commands. The safety node of C1.G1 goes on sending zeros when the laser is dead, and other nodes go on sending old speeds: in both cases the base driver notices nothing.

matched tells when a reader has found a writer. With it, a node can wait until the laser is there.`,
  );
  D.code(
    s,
    `events = SubscriptionEventCallbacks(
    deadline=lambda e: log.warning(
        f'late: {e.total_count} times'),
    incompatible_qos=lambda e: log.error(
        'settings do not match'))
q = QoSProfile(depth=5, deadline=Duration(seconds=0.3),
    reliability=ReliabilityPolicy.BEST_EFFORT)
self.create_subscription(LaserScan, 'scan',
    self.on_scan, q, event_callbacks=events)`,
    0.6, 1.35, 7.4, 2.75, 14,
  );
  shell(s, `# laser program dies\n[WARN] [watch]: late: 1 times\n[WARN] [watch]: late: 2 times\n[WARN] [watch]: late: 3 times`.replace('# laser program dies\n', ''), 8.2, 1.35, 4.53, 1.3, 14);
  key(s, 'The laser promises 0.3 s and dies. The reader is called every 0.3 s.', 8.2, 2.8, 4.53, 1.3, 17);
  D.table(
    s,
    [
      ['How to notice silence', 'Strong side', 'Weak side'],
      ['own timer in the reader', 'works with every writer', 'your own code'],
      ['**deadline**', 'no own clock', 'the writer must promise it'],
      ['**liveliness**, by topic', 'also finds a node that hangs', 'the writer must report again and again'],
      ['watchdog in the base driver', 'finds a dead sender of commands', 'deaf if the sender goes on without scans'],
    ],
    { x: 0.6, y: 4.3, w: 12.13, colW: [3.6, 4.1, 4.43], fs: 16, rowH: [0.42, 0.44, 0.44, 0.44, 0.44] },
  );
  src(s, `Tested with ROS 2 Lyrical. Events: ${cites('ros2_docs_qos')}.`);
};
