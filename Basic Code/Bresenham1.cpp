
#include <GL/glut.h>
#include <iostream>
#include <cmath>
using namespace std;

void display()
{
    glClear(GL_COLOR_BUFFER_BIT);

    // Set drawing color (White)
    glColor3f(1.0, 1.0, 1.0);

    // Starting and Ending points
    int x1 = 100, y1 = 100;
    int x2 = 500, y2 = 400;

    // Calculate differences
    int dx = abs(x2 - x1);
    int dy = abs(y2 - y1);

    // Determine direction
    int sx = (x1 < x2) ? 1 : -1;
    int sy = (y1 < y2) ? 1 : -1;

    // Initial decision parameter
    int p = 2 * dy - dx;

    int x = x1;
    int y = y1;

    glPointSize(3.0);

    glBegin(GL_POINTS);

    // Draw first point
    glVertex2i(x, y);

    while (x != x2)
    {
        x = x + sx;

        if (p < 0)
        {
            p = p + 2 * dy;
        }
        else
        {
            y = y + sy;
            p = p + 2 * dy - 2 * dx;
        }

        glVertex2i(x, y);
    }

    glEnd();

    glFlush();
}

void init()
{
    glClearColor(0.0, 0.0, 0.0, 1.0);

    // Set coordinate system
    gluOrtho2D(0, 600, 0, 600);
}

int main(int argc, char** argv)
{
    glutInit(&argc, argv);

    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB);

    glutInitWindowSize(600, 600);
    glutInitWindowPosition(100, 100);

    glutCreateWindow("Bresenham Line Drawing Algorithm");

    init();

    glutDisplayFunc(display);

    glutMainLoop();

    return 0;
}
