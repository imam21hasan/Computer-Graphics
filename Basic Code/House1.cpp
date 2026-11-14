#include <GL/gl.h>
#include <GL/glut.h>
void display(void)
{
    /* clear all pixels */
    glClear (GL_COLOR_BUFFER_BIT);

    glColor3f (1.0, 1.0, 1.0);
    glBegin(GL_QUADS); //Begin quadrilateral coordinates

    glColor3f (0.5,0.7,0.3);


    glVertex3f(0.4f, 0.1f, 0.0f); //1
    glVertex3f(0.85f, 0.1f, 0.0f);
    glVertex3f(0.85f, 0.5f, 0.0f);
    glVertex3f(0.4f, 0.5f, 0.0f);

    glColor3f(0.6, 0.4, 0.2);       // 2
    glVertex3f(0.4f, 0.1f, 0.0f);
    glVertex3f(0.87f, 0.1f, 0.0f);
    glVertex3f(0.87f, 0.14f, 0.0f);
    glVertex3f(0.4f, 0.14f, 0.0f);

    glVertex3f(0.4f, 0.5f, 0.0f);   //3
    glVertex3f(0.88f, 0.5f, 0.0f);
    glVertex3f(0.6f, 0.7f, 0.0f);
    glVertex3f(0.2f, 0.7f, 0.0f);

    glVertex3f(0.2f, 0.7f, 0.0f);   //4
    glVertex3f(0.04f, 0.52f, 0.0f);
    glVertex3f(0.08f, 0.52f, 0.0f);
    glVertex3f(0.25f, 0.7f, 0.0f);

    glColor3f(0.5, 1.0, 0.7);   //5
    glVertex3f(0.4f, 0.1f, 0.0f);
    glVertex3f(0.4f, 0.5f, 0.0f);
    glVertex3f(0.08f, 0.52f, 0.0f);
    glVertex3f(0.08f, 0.16f, 0.0f);

    glColor3f(0.6, 0.4, 0.2);   //6
    glVertex3f(0.4f, 0.1f, 0.0f);
    glVertex3f(0.4f, 0.14f, 0.0f);
    glVertex3f(0.06f, 0.18f, 0.0f);
    glVertex3f(0.055f, 0.14f, 0.0f);

    glColor3f(1.0, 1.0, 1.0);
    glVertex3f(0.55f, 0.14f, 0.0f);  //7
    glVertex3f(0.7f, 0.14f, 0.0f);
    glVertex3f(0.7f, 0.4f, 0.0f);
    glVertex3f(0.55f, 0.4f, 0.0f);

    glColor3f(0.0, 1.0, 1.0);
    glVertex3f(0.55f, 0.14f, 0.0f);  //8
    glVertex3f(0.61f, 0.16f, 0.0f);
    glVertex3f(0.61f, 0.36f, 0.0f);
    glVertex3f(0.55f, 0.4f, 0.0f);

    glColor3f(0.0, 1.0, 1.0);
    glVertex3f(0.7f, 0.14f, 0.0f);  //9
    glVertex3f(0.7f, 0.4f, 0.0f);
    glVertex3f(0.64f, 0.36f, 0.0f);
    glVertex3f(0.64f, 0.16f, 0.0f);

    glColor3f(1.0, 1.0, 1.0);   //10
    glVertex3f(0.18f, 0.3f, 0.0f);
    glVertex3f(0.3f, 0.3f, 0.0f);
    glVertex3f(0.3f, 0.4f, 0.0f);
    glVertex3f(0.18f, 0.4f, 0.0f);

    glColor3f(0.0, 0.0, 0.0);  // rod
    glVertex3f(0.22f, 0.3f, 0.0f);
    glVertex3f(0.225f, 0.3f, 0.0f);
    glVertex3f(0.22f, 0.4f, 0.0f);
    glVertex3f(0.225f, 0.4f, 0.0f);

    glVertex3f(0.26f, 0.3f, 0.0f);
    glVertex3f(0.265f, 0.3f, 0.0f);
    glVertex3f(0.26f, 0.4f, 0.0f);
    glVertex3f(0.265f, 0.4f, 0.0f);


    glEnd();


    glFlush ();
}
void init (void)
{
    /* select clearing (background) color */
    glClearColor (0.0, 0.0, 0.0, 0.0);
    /* initialize viewing values */
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    glOrtho(0.0, 1.0, 0.0, 1.0, -10.0, 10.0);
}

int main(int argc, char** argv)
{
    glutInit(&argc, argv);
    glutInitDisplayMode (GLUT_SINGLE | GLUT_RGB);
    glutInitWindowSize (600, 600);
    glutInitWindowPosition (100, 100);
    glutCreateWindow ("hello");
    init ();
    glutDisplayFunc(display);
    glutMainLoop();
    return 0; /* ISO C requires main to return int. */
}
