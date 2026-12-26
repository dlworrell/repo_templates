#ifndef EXAMPLE_APP_APP_H
#define EXAMPLE_APP_APP_H

#include <stdio.h>

/*
 * Runs the program. Writes normal output to out and messages about mistakes to
 * err. Returns the exit status: 0 for success, 1 when output could not be
 * written, 2 for a wrong command line.
 */
int example_app_run(int argc, char *const argv[], FILE *out, FILE *err);

#endif
