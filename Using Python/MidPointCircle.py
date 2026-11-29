import sys
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

x = 0.0
y = 0.0
p = 0.0
r = 0


def display():
    global x, y, p, r

    glClear(GL_COLOR_BUFFER_BIT)

    x = 0.0
    y = float(r)
    p = 1.0 - float(r)

    glColor3f(1.0, 1.0, 0.7)
    glPointSize(2.0)
    glBegin(GL_POINTS)

    while x <= y:
        if p < 0:
            x = x + 1.0
            p = p + (2.0 * x) + 1.0
        else:
            x = x + 1.0
            y = y - 1.0
            p = p + (2.0 * x) + 1.0 - (2.0 * y)

        print(f"{x:.2f} {y:.2f}")

        glVertex3f(x / 100.0, y / 100.0, 0.0)
        glVertex3f(y / 100.0, x / 100.0, 0.0)
        glVertex3f(-x / 100.0, -y / 100.0, 0.0)
        glVertex3f(-x / 100.0, y / 100.0, 0.0)
        glVertex3f(x / 100.0, -y / 100.0, 0.0)
        glVertex3f(y / 100.0, -x / 100.0, 0.0)
        glVertex3f(-y / 100.0, -x / 100.0, 0.0)
        glVertex3f(-y / 100.0, x / 100.0, 0.0)

    glEnd()
    glFlush()


def init():
    glClearColor(0.0, 0.0, 0.0, 0.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-1.0, 1.0, -1.0, 1.0, -1.0, 1.0)


def main():
    global r
    r = int(input("Enter the radius : "))

    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(500, 500)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Midpoint Circle")

    init()
    glutDisplayFunc(display)
    glutMainLoop()


if __name__ == "__main__":
    main()