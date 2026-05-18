"""
Configuration data for construction timelapse prompt generation.
Contains camera movements, material physics, construction stages,
sound design elements, and negative prompts.
"""

# =============================================================================
# CAMERA MOVEMENTS
# =============================================================================

CAMERA_MOVEMENTS = {
    "8s": [
        "smooth drone push-in from above",
        "slow orbital pan around structure",
        "steady crane shot rising vertically",
        "low-angle tracking shot moving forward",
        "static wide shot with subtle zoom",
        "handheld stabilized dolly forward",
        "aerial top-down descending slowly",
        "sweeping lateral dolly left to right",
    ],
    "10s": [
        "drone flyover transitioning to ground-level push-in",
        "orbital 180-degree pan with gradual tilt down",
        "crane shot rising from foundation to rooftop",
        "tracking shot circling the perimeter at eye level",
        "pull-back reveal from detail to full structure",
        "slow cinematic zoom through scaffolding",
        "stabilized walk-through approaching entrance",
        "aerial spiral descending around the building",
    ],
    "30s": [
        "epic drone flyover opening, descending to street level, orbiting structure, rising back to aerial wide",
        "sunrise-to-sunset arc tracking with camera slowly circling 360 degrees around the build site",
        "crane rising from underground foundation, pausing at each floor, culminating in rooftop panorama",
        "multi-angle sequence: wide establishing, medium tracking, close-up details, pull-back final reveal",
        "continuous Steadicam walk-through from exterior approach through interior spaces to rooftop view",
        "aerial top-down rotating slowly while descending, transitioning to ground-level push-in through entrance",
        "dolly zoom from far wide to intimate detail on materials, then reverse pull-back to full structure reveal",
        "time-lapse orbit with day-night cycling, camera completing full 360-degree revolution around building",
    ],
}

# =============================================================================
# MATERIAL PHYSICS
# =============================================================================

MATERIAL_PHYSICS = {
    "concrete": {
        "pouring": "wet concrete flowing with viscous fluid dynamics, surface ripples spreading outward",
        "curing": "steam rising from freshly poured concrete, surface moisture slowly evaporating",
        "texture": "rough aggregate texture with fine sand particles visible, subtle grey color variations",
        "weight": "heavy liquid mass settling under gravity, formwork bulging slightly under pressure",
    },
    "steel": {
        "welding": "bright orange sparks cascading downward, molten metal glowing white-hot at joint",
        "lifting": "massive I-beams swaying gently on crane cables, slight flex under wind load",
        "bolting": "high-strength bolts torqued tight, metal-on-metal contact with slight deformation",
        "texture": "brushed steel surface catching sunlight, rust-orange patina on weathering steel",
    },
    "wood": {
        "framing": "dimensional lumber stacking precisely, sawdust particles floating in sunbeams",
        "cutting": "circular saw spraying fine wood chips, clean cross-grain cut revealing growth rings",
        "nailing": "pneumatic nail gun driving fasteners flush, wood fibers compressing at impact point",
        "texture": "natural grain patterns flowing along boards, knots and color variations in warm tones",
    },
    "glass": {
        "installation": "large panes reflecting sky and clouds, suction cups gripping smooth surface",
        "reflection": "mirror-like surface bouncing surrounding environment, slight green tint at edges",
        "transparency": "clear glass revealing interior structure, light refracting at beveled edges",
        "texture": "perfectly smooth surface with microscopic imperfections, condensation beads forming",
    },
    "brick": {
        "laying": "mortar squeezed between courses, brick tapped level with trowel handle",
        "mortar": "wet grey mortar oozing from joints, tooled smooth with concave jointer",
        "stacking": "alternating bond pattern rising course by course, string line ensuring straight rows",
        "texture": "rough clay surface with slight color variation, fired texture with hairline cracks",
    },
    "earth": {
        "excavation": "soil layers revealed in cross-section, bucket teeth cutting through clay",
        "compaction": "vibrating plate compressing granular fill, dust clouds rising with each pass",
        "grading": "smooth graded surface with precise slope, blade marks in freshly cut earth",
        "texture": "mixed soil with stones, roots, and clay layers in distinct brown and orange strata",
    },
}

# =============================================================================
# CONSTRUCTION STAGES
# =============================================================================

CONSTRUCTION_STAGES = {
    "residential": [
        "site clearing and excavation",
        "foundation pouring and curing",
        "framing walls and roof trusses",
        "roofing and exterior sheathing",
        "window and door installation",
        "exterior siding and finishing",
        "interior rough-in (electrical, plumbing, HVAC)",
        "drywall and interior finishing",
        "landscaping and final exterior",
    ],
    "commercial": [
        "demolition and site preparation",
        "deep foundation and pile driving",
        "underground utilities and waterproofing",
        "structural steel erection",
        "concrete floor deck pouring",
        "curtain wall and glass facade installation",
        "mechanical systems and elevator shafts",
        "interior fit-out and partitions",
        "plaza landscaping and final details",
    ],
    "infrastructure": [
        "survey and ground breaking",
        "mass excavation and earthwork",
        "subgrade preparation and compaction",
        "reinforcement and formwork assembly",
        "concrete placement and curing",
        "structural post-tensioning",
        "waterproofing and drainage systems",
        "surface finishing and paving",
        "signage, lighting, and commissioning",
    ],
    "skyscraper": [
        "caisson drilling and deep foundations",
        "concrete core rising from ground level",
        "steel superstructure climbing floor by floor",
        "outrigger truss installation at mechanical floors",
        "curtain wall panels ascending with structure",
        "crane jumping sequence as building grows",
        "crown and spire topping out",
        "facade completion descending from top",
        "ground-level plaza and entrance finishing",
    ],
}

# =============================================================================
# SOUND DESIGN
# =============================================================================

SOUND_DESIGN = {
    "ambient": [
        "distant city hum with occasional car horns",
        "wind whistling through open steel framework",
        "birds chirping at dawn on quiet site",
        "rain pattering on tarps and exposed concrete",
        "morning fog dampening all sound to muted tones",
    ],
    "machinery": [
        "deep rumble of excavator diesel engine idling",
        "rhythmic pounding of pile driver hitting bedrock",
        "high-pitched whine of circular saw cutting steel",
        "hydraulic pump whirring as crane arm extends",
        "concrete pump throbbing as it pushes mix through hose",
        "backup alarm beeping as dump truck reverses",
        "generator humming steadily providing site power",
    ],
    "materials": [
        "wet concrete sloshing into formwork with heavy splat",
        "steel beam clanging as it lands on support bracket",
        "lumber thudding as bundles drop from forklift",
        "glass panel creaking against rubber suction grips",
        "gravel crunching under heavy truck tires",
        "brick scraping on mortar as mason sets each unit",
        "nail gun firing rapid pneumatic shots into wood",
    ],
    "human": [
        "workers shouting directions across the site",
        "radio chatter crackling from foreman's walkie-talkie",
        "boots crunching on gravel and dried mud",
        "hard hat tapping as worker adjusts fit",
        "collective cheer as final beam is placed at topping out",
    ],
    "cinematic": [
        "deep bass drone building tension during foundation work",
        "uplifting orchestral swell as structure reaches full height",
        "percussive rhythmic hits synchronized with construction beats",
        "ethereal ambient pad underscoring time-lapse acceleration",
        "triumphant brass fanfare for final reveal moment",
    ],
}

# =============================================================================
# NEGATIVE PROMPTS
# =============================================================================

NEGATIVE_PROMPTS = {
    "visual_quality": [
        "blurry",
        "low resolution",
        "pixelated",
        "overexposed",
        "underexposed",
        "lens flare artifacts",
        "chromatic aberration",
        "motion blur smearing",
        "compression artifacts",
        "banding in gradients",
        "noise and grain",
        "washed out colors",
    ],
    "physics_errors": [
        "floating objects defying gravity",
        "materials passing through each other",
        "impossible structural connections",
        "liquids flowing upward",
        "objects changing size inconsistently",
        "shadows pointing wrong direction",
        "reflections not matching environment",
        "weight and mass feeling wrong",
    ],
    "temporal_artifacts": [
        "flickering or strobing",
        "objects appearing or disappearing suddenly",
        "inconsistent lighting between frames",
        "morphing or melting geometry",
        "jittery camera movement",
        "speed ramping inconsistencies",
        "duplicate frames or stuttering",
        "temporal aliasing on moving parts",
    ],
    "content_issues": [
        "deformed human figures",
        "extra limbs or fingers on workers",
        "text or watermarks",
        "unrealistic scale of objects",
        "cartoon or anime style",
        "oversaturated unnatural colors",
        "stock photo aesthetic",
        "uncanny valley people",
    ],
    "construction_specific": [
        "impossible architecture defying engineering",
        "materials with wrong physical properties",
        "tools used incorrectly",
        "safety violations (no hard hats, missing guardrails)",
        "weather inconsistency within single shot",
        "vegetation growing through structure unnaturally",
        "equipment from wrong era or scale",
        "construction sequence out of logical order",
    ],
}
