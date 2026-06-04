'''
Josh N.
Better/cleaner Project 2 
Refactoed code like draw_house and _draw tree into more clean functions on call
Made a neighborhood
'''

# loads the Turtle graphic module, which is a builit-in libary in Python
import turtle
import math

def setup_turtle():
    """Initialize turtle and standard settings"""
    t = turtle.Turtle()
    t.speed(0)
    screen = turtle.Screen()
    screen.title("Turtle Graphics Scene")
    return t, screen

def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()

def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()

def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    """
    Draw a curved line using small line segments
    
    Parameters:
    - t: turtle object
    - length: total length of the curve
    - curve_factor: positive for upward curve, negative for downward curve
    - segments: number of segments (higher = smoother curve)
    - fill_color: optional color to fill if creating a closed shape
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()

    segment_length = length / segments
    # Save the original heading
    original_heading = t.heading()

    for i in range(segments):
        # Calculate the angle for this segment
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle) # Reset the angle for the next segment

    # Reset to original heading
    t.setheading(original_heading)

    if fill_color:
        t.end_fill()

def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()

#YOU MUST add function calls in this draw_scence function defintion
# to create your scence (No statements outside of function definiions)
def draw_scene(t):
    """Draw a colorful scene with various shapes"""
    screen = t.getscreen()
    screen.bgcolor("skyblue")

    # Sun
    jump_to(t, -200, 100)
    draw_circle(t, 50, "yellow")

    # Old House
    draw_house(t, -50, -50)

    # New Tree
    draw_tree(t, 250, -100)
    draw_tree(t, -100, -100)

    # New House
    draw_house(t, 100, -50)
    draw_house(t, -250, -50)


def draw_house(t, x, y):
    # House base
    jump_to(t, x, y)
    t.setheading(0)
    draw_square(t, 100, "brown")

    # Roof
    jump_to(t, x, y)
    draw_triangle(t, 100, "red")

    # Door
    jump_to(t, x + 40, y - 50)
    draw_rectangle(t, 20, 50, "darkred")

    # Window
    jump_to(t, x + 70, y - 50)
    draw_square(t, 20, "lightblue")


def draw_tree(t, x, y):
    # Trunk
    jump_to(t, x, y + 20)
    t.setheading(0)
    draw_rectangle(t, 20, 60, "sienna")

    # Leaves
    jump_to(t, x + 10, y)
    draw_circle(t, 40, "green")

# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()