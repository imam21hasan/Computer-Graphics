import sys
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import pygame

_angle = 90.0
_cam_angle = 0.0


def init_rendering():
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_COLOR_MATERIAL)
    glClearColor(0.7, 0.9, 1.0, 1.0)


def handle_resize(w, h):
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, float(w) / float(h), 1.0, 200.0)


def draw_scene():
    global _angle, _cam_angle
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glRotatef(-_cam_angle, 0.0, 1.0, 0.0)
    glTranslatef(0.0, 0.0, -5.0)

    glPushMatrix()
    glTranslatef(0.0, -1.0, 0.0)
    glRotatef(_angle, 0.0, 0.0, -1.0)

    glBegin(GL_QUADS)
    glColor3f(1.0, 0.0, 0.0)
    glVertex3f(-0.7, -0.5, 0.0)
    glVertex3f(0.7, -0.5, 0.0)
    glVertex3f(0.7, 0.5, 0.0)
    glVertex3f(-0.7, 0.5, 0.0)
    glEnd()
    glPopMatrix()

    glPushMatrix()
    glTranslatef(1.0, 1.0, 0.0)
    glRotatef(_angle, 0.0, 1.0, 0.0)
    glScalef(0.7, 0.7, 0.7)

    glBegin(GL_TRIANGLES)
    glColor3f(0.0, 1.0, 0.0)

    glVertex3f(-0.5, -0.5, 0.0)
    glVertex3f(0.5, -0.5, 0.0)
    glVertex3f(-0.5, 0.0, 0.0)

    glColor3f(0.7,0.9,0.4)
    glVertex3f(-0.5, 0.0, 0.0)
    glVertex3f(0.5, -0.5, 0.0)
    glVertex3f(0.5, 0.0, 0.0)

    glColor3f(1.0,0.5,0.3)
    glVertex3f(-0.5, 0.0, 0.0)
    glVertex3f(0.5, 0.0, 0.0)
    glVertex3f(0.0, 0.5, 0.0)
    glEnd()
    glPopMatrix()

    glPushMatrix()
    glTranslatef(-1.0, 1.0, 0.0)
    glRotatef(_angle, 1.0, 0.0, 0.0)

    glBegin(GL_TRIANGLES)
    glColor3f(0.0, 0.0, 1.0)
    glVertex3f(0.5, -0.5, 0.0)
    glVertex3f(0.0, 0.5, 0.0)
    glVertex3f(-0.5, -0.5, 0.0)
    glEnd()
    glPopMatrix()

    pygame.display.flip()


def main():
    global _angle
    pygame.init()
    display = (400, 400)
    pygame.display.set_mode(display, pygame.DOUBLEBUF | pygame.OPENGL | pygame.RESIZABLE)
    pygame.display.set_caption("Color")

    init_rendering()
    handle_resize(display[0], display[1])

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.VIDEORESIZE:
                handle_resize(event.w, event.h)

        _angle += 2.0
        if _angle > 360:
            _angle -= 360

        draw_scene()
        clock.tick(200)


if __name__ == "__main__":
    main()