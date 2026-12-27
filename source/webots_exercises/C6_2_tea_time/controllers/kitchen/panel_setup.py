"""What the control panel in the browser shows. You do not need to change this file."""
from panel import Choice, Experiment, Line, Map, Panel, Plot, Several, Switch, Track, Value
from tools import MAP, floor_plan

TEA = ["teabag in cup", "hot water in cup"]
TIDY = TEA + ["cupboard closed", "kettle at stove"]
MILK = TEA + ["milk in cup", "cupboard closed", "fridge closed", "milk at fridge", "kettle at stove"]

panel = Panel(
    lecture="C6, part 2",
    title="Tea time",
    text="A kitchen robot with one hand makes tea. Nobody has written down the steps. You say **what should be true at the end**, and a planner finds the way. "
         "A board in Webots shows the plan and what the robot **believes**.",
    delivered={"GOAL": ["teabag in cup", "hot water in cup"], "ELBOW": False, "SURPRISE": False, "REPLAN": False, "GUESTS": 1, "PLAN_FILE": "", "CHECK": True},
    parameters=[
        Several("GOAL", "What should be true at the end", TEA + ["milk in cup", "cupboard closed", "fridge closed", "milk at fridge", "kettle at stove", "hand empty"],
                help="For one guest. With 2 or 3 guests the goal is a teabag and hot water in every cup."),
        Switch("ELBOW", "Elbow", help="The robot can close a door with a full hand."),
        Switch("SURPRISE", "Surprise", help="Somebody has put the cup into the sink. The robot does not know it."),
        Switch("REPLAN", "Plan again", help="If a step fails, the robot looks around and makes a new plan."),
        Choice("GUESTS", "Guests", {1: "1", 2: "2, only plan", 3: "3, only plan"}, help="With 2 or 3 guests the robot does not move, and the switches for surprises change nothing. Planning for 3 takes some seconds."),
        Choice("PLAN_FILE", "Who makes the plan", {"": "The planner", "good.txt": "good.txt, a plan that works", "closed_door.txt": "closed_door.txt", "two_hands.txt": "two_hands.txt",
                                                   "new_skill.txt": "new_skill.txt", "forgot.txt": "forgot.txt", "almost.txt": "almost.txt",
                                                   "my_plan.txt": "my_plan.txt, your own"}, help="The files are in the folder plans. They are plans for one guest."),
        Switch("CHECK", "Obey the checker", help="Off: the robot starts even if the checker refuses the plan. Only for the simulation."),
    ],
    experiments=[
        Experiment("One cup of tea", "Teabag and hot water should be in the cup. Write the plan on paper, step by step. How long is it?",
                   {}, answers=["About 10 steps", "About 20 steps", "About 40 steps"],
                   look="the board in Webots: green is done, orange is now, grey is still to come.",
                   after="Read \"Left behind\". Did the robot do something wrong, or did you forget to ask for something?"),
        Experiment("A tidy kitchen", "The cupboard should be closed, too, and the kettle on the stove. How many steps more?",
                   {"GOAL": TIDY}, answers=["2", "4", "8"],
                   look="when the robot closes the cupboard.",
                   after="Closing and putting down are two steps. What are the others for?"),
        Experiment("The elbow", "The same goal, but now the robot can close a door with a full hand. One action needs one sentence less. What changes?",
                   {"GOAL": TIDY, "ELBOW": True}, answers=["Nothing", "One step less", "Four steps less"],
                   after="What does the robot hold when it closes the cupboard? Which walk is gone?"),
        Experiment("The cup is in the sink", "The robot believes that the cup is in the cupboard. What does it do when it does not find it?",
                   [("without a look", {"SURPRISE": True}), ("look and plan again", {"SURPRISE": True, "REPLAN": True})],
                   answers=["It stops at the first failure", "It plays the rest of its plan", "It searches for the cup"],
                   look="the two curves: what the robot believes, and what is true.",
                   after="Which step was the first one that failed? And how did the robot find out where the cup is?"),
        Experiment("More guests", "Tea for one guest: the planner looks at about 2,600 states. How many for two guests, and for three?",
                   [("two guests", {"GUESTS": 2}), ("three guests", {"GUESTS": 3})],
                   answers=["5,200 and 7,800", "10,000 and 40,000", "25,000 and 280,000"],
                   look="the column \"States\". The robot does not move.",
                   after="By which factor does the number grow with each guest? What does this mean for ten guests?"),
        Experiment("Somebody else's plan", "The names on the buttons are files in the folder plans. Open them and read. Which step is wrong? Find it before the checker does.",
                   [("closed_door", {"PLAN_FILE": "closed_door.txt"}), ("two_hands", {"PLAN_FILE": "two_hands.txt"}),
                    ("new_skill", {"PLAN_FILE": "new_skill.txt"}), ("forgot", {"PLAN_FILE": "forgot.txt"}),
                    ("almost", {"PLAN_FILE": "almost.txt"}), ("closed_door, unchecked", {"PLAN_FILE": "closed_door.txt", "CHECK": False}),
                    ("two_hands, unchecked", {"PLAN_FILE": "two_hands.txt", "CHECK": False}), ("new_skill, unchecked", {"PLAN_FILE": "new_skill.txt", "CHECK": False}),
                    ("forgot, unchecked", {"PLAN_FILE": "forgot.txt", "CHECK": False}), ("almost, unchecked", {"PLAN_FILE": "almost.txt", "CHECK": False})],
                   after="One of the refused plans makes tea all the same. Which one, and is the checker too strict?"),
        Experiment("Your own plan, or a chatbot", "Now you are the planner. How many rounds with the checker does your plan need?",
                   [("check my_plan.txt, tea", {"PLAN_FILE": "my_plan.txt"}), ("check my_plan.txt, with milk, tidy", {"GOAL": MILK, "PLAN_FILE": "my_plan.txt"}),
                    ("the planner, with milk, tidy", {"GOAL": MILK})],
                   answers=["None, it works at once", "One or two", "More than two"],
                   task="Write your plan into **plans/my_plan.txt**, one action in each line, and save the file. Or give the text in the README to a chatbot and copy its answer "
                        "into this file. If the checker refuses the plan, repair it and run it again.",
                   after="How long is your plan, and how long is the plan of the planner?"),
    ],
    live=[Value("now", "The robot is busy with"), Value("steps", "Steps", "", 0), Value("failed", "Failed", "", 0)],
    plots=[
        Map(MAP, x=(-0.5, 4.8), y=(-0.2, 3.8), tracks=[Track("x", "y", "Way of the robot")], drawing=floor_plan(False)),
        Plot("How much of the goal is true?", [Line("believed", "the robot believes", "think"), Line("really", "really", "ok")], unit="%", y=(0, 100)),
    ],
    results=[Value("end", "End"), Value("steps", "Steps", "", 0), Value("failed", "Failed", "", 0), Value("states", "States"), Value("metres", "Way", "m", 1),
             Value("time", "Time", "s", 0), Value("left", "Left behind")],
)
