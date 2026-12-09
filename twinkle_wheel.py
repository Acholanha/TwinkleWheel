import turtle
import math
import random
import time

# 1. Screen Setup (Night Sky)
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.bgcolor("#0b132b")  # Deep midnight blue sky
screen.title("TwinkleWheel: A Colorful Ferris Wheel Animation - Anha")
screen.tracer(0)  # Turn off auto-update for smooth animation

pen = turtle.Turtle()
pen.hideturtle()

# Generate fixed coordinates for 30 twinkling stars
stars = []
for _ in range(30):
    x = random.randint(-380, 380)
    y = random.randint(20, 270)
    size = random.choice([2, 3, 4])
    stars.append([x, y, size])

# 2. Draw Background (Stars, Moon, Green Ground & Stand)
def draw_background():
    # Draw twinkling stars
    for star in stars:
        pen.penup()
        pen.goto(star[0], star[1])
        pen.color(random.choice(["#ffffff", "#ffd166", "#a8dadc"]))
        pen.dot(star[2])

    # Draw glowing moon
    pen.penup()
    pen.goto(-280, 180)
    pen.color("#fdfcdc")
    pen.begin_fill()
    pen.circle(30)
    pen.end_fill()

    # Draw park green ground
    pen.penup()
    pen.goto(-400, -210)
    pen.color("#1b4332")
    pen.begin_fill()
    for _ in range(2):
        pen.forward(800)
        pen.right(90)
        pen.forward(90)
        pen.right(90)
    pen.end_fill()

    # Draw A-Frame support stand
    pen.pensize(7)
    pen.color("#4cc9f0")
    
    # Left leg
    pen.penup()
    pen.goto(0, 20)
    pen.pendown()
    pen.goto(-110, -210)

    # Right leg
    pen.penup()
    pen.goto(0, 20)
    pen.pendown()
    pen.goto(110, -210)

    # Horizontal support bar
    pen.pensize(4)
    pen.penup()
    pen.goto(-60, -105)
    pen.pendown()
    pen.goto(60, -105)

# 3. Draw Rotating Ferris Wheel
def draw_ferris_wheel(angle):
    center_x, center_y = 0, 20
    radius = 150

    # Outer main rim
    pen.penup()
    pen.goto(center_x, center_y - radius)
    pen.setheading(0)
    pen.pensize(6)
    pen.color("#f72585")
    pen.pendown()
    pen.circle(radius)

    # Inner support ring
    inner_radius = 90
    pen.penup()
    pen.goto(center_x, center_y - inner_radius)
    pen.pensize(2)
    pen.color("#7209b7")
    pen.pendown()
    pen.circle(inner_radius)

    # 8 spokes and colorful passenger cabins
    cabin_colors = ["#ffbe0b", "#fb5607", "#ff006e", "#3a86ff"]
    
    for i in range(8):
        current_angle = math.radians(angle + i * 45)
        x = center_x + radius * math.cos(current_angle)
        y = center_y + radius * math.sin(current_angle)

        # Draw spoke
        pen.penup()
        pen.goto(center_x, center_y)
        pen.pensize(2)
        pen.color("#e0fbfc")
        pen.pendown()
        pen.goto(x, y)

        # Draw passenger cabin
        pen.penup()
        pen.goto(x, y - 14)
        pen.color(cabin_colors[i % 4])
        pen.begin_fill()
        pen.circle(12)
        pen.end_fill()

        # Cabin white border
        pen.pensize(1.5)
        pen.color("#ffffff")
        pen.pendown()
        pen.circle(12)

    # Center hub
    pen.penup()
    pen.goto(center_x, center_y - 16)
    pen.color("#ffbe0b")
    pen.begin_fill()
    pen.circle(16)
    pen.end_fill()

# 4. Main Animation Loop
angle = 0
try:
    while True:
        pen.clear()                # Clear previous frame
        draw_background()          # Draw static & twinkling elements
        draw_ferris_wheel(angle)   # Draw wheel at updated angle
        screen.update()            # Refresh screen
        
        angle += 1.5               # Increment rotation angle
        time.sleep(0.03)           # Control animation speed
except Exception:
    pass