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
    float x1 = 100, y1 = 100;
    float x2 = 500, y2 = 400;

    // Calculate differences
    float dx = x2 - x1;
    float dy = y2 - y1;

    // Calculate steps
    float steps;

    if (abs(dx) > abs(dy))
        steps = abs(dx);
    else
        steps = abs(dy);

    // Calculate increment
    float xIncrement = dx / steps;
    float yIncrement = dy / steps;

    // Initial point
    float x = x1;
    float y = y1;

    // Draw points using DDA Algorithm
    glPointSize(3.0);

    glBegin(GL_POINTS);

    for (int i = 0; i <= steps; i++)
    {
        glVertex2i(round(x), round(y));

        x = x + xIncrement;
        y = y + yIncrement;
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

    glutCreateWindow("DDA Line Drawing Algorithm");

    init();

    glutDisplayFunc(display);

    glutMainLoop();

    return 0;
}
