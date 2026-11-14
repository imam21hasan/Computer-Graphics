import sys
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *


def display():
    # Clear all pixels
    glClear(GL_COLOR_BUFFER_BIT)

    # Draw white polygon (rectangle) base color
    glColor3f(1.0, 1.0, 1.0)

    # Begin quadrilateral coordinates (Trapezoid)
    glBegin(GL_QUADS)
    glColor3f(0.5, 0.7, 0.3)

    glVertex3f(0.05, 0.05, 0.0)
    glVertex3f(0.35, 0.05, 0.0)
    glVertex3f(0.40, 0.35, 0.0)
    glVertex3f(0.00, 0.35, 0.0)
    glEnd()  # End quadrilateral coordinates

    # Begin triangle coordinates
    glBegin(GL_TRIANGLES)

    # Pentagon part 1
    glColor3f(1.0, 1.0, 0.0)  # Clamped valid RGB range (original 10.0 adjusted to 1.0)
    glVertex3f(0.5, 0.05, 0.0)
    glVertex3f(0.75, 0.05, 0.0)
    glVertex3f(0.5, 0.35, 0.0)

    # Pentagon part 2
    glColor3f(1.0, 0.0, 1.0)
    glVertex3f(0.5, 0.35, 0.0)
    glVertex3f(0.75, 0.05, 0.0)
    glVertex3f(0.75, 0.35, 0.0)

    # Pentagon part 3
    glColor3f(0.0, 1.0, 1.0)
    glVertex3f(0.5, 0.35, 0.0)
    glVertex3f(0.75, 0.35, 0.0)
    glVertex3f(0.63, 0.50, 0.0)

    # Triangle
    glColor3f(1.0, 1.0, 1.0)
    glVertex3f(0.30, 0.65, 0.0)
    glVertex3f(0.60, 0.65, 0.0)
    glVertex3f(0.45, 0.85, 0.0)
    glEnd()  # End triangle coordinates

    glFlush()


def init():
    # Select clearing (background) color
    glClearColor(0.0, 0.0, 0.0, 0.0)
    # Initialize viewing values
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, 1.0, 0.0, 1.0, -10.0, 10.0)


def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 600)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"hello")
    init()
    glutDisplayFunc(display)
    glutMainLoop()


if __name__ == "__main__":
    main()