#include <stdio.h>
#include <GL/gl.h>
#include <GL/glut.h>

float x, y, p;
int r;

void display(void)
{
    glClear(GL_COLOR_BUFFER_BIT);

    x = 0;
    y = r;
    p = 1 - r;

    glColor3f(1.0, 1.0, 0.7);
    glPointSize(2.0);
    glBegin(GL_POINTS);

    while (x <= y)
    {
        if (p < 0)
        {
            x = x + 1;
            p = p + (2 * x) + 1;
        }
        else
        {
            x = x + 1;
            y = y - 1;
            p = p + (2 * x) + 1 - (2 * y);
        }

        printf("%.2f %.2f\n", x, y);

        glVertex3f(x / 100, y / 100, 0.0);
        glVertex3f(y / 100, x / 100, 0.0);
        glVertex3f(-x / 100, -y / 100, 0.0);
        glVertex3f(-x / 100, y / 100, 0.0);
        glVertex3f(x / 100, -y / 100, 0.0);
        glVertex3f(y / 100, -x / 100, 0.0);
        glVertex3f(-y / 100, -x / 100, 0.0);
        glVertex3f(-y / 100, x / 100, 0.0);
    }

    glEnd();
    glFlush();
}

void init(void)
{
    glClearColor(0.0, 0.0, 0.0, 0.0);

    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    glOrtho(-1.0, 1.0, -1.0, 1.0, -1.0, 1.0);
}

int main(int argc, char **argv)
{
    printf("Enter the radius : ");
    scanf("%d", &r);

    glutInit(&argc, argv);
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB);
    glutInitWindowSize(500, 500);
    glutInitWindowPosition(100, 100);
    glutCreateWindow("Midpoint Circle");

    init();
    glutDisplayFunc(display);
    glutMainLoop();

    return 0;
}
