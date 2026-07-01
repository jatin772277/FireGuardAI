"""
resource_allocator.py

FireGuard Decision Support System

This module is responsible for

• Resource Allocation
• Dynamic Resource Scaling
• Priority Based Action Planning
• Emergency Status
• Decision Report Generation
"""
from dataclasses import dataclass 
import heapq
import random
@dataclass 
class ResourceAllocation:
    fire_trucks : int
    fire_fighters : int
    drones : int
    helicopters : int
    ambulances : int
    control_teams : int

@dataclass
class AvailableResources:
    fire_trucks: int
    fire_fighters: int
    drones: int
    helicopters: int
    ambulances: int
    control_teams: int
    
RESOURCE_PRIORITY = {
    "fire_trucks": 1,
    "fire_fighters": 1,
    "ambulances": 2,
    "control_teams": 3,
    "helicopters": 4,
    "drones": 5
}
RESOURCE_DATABASE = {
    "No Fire": ResourceAllocation(
        fire_trucks=0,
        fire_fighters=0,
        drones=0,
        helicopters=0,
        ambulances=0,
        control_teams=0
    ),

    "Low": ResourceAllocation(
        fire_trucks=1,
        fire_fighters=6,
        drones=1,
        helicopters=0,
        ambulances=0,
        control_teams=1
    ),

    "Moderate": ResourceAllocation(
        fire_trucks=2,
        fire_fighters=12,
        drones=2,
        helicopters=1,
        ambulances=1,
        control_teams=2
    ),

    "High": ResourceAllocation(
        fire_trucks=4,
        fire_fighters=22,
        drones=3,
        helicopters=2,
        ambulances=2,
        control_teams=3
    ),

    "Extreme": ResourceAllocation(
        fire_trucks=6,
        fire_fighters=40,
        drones=5,
        helicopters=4,
        ambulances=3,
        control_teams=5
    )
}
EMERGENCY_STATUS = {
    "No Fire":"NORMAL",
    "Low":"OBSERVATION",
    "Moderate":"ALERT",
    "High":"EMERGENCY",
    "Extreme":"CRITICAL"
}
ACTION_DATABASE = {

"No Fire":[

"Continue routine satellite monitoring.",
"Store current wildfire prediction report.",
"No emergency deployment required.",
"Update weather observations every 6 hours.",
"Maintain communication with forest stations.",
"Archive prediction logs.",
"Continue vegetation health monitoring.",
"Keep drones at charging stations.",
"No movement of firefighting vehicles required.",
"Continue routine patrol."
],

"Low":[
"Increase forest ranger patrol frequency.",
"Deploy one surveillance drone.",
"Notify local forest officials.",
"Monitor weather conditions every hour.",
"Keep one fire truck on standby.",
"Inspect nearby water reservoirs.",
"Prepare firefighting equipment.",
"Increase satellite image monitoring.",
"Inform nearby villages about dry conditions.",
"Keep emergency communication channels active.",
"Check access roads for emergency vehicles.",
"Prepare fuel and water supplies."
],

"Moderate":[
"Deploy drone surveillance over hotspot regions.",
"Move firefighting teams closer to predicted zones.",
"Deploy two fire trucks strategically.",
"Prepare water tankers.",
"Alert district forest officers.",
"Increase thermal satellite monitoring.",
"Warn nearby villages.",
"Inspect helicopter landing zones.",
"Deploy rapid response control teams.",
"Check communication towers.",
"Keep ambulances on standby.",
"Inspect emergency shelters."
],

"High":[
"Deploy firefighting units immediately.",
"Activate district emergency control room.",
"Deploy aerial surveillance helicopters.",
"Move additional firefighters to hotspot region.",
"Restrict public entry into forest.",
"Notify Disaster Management Authority.",
"Prepare evacuation routes.",
"Position water tankers near hotspots.",
"Deploy multiple surveillance drones.",
"Prepare medical response teams.",
"Increase weather monitoring frequency.",
"Secure emergency communication network.",
"Monitor fire spread every 30 minutes.",
"Inspect nearby reservoirs for helicopter refilling.",
"Coordinate with neighboring districts."
],

"Extreme":[
"Activate National Emergency Response Center.",
"Deploy maximum firefighting resources.",
"Deploy multiple helicopters immediately.",
"Deploy continuous drone surveillance.",
"Begin evacuation planning.",
"Close all forest access roads.",
"Issue public emergency warning.",
"Notify hospitals for emergency readiness.",
"Deploy additional medical teams.",
"Request assistance from neighboring districts.",
"Monitor satellite imagery continuously.",
"Establish temporary command center.",
"Deploy water bombing helicopters.",
"Prepare backup communication systems.",
"Keep disaster response teams on 24×7 duty.",
"Coordinate with police for traffic control.",
"Deploy mobile weather monitoring stations.",
"Position emergency rescue vehicles.",
"Increase aerial reconnaissance frequency.",
"Prepare relief camps if required."
]
}

# ===========================================
# Resource Substitution Rules
# ===========================================

SUBSTITUTION_RULES = {

    "drones": [

        {
            "resource": "helicopters",
            "ratio": 1,
            "reserve": 1
        }

    ],

    "helicopters": [

        {
            "resource": "drones",
            "ratio": 2,
            "reserve": 2
        }

    ],

    "firefighters": [

        {
            "resource": "control_teams",
            "ratio": 2,
            "reserve": 1
        }

    ],

    "fire_trucks": [

        {
            "resource": "control_teams",
            "ratio": 1,
            "reserve": 1
        }

    ],

    "ambulances": [

        {
            "resource": "control_teams",
            "ratio": 1,
            "reserve": 1
        }

    ]

}

def allocate_resources(risk_level):
    """
    Returns the base resource allocation
    according to risk level.
    """
    if risk_level not in RESOURCE_DATABASE:
        raise ValueError(
            f"Unknown risk level: {risk_level}"
        )
    return RESOURCE_DATABASE[risk_level]

def scale_resources(allocation, burned_pixels):
    """
    Dynamically increase resources
    based on predicted burned pixels.
    """

    trucks = allocation.fire_trucks
    fire_fighters = allocation.fire_fighters
    drones = allocation.drones
    helicopters = allocation.helicopters
    ambulances = allocation.ambulances
    control = allocation.control_teams


    # -------------------------
    # Scale According to Burn Area
    # -------------------------

    if burned_pixels < 100:

        factor = 1

    elif burned_pixels < 500:

        factor = 1.2

    elif burned_pixels < 1000:

        factor = 1.4

    elif burned_pixels < 3000:

        factor = 1.7

    elif burned_pixels < 5000:

        factor = 2.0

    else:

        factor = 2.5


    return ResourceAllocation(
        fire_trucks=max(
            trucks,
            int(round(trucks * factor))
        ),
        fire_fighters=max(
            fire_fighters,
            int(round(fire_fighters * factor))
        ),
        drones=max(
            drones,
            int(round(drones * factor))
        ),
        helicopters=max(
            helicopters,
            int(round(helicopters * factor))
        ),
        ambulances=max(
            ambulances,
            int(round(ambulances * factor))
        ),
        control_teams=max(
            control,
            int(round(control * factor))
        )
    )


def allocate_available_resources(required, available):
    """
    Allocate available resources using a greedy priority-based algorithm.
    """

    report = {}
    recommendations = []

    resource_names = [
        "fire_trucks",
        "fire_fighters",
        "drones",
        "helicopters",
        "ambulances",
        "control_teams"
    ]

    # =====================================================
    # Step 1 : Initial Allocation
    # =====================================================

    for resource in resource_names:

        req = getattr(required, resource)
        avail = getattr(available, resource)

        allocated = min(req, avail)
        shortage = max(0, req - avail)

        report[resource] = {

            "required": req,
            "available": avail,
            "allocated": allocated,
            "shortage": shortage,
            "status":
                "Sufficient"
                if shortage == 0
                else "Insufficient"

        }

    # =====================================================
    # Step 2 : Greedy Substitution
    # =====================================================

    resources = sorted(
        resource_names,
        key=lambda x: RESOURCE_PRIORITY[x]
    )

    for resource in resources:

        shortage = report[resource]["shortage"]

        if shortage == 0:
            continue

        if resource not in SUBSTITUTION_RULES:
            continue

        for rule in SUBSTITUTION_RULES[resource]:

            substitute = rule["resource"]
            ratio = rule["ratio"]
            reserve = rule["reserve"]

            total_available = getattr(
                available,
                substitute
            )

            # Keep reserve resources untouched
            usable = max(
                0,
                total_available - reserve
            )

            already_allocated = report[substitute]["allocated"]

            remaining = max(
                0,
                usable - already_allocated
            )

            if remaining == 0:
                continue

            # Number of original resources
            # that can be replaced

            replace_capacity = remaining * ratio

            replaced = min(
                shortage,
                replace_capacity
            )

            substitute_used = (
                replaced + ratio - 1
            ) // ratio

            report[substitute]["allocated"] += substitute_used

            report[substitute]["status"] = "Substituted"

            report[resource]["allocated"] += replaced

            report[resource]["shortage"] -= replaced

            recommendations.append(

                f"Used {substitute_used} "
                f"{substitute.replace('_',' ')} "
                f"to replace "
                f"{replaced} "
                f"{resource.replace('_',' ')}."

            )

            shortage = report[resource]["shortage"]

            if shortage == 0:
                report[resource]["status"] = "Substituted"
                break

    # =====================================================
    # Step 3 : Recommendations
    # =====================================================

    if report["fire_trucks"]["shortage"] > 0:

        recommendations.append(
            f"Request {report['fire_trucks']['shortage']} "
            "additional fire trucks from nearby districts."
        )

    if report["fire_fighters"]["shortage"] > 0:

        recommendations.append(
            f"Deploy reserve firefighters. "
            f"Shortage: {report['fire_fighters']['shortage']}."
        )

    if report["drones"]["shortage"] > 0:

        recommendations.append(
            "Increase satellite surveillance "
            "because drone coverage is insufficient."
        )

    if report["helicopters"]["shortage"] > 0:

        recommendations.append(
            "Restrict helicopter deployment to "
            "critical rescue operations only."
        )

    if report["ambulances"]["shortage"] > 0:

        recommendations.append(
            "Coordinate with nearby hospitals "
            "for emergency medical transport."
        )

    if report["control_teams"]["shortage"] > 0:

        recommendations.append(
            "Merge nearby command teams "
            "to maintain coordination."
        )

    report["recommendations"] = recommendations

    return report

def emergency_status(risk_level):
    """
    Returns emergency status.
    """
    return EMERGENCY_STATUS[risk_level]

def generate_action_plan(risk_level,num_actions=5):
    """
    Generates priority based
    emergency action plan.
    """
    actions = ACTION_DATABASE[risk_level]
    if len(actions) <= num_actions:
        return actions
    sampled_actions = random.sample(
        actions,
        k=min(8, len(actions))
    )
    pq = []
    priority = len(sampled_actions)
    for action in sampled_actions:
        heapq.heappush(pq,(-priority, action))
        priority -= 1
    final_actions = []
    while pq and len(final_actions) < num_actions:
        _, task = heapq.heappop(pq)
        final_actions.append(task)
    return final_actions


def generate_decision_report(
        fire_probability,
        predicted_burned_pixels,
        risk_level,
        available_resources = None
):
    """
    Generate a complete wildfire decision report.

    Parameters
    ----------
    fire_probability : float
        Probability returned by classifier.

    predicted_burned_pixels : float
        Output of regression model.

    risk_level : str
        Risk category.

    Returns
    -------
    dict
        Decision report.
    """
    allocation = allocate_resources(
        risk_level
    )

    allocation = scale_resources(
        allocation,
        predicted_burned_pixels
    )
    allocation_report = None
    if available_resources is not None:
        allocation_report = allocate_available_resources(
            allocation,
            available_resources
        )
    actions = generate_action_plan(
        risk_level
    )

    report = {
        "fire_probability": round(
            fire_probability * 100,
            2
        ),
        "predicted_burned_pixels": round(
            predicted_burned_pixels,
            2
        ),
        "risk_level": risk_level,
        "emergency_status": emergency_status(
            risk_level
        ),
        "resources": {
            "fire_trucks":
                allocation.fire_trucks,
            "fire_fighters":
                allocation.fire_fighters,
            "drones":
                allocation.drones,
            "helicopters":
                allocation.helicopters,
            "ambulances":
                allocation.ambulances,
            "control_teams":
                allocation.control_teams
        },
        "action_plan": actions
    }
    report["allocation"] = allocation_report
    return report


def print_decision_report(report):

    print("="*65)

    print("🔥 FIREGUARD DECISION SUPPORT REPORT")

    print("="*65)

    print(f"Fire Probability : {report['fire_probability']} %")

    print(f"Risk Level       : {report['risk_level']}")

    print(f"Emergency Status : {report['emergency_status']}")

    print(f"Burned Pixels    : {report['predicted_burned_pixels']}")

    print()

    print("="*65)

    print("🚒 RESOURCE DEPLOYMENT")

    print("="*65)

    r = report["resources"]

    print(f"Fire Trucks    : {r['fire_trucks']}")

    print(f"Firefighters   : {r['firefighters']}")

    print(f"Drones         : {r['drones']}")

    print(f"Helicopters    : {r['helicopters']}")

    print(f"Ambulances     : {r['ambulances']}")

    print(f"Control Teams  : {r['control_teams']}")

    print()
    print("="*65)
    print("📋 ACTION PLAN")
    print("="*65)
    for i, action in enumerate(
            report["action_plan"],
            start=1
    ):
        print(f"{i}. {action}")
    print("="*65)
    
    if report["allocation"] is not None:
        print()
        print("=" * 65)
        print("🚨 RESOURCE AVAILABILITY")
        print("=" * 65)
        allocation = report["allocation"]
        for resource, info in allocation.items():
            if resource == "recommendations":
                continue
            print()
            print(resource.replace("_", " ").title())
            print(f"Required   : {info['required']}")
            print(f"Available  : {info['available']}")
            print(f"Allocated  : {info['allocated']}")
            print(f"Shortage   : {info['shortage']}")
            print(f"Status     : {info['status']}")
        print()
        print("=" * 65)
        print("🛡 SAFETY RECOMMENDATIONS")
        print("=" * 65)
        for msg in allocation["recommendations"]:
            print("✓", msg)

def decision_support(
        fire_probability,
        burned_pixels,
        risk_level,
        available_resources=None
):

    return generate_decision_report(
        fire_probability,
        burned_pixels,
        risk_level,
        available_resources
    )
