import sys
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *


def display():
    glClear(GL_COLOR_BUFFER_BIT)

    # Set drawing color (White)
    glColor3f(1.0, 1.0, 1.0)

    # Starting and Ending points
    x1, y1 = 100.0, 100.0
    x2, y2 = 500.0, 400.0

    # Calculate differences
    dx = x2 - x1
    dy = y2 - y1

    # Calculate steps
    if abs(dx) > abs(dy):
        steps = abs(dx)
    else:
        steps = abs(dy)

    # Calculate increment
    x_increment = dx / steps
    y_increment = dy / steps

    # Initial point
    x = x1
    y = y1

    # Draw points using DDA Algorithm
    glPointSize(3.0)
    glBegin(GL_POINTS)

    for _ in range(int(steps) + 1):
        glVertex2i(round(x), round(y))
        x += x_increment
        y += y_increment

    glEnd()
    glFlush()


def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)

    # Set coordinate system
    gluOrtho2D(0, 600, 0, 600)


def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 600)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"DDA Line Drawing Algorithm")

    init()
    glutDisplayFunc(display)
    glutMainLoop()


if __name__ == "__main__":
    main()
