import math
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# -----------------------------
# Window Configuration
# -----------------------------
WIDTH = 900
HEIGHT = 700

# -----------------------------
# Pendulum Variables
# -----------------------------
length = 0.7
angle = math.pi / 4
angular_velocity = 0.0
angular_acceleration = 0.0

gravity = 9.81
damping = 0.995

# -----------------------------
# Draw Circle
# -----------------------------
def draw_circle(x, y, radius):
    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(x, y)

    for i in range(101):
        theta = 2 * math.pi * i / 100
        dx = radius * math.cos(theta)
        dy = radius * math.sin(theta)
        glVertex2f(x + dx, y + dy)

    glEnd()

# -----------------------------
# Physics Update
# -----------------------------
def update(value):
    global angle
    global angular_velocity
    global angular_acceleration

    dt = 0.016

    angular_acceleration = -(gravity / length) * math.sin(angle)
    angular_velocity += angular_acceleration * dt
    angular_velocity *= damping
    angle += angular_velocity * dt

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

# -----------------------------
# Render Scene
# -----------------------------
def display():
    glClear(GL_COLOR_BUFFER_BIT)

    # Pendulum Position
    bob_x = length * math.sin(angle)
    bob_y = -length * math.cos(angle)

    # Draw Rod
    glLineWidth(4)
    glColor3f(1.0, 1.0, 1.0)

    glBegin(GL_LINES)
    glVertex2f(0, 0)
    glVertex2f(bob_x, bob_y)
    glEnd()

    # Draw Pivot
    glColor3f(1.0, 0.2, 0.2)
    draw_circle(0, 0, 0.03)

    # Draw Bob
    glColor3f(0.2, 0.7, 1.0)
    draw_circle(bob_x, bob_y, 0.07)

    glutSwapBuffers()

# -----------------------------
# OpenGL Initialization
# -----------------------------
def init():
    glClearColor(0.05, 0.05, 0.08, 1.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluOrtho2D(-1.2, 1.2, -1.2, 1.2)

# -----------------------------
# Main Function
# -----------------------------
def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(WIDTH, HEIGHT)
    glutCreateWindow(b"OpenGL Pendulum Animation")

    init()

    glutDisplayFunc(display)
    glutTimerFunc(0, update, 0)

    glutMainLoop()

# -----------------------------
# Run Program
# -----------------------------
main()