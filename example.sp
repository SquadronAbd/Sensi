# Draw an outer colored boundary
COLOR BLUE
RECT (50, 50) (750, 550)

# Draw an inner colored obstacle
COLOR RED
RECT (300, 200) (500, 400)

# Start Turtle between the boundaries
SET_POS (150, 150)
COLOR GREEN

# A chaotic bouncing simulation
REPEAT 1000 [
    MOVE 5
    
    # Bounce off the outer blue walls
    IF ON_COLOR BLUE [
        TURN 135
        COLOR ORANGE
    ]
    
    # Bounce off the inner red box
    IF ON_COLOR RED [
        TURN 85
        COLOR MAGENTA
    ]
    
    # Slightly curve if travelling in empty space
    IF ON_COLOR WHITE [
        TURN 2
        COLOR GREEN
    ]
]
