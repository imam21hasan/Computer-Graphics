from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import sys


def display():
    glClear(GL_COLOR_BUFFER_BIT)

    # Set drawing color (White)
    glColor3f(1.0, 1.0, 1.0)

    # Starting and Ending points
    x1, y1 = 100, 100
    x2, y2 = 500, 400

    # Calculate differences
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Determine direction
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    # Initial decision parameter
    p = 2 * dy - dx

    x = x1
    y = y1

    glPointSize(3.0)
    glBegin(GL_POINTS)

    # Draw first point
    glVertex2i(x, y)

    while x != x2:
        x = x + sx

        if p < 0:
            p = p + 2 * dy
        else:
            y = y + sy
            p = p + 2 * dy - 2 * dx

        glVertex2i(x, y)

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

    glutCreateWindow(b"Bresenham Line Drawing Algorithm")

    init()

    glutDisplayFunc(display)

    glutMainLoop()


if __name__ == "__main__":
    main()