from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import sys


def display():
    # Clear all pixels
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(1.0, 1.0, 1.0)
    glBegin(GL_QUADS)  # Begin quadrilateral coordinates

    glColor3f(0.5, 0.7, 0.3)
    glVertex3f(0.4, 0.1, 0.0)  # 1
    glVertex3f(0.85, 0.1, 0.0)
    glVertex3f(0.85, 0.5, 0.0)
    glVertex3f(0.4, 0.5, 0.0)

    glColor3f(0.6, 0.4, 0.2)  # 2
    glVertex3f(0.4, 0.1, 0.0)
    glVertex3f(0.87, 0.1, 0.0)
    glVertex3f(0.87, 0.14, 0.0)
    glVertex3f(0.4, 0.14, 0.0)

    glVertex3f(0.4, 0.5, 0.0)  # 3
    glVertex3f(0.88, 0.5, 0.0)
    glVertex3f(0.6, 0.7, 0.0)
    glVertex3f(0.2, 0.7, 0.0)

    glVertex3f(0.2, 0.7, 0.0)  # 4
    glVertex3f(0.04, 0.52, 0.0)
    glVertex3f(0.08, 0.52, 0.0)
    glVertex3f(0.25, 0.7, 0.0)

    glColor3f(0.5, 1.0, 0.7)  # 5
    glVertex3f(0.4, 0.1, 0.0)
    glVertex3f(0.4, 0.5, 0.0)
    glVertex3f(0.08, 0.52, 0.0)
    glVertex3f(0.08, 0.16, 0.0)

    glColor3f(0.6, 0.4, 0.2)  # 6
    glVertex3f(0.4, 0.1, 0.0)
    glVertex3f(0.4, 0.14, 0.0)
    glVertex3f(0.06, 0.18, 0.0)
    glVertex3f(0.055, 0.14, 0.0)

    glColor3f(1.0, 1.0, 1.0)
    glVertex3f(0.55, 0.14, 0.0)  # 7
    glVertex3f(0.7, 0.14, 0.0)
    glVertex3f(0.7, 0.4, 0.0)
    glVertex3f(0.55, 0.4, 0.0)

    glColor3f(0.0, 1.0, 1.0)
    glVertex3f(0.55, 0.14, 0.0)  # 8
    glVertex3f(0.61, 0.16, 0.0)
    glVertex3f(0.61, 0.36, 0.0)
    glVertex3f(0.55, 0.4, 0.0)

    glColor3f(0.0, 1.0, 1.0)
    glVertex3f(0.7, 0.14, 0.0)  # 9
    glVertex3f(0.7, 0.4, 0.0)
    glVertex3f(0.64, 0.36, 0.0)
    glVertex3f(0.64, 0.16, 0.0)

    glColor3f(1.0, 1.0, 1.0)  # 10
    glVertex3f(0.18, 0.3, 0.0)
    glVertex3f(0.3, 0.3, 0.0)
    glVertex3f(0.3, 0.4, 0.0)
    glVertex3f(0.18, 0.4, 0.0)

    glColor3f(0.0, 0.0, 0.0)  # rod
    glVertex3f(0.22, 0.3, 0.0)
    glVertex3f(0.225, 0.3, 0.0)
    glVertex3f(0.22, 0.4, 0.0)
    glVertex3f(0.225, 0.4, 0.0)

    glVertex3f(0.26, 0.3, 0.0)
    glVertex3f(0.265, 0.3, 0.0)
    glVertex3f(0.26, 0.4, 0.0)
    glVertex3f(0.265, 0.4, 0.0)

    glEnd()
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