
# Window configuration
WIDTH = 1280
HEIGHT = 720
FPS = 60

# Physics parameters
MASS = 60.0             # kg
FORCE = 120.0           # N

# Ground resistance coefficient
GROUND_RESISTANCE = {
    "mud": 0.08,
    "dirt": 0.04,
    "grass": 0.06
}

# Selected surface
SURFACE_TYPE = "dirt"

# Air resistance
AIR_DENSITY = 1.225          # kg/m^3
DRAG_COEFFICIENT = 0.8
FRONTAL_AREA = 0.5           # m^2

# Initial conditions
INITIAL_POSITION = 0.0      # m
INITIAL_VELOCITY = 0.0      # m/s

# Visualization
SCALE = 10               # pixel per meter
GROUND_Y = 430

# Simulation
BACKGROUND_COLOR = (245, 248, 250)
OBJECT_COLOR = (40, 110, 220)
GROUND_COLOR = (120, 170, 110)
TEXT_COLOR = (30, 40, 50)
